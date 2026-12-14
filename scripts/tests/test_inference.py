"""Tests for the three Lab inference-engine proposals (scripts/inference/).

Small made-up data only, so these run in a second or two and never depend
on what the auction bot collected this week.
"""

import datetime as dt
import pathlib
import random
import sys
import tempfile
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "inference"))

import common  # noqa: E402
import discovery  # noqa: E402
import forecaster  # noqa: E402
import report_card  # noqa: E402

UTC = dt.timezone.utc
INSIGHT_FIELDS = {"id", "date", "title", "finding", "detail", "confidence", "evidence",
                  "sources", "sections", "dashboards", "status", "by"}


class StatsTests(unittest.TestCase):
    def test_ranks_share_ties(self):
        self.assertEqual(common.ranks([10, 20, 20, 5]), [2.0, 3.5, 3.5, 1.0])

    def test_spearman_monotone(self):
        self.assertAlmostEqual(common.spearman([1, 2, 3, 4], [1, 4, 9, 16]), 1.0)
        self.assertAlmostEqual(common.spearman([1, 2, 3, 4], [4, 3, 2, 1]), -1.0)
        self.assertIsNone(common.spearman([1, 1, 1], [1, 2, 3]))

    def test_benjamini_hochberg(self):
        q = common.benjamini_hochberg([0.01, 0.04, 0.03, 0.5])
        self.assertEqual([round(v, 4) for v in q], [0.04, 0.0533, 0.0533, 0.5])

    def test_permutation_pvalue_floor_and_noise(self):
        x = list(range(20))
        self.assertLess(common.permutation_pvalue(x, x, 1.0, rounds=200), 0.01)
        rng = random.Random(1)
        y = [rng.random() for _ in x]
        r = common.spearman(x, y)
        self.assertGreater(common.permutation_pvalue(x, y, r, rounds=200), 0.05)

    def test_candidate_matches_insights_contract(self):
        cand = common.candidate(id="x", title="t", finding="f", detail="d", confidence="low",
                                evidence=[("a", "1")], sources=["s"], sections=["/auctions/"],
                                dashboards=["markets"], proposal="B", today=dt.date(2026, 12, 14))
        self.assertTrue(INSIGHT_FIELDS <= set(cand))
        self.assertEqual(cand["status"], "proposed")
        self.assertEqual(cand["evidence"], [{"label": "a", "value": "1"}])
        with tempfile.TemporaryDirectory() as tmp:
            common.write_outputs(tmp, [cand], ["# r"])
            back = yaml.safe_load(pathlib.Path(tmp, "candidates.yaml").read_text())
            self.assertEqual(back["candidates"][0]["id"], "x")


class ReportCardTests(unittest.TestCase):
    def lot(self, lot_id, **kw):
        return {"platform": "musick", "url": f"https://x/lot/{lot_id}/y", "category": "Vehicles", **kw}

    def test_first_prediction_wins(self):
        t1 = dt.datetime(2026, 10, 1, tzinfo=UTC)
        t2 = dt.datetime(2026, 10, 2, tzinfo=UTC)
        versions = [  # newest first, like git log
            (t2, {"lots": [self.lot(7, comp_median=900)]}),
            (t1, {"lots": [self.lot(7, comp_median=1000), self.lot(8, comp_median=None)]}),
        ]
        preds = report_card.first_predictions(versions)
        self.assertEqual(preds[(("musick", 7), "comp_median")]["value"], 1000)
        self.assertNotIn((("musick", 8), "comp_median"), preds)

    def test_grade(self):
        g = report_card.grade([(100, 100), (100, 200), (100, 80)])
        self.assertEqual(g["n"], 3)
        self.assertAlmostEqual(g["median_error"], 0.25)
        self.assertAlmostEqual(g["within_25"], 2 / 3)

    def test_round_rates(self):
        rates = report_card.round_rates([(1, 2), (5, 0), (15, 1), (30, 0)])
        self.assertEqual(rates["picks 1-10"], (2, 1.0))
        self.assertEqual(rates["picks 21+"], (1, 0.0))


