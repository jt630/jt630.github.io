"""Guards for the Lab Data Hub (data/lab_hub.yaml + scripts/data_hub_pull.py).

The Hugo template fails the build on a bad registry entry too, but these
run without Hugo, so a broken path or a private file marked for export is
caught by `python -m unittest discover scripts/tests` as well.
"""

import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "scripts"))

import data_hub_freshness  # noqa: E402
import data_hub_pull  # noqa: E402

# Files that hold personal data and must never be exported by the hub.
PRIVATE = {"auction_contacts", "pantry_inventory", "shopping_log", "my_valuations"}
GROUPS = {"Journal", "Culture", "Play", "Garage", "Dashboards", "Lab"}


def load_registry():
    with open(DATA / "lab_hub.yaml", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def resolve(path_parts):
    """Load the data file a registry `data:` path points at, like site.Data does."""
    base = DATA.joinpath(*path_parts[:-1])
    for ext in (".yaml", ".yml", ".json", ".toml"):
        f = base / (path_parts[-1] + ext)
        if f.exists():
            with open(f, encoding="utf-8") as fh:
                return json.load(fh) if ext == ".json" else yaml.safe_load(fh)
    return None


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.reg = load_registry()
        self.exported = [d for d in self.reg["datasets"] if d.get("export")]

    def test_ids_unique(self):
        ids = [d["id"] for d in self.reg["datasets"]]
        self.assertEqual(len(ids), len(set(ids)), "duplicate dataset ids")

    def test_exported_paths_and_records_resolve(self):
        for ds in self.exported:
            with self.subTest(ds=ds["id"]):
                data = resolve(ds["data"])
                self.assertIsNotNone(data, f"no data file for {ds['data']}")
                if ds.get("records") == "*":
                    self.assertIsInstance(data, dict)
                    self.assertTrue(ds.get("group_field"), "records: \"*\" needs a group_field")
                    self.assertTrue(any(isinstance(v, list) for v in data.values()), "no lists to flatten")
                elif ds.get("records"):
                    self.assertIsInstance(data, dict)
                    self.assertIn(ds["records"], data)
                    self.assertIsInstance(data[ds["records"]], list)
                if ds.get("stamp"):
                    self.assertIn(ds["stamp"], data)

    def test_exported_entries_complete(self):
        for ds in self.exported:
            with self.subTest(ds=ds["id"]):
                for key in ("title", "section", "group", "description", "refreshed_by"):
                    self.assertTrue(ds.get(key), f"missing {key}")
                self.assertIn(ds["group"], GROUPS)
                self.assertTrue(ds["section"].startswith("/") and ds["section"].endswith("/"))

    def test_cadence_and_tracked(self):
        for ds in self.exported:
            with self.subTest(ds=ds["id"]):
                if "cadence" in ds:
                    self.assertIsInstance(ds["cadence"], (int, float))
                    self.assertGreater(ds["cadence"], 0)
                if ds.get("tracked"):
                    self.assertTrue((ROOT / ds["tracked"]).exists(), f"tracked path {ds['tracked']} missing")

    def test_join_keys_are_record_fields(self):
        for ds in self.exported:
            if not ds.get("join_keys"):
                continue
            with self.subTest(ds=ds["id"]):
                recs = data_hub_pull.records_of(resolve(ds["data"]), ds.get("records", ""), ds.get("group_field", ""))
                self.assertTrue(recs, "join keys on a dataset with no records")
                for key in ds["join_keys"]:
                    self.assertIn(key, recs[0], f"join key {key} isn't a field")

    def test_private_files_never_exported(self):
        for ds in self.exported:
            self.assertNotIn(ds["data"][-1], PRIVATE, f"{ds['id']} would publish a private file")
            self.assertNotEqual(ds["data"][0], "search_profiles")

    def test_connections_point_at_exported_ids(self):
        ids = {d["id"] for d in self.exported}
        for c in self.reg["connections"]:
            with self.subTest(c=c):
                self.assertIn(c["from"], ids)
                self.assertIn(c["to"], ids)
                self.assertTrue(c.get("via") and c.get("why"))


class PullTests(unittest.TestCase):
    def test_pull_from_local_feed(self):
        with tempfile.TemporaryDirectory() as tmp:
            feed = pathlib.Path(tmp, "feed")
            feed.mkdir()
            (feed / "lots.json").write_text(json.dumps(
                {"generated": "now", "lots": [{"title": "Lathe", "bid": 40, "tags": ["tool"]},
                                              {"title": "Vise", "extra": {"a": 1}}]}))
            (feed / "cfg.json").write_text(json.dumps({"a": 1}))
            (feed / "index.json").write_text(json.dumps({"datasets": [
                {"id": "lots", "url": "lots.json", "records": 2, "unit": "records", "records_key": "lots"},
                {"id": "cfg", "url": "cfg.json", "records": 1, "unit": "keys", "records_key": ""},
            ]}))
            out = pathlib.Path(tmp, "out")
            pulled = data_hub_pull.pull((feed / "index.json").as_uri(), str(out), want_csv=True)
            self.assertEqual(pulled, ["lots", "cfg"])
            self.assertTrue((out / "index.json").exists())
            self.assertEqual(json.loads((out / "cfg.json").read_text()), {"a": 1})
            rows = (out / "lots.csv").read_text().splitlines()
            self.assertEqual(rows[0], "title,bid,tags,extra")
            self.assertIn('"[""tool""]"', rows[1])
            self.assertFalse((out / "cfg.csv").exists())

            only = pathlib.Path(tmp, "only")
            self.assertEqual(data_hub_pull.pull((feed / "index.json").as_uri(), str(only), {"cfg"}), ["cfg"])
            with self.assertRaises(SystemExit):
                data_hub_pull.pull((feed / "index.json").as_uri(), str(only), {"nope"})


class FlattenTests(unittest.TestCase):
    def test_map_of_lists_becomes_one_table(self):
        data = {"generated": "2026-09-09", "cpo": {"a": 1},
                "rav4": [{"price": 1}], "forester": [{"price": 2}, {"price": 3}], "mustang": []}
        recs = data_hub_pull.records_of(data, "*", "model")
        self.assertEqual(len(recs), 3)
        self.assertEqual({r["model"] for r in recs}, {"rav4", "forester"})
        self.assertIsNone(data_hub_pull.records_of({"generated": "x"}, "*", "model"))

    def test_car_listings_count_listings_not_keys(self):
        reg = load_registry()
        ds = next(d for d in reg["datasets"] if d["id"] == "car-listings")
        data = resolve(ds["data"])
        recs = data_hub_pull.records_of(data, ds["records"], ds["group_field"])
        expected = sum(len(v) for v in data.values() if isinstance(v, list))
        self.assertEqual(len(recs), expected)
        self.assertGreater(len(recs), len(data))


class FreshnessTests(unittest.TestCase):
    def _git(self, root, *args, date=None):
        env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com",
                   GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.com")
        if date:
            env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True, env=env)

    def test_dates_each_exported_file_by_last_commit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "data" / "nested").mkdir(parents=True)
            (root / "data" / "lab_hub.yaml").write_text(
                "datasets:\n"
                "  - {id: old, data: [old], export: true}\n"
                "  - {id: deep, data: [nested, deep], export: true}\n"
                "  - {id: moved, data: [old], tracked: elsewhere.txt, export: true}\n"
                "  - {id: secret, data: [old], export: false}\n")
            (root / "data" / "old.yaml").write_text("a: 1\n")
            (root / "elsewhere.txt").write_text("x\n")
            self._git(root, "init", "-q")
            self._git(root, "add", ".")
            self._git(root, "commit", "-qm", "one", date="2026-09-09T12:00:00+00:00")
            (root / "data" / "nested" / "deep.json").write_text("[]\n")
            self._git(root, "add", ".")
            self._git(root, "commit", "-qm", "two", date="2026-12-01T08:00:00+00:00")

            result = data_hub_freshness.freshness(root)
            self.assertFalse(result["shallow"])
            dates = result["datasets"]
            self.assertTrue(dates["old"].startswith("2026-09-09T12:00:00"))
            self.assertTrue(dates["deep"].startswith("2026-12-01T08:00:00"))
            self.assertTrue(dates["moved"].startswith("2026-09-09"))
            self.assertNotIn("secret", dates)


if __name__ == "__main__":
    unittest.main()
