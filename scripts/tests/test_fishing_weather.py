"""Tests for scripts/fishing_weather.py (no network: OWM responses are faked)."""

import json
import pathlib
import sys
import unittest
import urllib.error
from datetime import datetime, timezone

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import fishing_weather as fw  # noqa: E402

OWM_BLOCK = {
    "dt": 1797714000,
    "main": {"temp": 45.6, "pressure": 1016},
    "clouds": {"all": 90},
    "wind": {"speed": 5.1, "deg": 180, "gust": 12.3},
    "pop": 0.36,
    "rain": {"3h": 0.4},
    "dt_txt": "2026-12-19 21:00:00",
}


class ConvertBlock(unittest.TestCase):
    def test_units_match_the_page(self):
        b = fw.convert_block(OWM_BLOCK)
        self.assertEqual(b, {"t": 1797714000, "hours": 3, "temp_f": 45.6, "wind_mph": 5.1,
                             "gust_mph": 12.3, "cloud": 90, "pop": 36, "qpf_mm": 0.4})

    def test_missing_gust_rain_and_pop(self):
        raw = {"dt": 1, "main": {"temp": 30}, "wind": {"speed": 2}, "snow": {"3h": 1.25}}
        b = fw.convert_block(raw)
        self.assertIsNone(b["gust_mph"])
        self.assertEqual(b["pop"], 0)
        self.assertEqual(b["cloud"], 0)
        self.assertEqual(b["qpf_mm"], 1.25)  # snow counts as precipitation


class Build(unittest.TestCase):
    SPOTS = [{"id": "a", "lat": 1, "lon": 2}, {"id": "b", "lat": 3, "lon": 4}]
    NOW = datetime(2026, 12, 19, 17, 0, tzinfo=timezone.utc)

    def test_failed_spot_is_left_out(self):
        def fetch(lat, lon):
            if lat == 3:
                raise urllib.error.URLError("boom")
            return {"list": [OWM_BLOCK]}
        out = fw.build(self.SPOTS, fetch, now=self.NOW)
        self.assertEqual(out["generated"], "2026-12-19T17:00:00Z")
        self.assertEqual([s["id"] for s in out["spots"]], ["a"])
        self.assertEqual(out["failed"], ["b"])

    def test_empty_forecast_counts_as_failed(self):
        out = fw.build(self.SPOTS[:1], lambda lat, lon: {"list": []}, now=self.NOW)
        self.assertEqual(out["spots"], [])
        self.assertEqual(out["failed"], ["a"])

    def test_url_uses_lat_lon_and_imperial(self):
        u = fw.owm_url(43.3436, -115.4775, "KEY")
        self.assertIn("lat=43.3436", u)
        self.assertIn("lon=-115.4775", u)
        self.assertIn("units=imperial", u)


class SavedFile(unittest.TestCase):
    def test_saved_file_shape_and_spot_ids(self):
        saved = json.loads((ROOT / "data" / "fishing_weather.json").read_text())
        for k in ("generated", "source", "spots", "failed"):
            self.assertIn(k, saved)
        ids = {s["id"] for s in yaml.safe_load((ROOT / "data" / "fishing.yaml").read_text())["spots"]}
        for s in saved["spots"]:
            self.assertIn(s["id"], ids)

    def test_every_spot_has_coordinates(self):
        for s in yaml.safe_load((ROOT / "data" / "fishing.yaml").read_text())["spots"]:
            self.assertIsInstance(s["lat"], float, s["id"])
            self.assertIsInstance(s["lon"], float, s["id"])


if __name__ == "__main__":
    unittest.main()