class DiscoveryTests(unittest.TestCase):
    def weeks(self, n):
        start = dt.date(2026, 7, 6)
        return [start + dt.timedelta(weeks=i) for i in range(n)]

    def test_catches_a_planted_pattern_and_drops_noise(self):
        rng = random.Random(3)
        weeks = self.weeks(30)
        level_a = level_b = 0.0
        series = {"Tools: median close": {}, "Vehicles: share unsold": {}, "Bikes: median bids": {}}
        for wk in weeks:
            d = rng.gauss(0, 1)
            level_a += d
            level_b += d + rng.gauss(0, 0.3)
            series["Tools: median close"][wk] = level_a
            series["Vehicles: share unsold"][wk] = level_b
            series["Bikes: median bids"][wk] = rng.gauss(0, 1)
        tests, _, leads = discovery.sweep(weeks, series, rounds=300, q_cut=0.1)
        # The planted pair comes out on top. Noise can still clear the bar now
        # and then (that's what a 10% false-discovery rate means), so the test
        # checks the ranking, not that noise never shows up.
        self.assertTrue(leads)
        self.assertEqual((leads[0]["x"], leads[0]["y"]), ("Tools: median close", "Vehicles: share unsold"))
        self.assertGreater(leads[0]["r"], 0.8)
        noise = [t for t in tests if "Bikes" in t["x"] or "Bikes" in t["y"]]
        self.assertTrue(all(abs(t["r"]) < leads[0]["r"] for t in noise))

    def test_never_pairs_a_category_with_itself_or_the_whole(self):
        weeks = self.weeks(20)
        s = {wk: i * (i % 3) for i, wk in enumerate(weeks)}
        series = {"Tools: median close": dict(s), "Tools: median bids": dict(s),
                  "All lots: median close": dict(s)}
        tests, _, _ = discovery.sweep(weeks, series, rounds=50, q_cut=0.1)
        self.assertEqual(tests, [])

    def test_holidays(self):
        h = discovery.us_holidays(2026)
        self.assertIn(dt.date(2026, 11, 26), h)  # Thanksgiving
        self.assertIn(dt.date(2026, 9, 7), h)    # Labor Day


class ForecasterTests(unittest.TestCase):
    def ex(self, bid, close, hours, day, cat="Tools"):
        closed = dt.datetime(2026, 10, 1, tzinfo=UTC) + dt.timedelta(days=day)
        return {"category": cat, "bid": bid, "close": close, "hours": hours,
                "month": closed.strftime("%Y-%m"), "closed": closed, "title": ""}

    def test_buckets(self):
        self.assertEqual(forecaster.hours_bucket(1), "under 2h")
        self.assertEqual(forecaster.hours_bucket(30), "1-3 days")
        self.assertEqual(forecaster.bid_bucket(500), "$250-1k")

    def test_lift_minimises_relative_miss(self):
        self.assertEqual(forecaster.lift_of([1.0, 1.0, 1.0]), 1.0)
        self.assertLess(forecaster.lift_of([1.0, 1.2, 3.0]), 1.5)

    def test_learns_a_lift_and_never_forecasts_below_the_bid(self):
        train = [self.ex(100, 130, 8, d % 25) for d in range(300)]
        model = forecaster.Model(train, shrink=1.0)
        pred, level, _ = model.predict("Tools", 100, 8)
        self.assertAlmostEqual(pred, 130)
        self.assertEqual(level, "cat+hours+bid")
        falling = forecaster.Model([self.ex(100, 50, 8, d % 25) for d in range(300)], shrink=1.0)
        self.assertEqual(falling.predict("Tools", 100, 8)[0], 100)

    def test_falls_back_to_coarser_cells(self):
        train = [self.ex(100, 120, 8, d % 25) for d in range(60)]
        model = forecaster.Model(train, shrink=1.0)
        self.assertEqual(model.predict("Jewelry", 100, 8)[1], "hours+bid")

    def test_backtest_holds_out_the_last_month(self):
        exs = [self.ex(100, 120, 8, d % 60) for d in range(400)]
        bt = forecaster.backtest(exs)
        self.assertEqual(bt["test_month"], "2026-11")
        self.assertEqual(bt["train_months"], ["2026-10"])
        self.assertLess(bt["model"]["median_error"], bt["naive"]["median_error"])

    def test_open_lots_skip_closed_and_unbid(self):
        now = dt.datetime(2026, 12, 14, 12, tzinfo=UTC)
        lots = {"lots": [
            {"platform": "musick", "url": "https://x/lot/1/a", "current_bid": 50,
             "auction_ends_at": "2026-12-14T20:00:00Z"},
            {"platform": "musick", "url": "https://x/lot/2/a", "current_bid": 50,
             "auction_ends_at": "2026-12-14T08:00:00Z"},
            {"platform": "musick", "url": "https://x/lot/3/a", "current_bid": None,
             "auction_ends_at": "2026-12-14T20:00:00Z"},
        ]}
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp, "lots.yaml")
            p.write_text(yaml.safe_dump(lots))
            got = forecaster.open_lots(p, now)
        self.assertEqual([g["lot_id"] for g in got], [1])
        self.assertAlmostEqual(got[0]["hours_left"], 8)


if __name__ == "__main__":
    unittest.main()
