"""Guards for the Lab Data Hub (data/lab_hub.yaml + scripts/data_hub_pull.py).

The Hugo template fails the build on a bad registry entry too, but these
run without Hugo, so a broken path or a private file marked for export is
caught by `python -m unittest discover scripts/tests` as well.
"""

import json
import os
import pathlib
import sys
import tempfile
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "scripts"))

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
                if ds.get("records"):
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


if __name__ == "__main__":
    unittest.main()
