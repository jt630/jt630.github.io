"""hub_snapshot.py builds a snapshot the Lab Insights pages can render."""

import os
import sys
import unittest
from datetime import date

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

import hub_snapshot  # noqa: E402


class HubSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.snap = hub_snapshot.build(date(2026, 12, 11))

    def test_shape(self):
        self.assertEqual(self.snap["date"], "2026-12-11")
        for key in ("metrics", "checks", "stamps", "series"):
            self.assertIn(key, self.snap)

    def test_metric_rows_are_renderable(self):
        keys = set()
        for m in self.snap["metrics"]:
            for field in ("key", "label", "value", "section"):
                self.assertIn(field, m)
            self.assertIsInstance(m["value"], (int, float))
            self.assertTrue(m["section"].startswith("/"), m)
            self.assertNotIn(m["key"], keys, "metric keys must be unique")
            keys.add(m["key"])

    def test_checks_are_booleans(self):
        for c in self.snap["checks"]:
            self.assertIsInstance(c["ok"], bool)
            self.assertTrue(c["name"] and c["detail"])

    def test_monthly_series_sorted(self):
        months = [m["month"] for m in self.snap["series"].get("auction_closes_by_month", [])]
        self.assertEqual(months, sorted(months))


if __name__ == "__main__":
    unittest.main()
