"""auction_value.apply_estimate falls back to past Musick closes (comp_*)
when neither eBay comps nor Claude priced a lot, and only flags such a lot
as a deal in its last 24 hours."""

import os
import sys
import unittest
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import auction_value as av  # noqa: E402


def _ends_in(hours):
    t = datetime.now(timezone.utc) + timedelta(hours=hours)
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def _lot(**kw):
    lot = {
        "title": "Lot #403: 2017 VOLKSWAGEN PASSAT", "category": "Vehicles",
        "current_bid": 950, "num_bids": 12, "auction_ends_at": _ends_in(72),
        "comp_n": 4, "comp_median": 2275, "comp_low": 1500, "comp_high": 3000,
    }
    lot.update(kw)
    return lot


class ClosesValuation(unittest.TestCase):
    def test_prices_from_closes_when_nothing_else(self):
        lot = _lot()
        av.apply_estimate(lot, {})
        self.assertEqual(lot["value_source"], "closes")
        self.assertEqual(lot["estimated_value_mid"], 2275)
        self.assertEqual(lot["estimated_value_low"], 1500)
        self.assertEqual(lot["estimated_value_high"], 3000)
        self.assertEqual(lot["deal_score"], 2275 - 950)

    def test_bids_alone_do_not_flag_a_closes_lot(self):
        lot = _lot(num_bids=40, auction_ends_at=_ends_in(72))
        av.apply_estimate(lot, {})
        self.assertFalse(lot["flagged"])

    def test_closes_lot_flags_in_last_day(self):
        lot = _lot(auction_ends_at=_ends_in(6))
        av.apply_estimate(lot, {})
        self.assertTrue(lot["flagged"])

    def test_too_few_closes_stays_unpriced(self):
        lot = _lot(comp_n=2)
        av.apply_estimate(lot, {})
        self.assertIsNone(lot["value_source"])
        self.assertIsNone(lot["estimated_value_mid"])
        self.assertFalse(lot["flagged"])

    def test_ai_estimate_wins_over_closes(self):
        lot = _lot()
        av.apply_estimate(lot, {"low": 4000, "high": 6000, "note": "x"})
        self.assertEqual(lot["value_source"], "ai")
        self.assertEqual(lot["estimated_value_mid"], 5000)

    def test_ebay_comps_win_over_closes(self):
        lot = _lot(_ebay_comps={"n": 5, "low": 3000, "median": 3500, "high": 4000})
        av.apply_estimate(lot, {})
        self.assertEqual(lot["value_source"], "ebay")
        self.assertEqual(lot["estimated_value_mid"], 3500)

    def test_ebay_lot_still_matures_on_bids(self):
        lot = _lot(_ebay_comps={"n": 5, "low": 3000, "median": 3500, "high": 4000},
                   num_bids=5, auction_ends_at=_ends_in(72))
        av.apply_estimate(lot, {})
        self.assertTrue(lot["flagged"])


if __name__ == "__main__":
    unittest.main()
