#!/usr/bin/env python3
"""Proposal C: the forecaster. Predicts where an open auction lot will close
from its current bid and how long it has left, learned from every lot the
auction bot watched while it was open (research/price_history/_live_seen.jsonl)
and then saw close.

Model: close = current bid x a lift. The lift comes from past lots in the
same category, with a similar bid size and similar hours left: the ratio
that keeps the typical miss smallest (a median of close/bid weighted by
bid/close). Cells with too few past lots fall back to coarser ones
(category and hours, then hours alone). The lift is then shrunk toward
"no change" by a factor picked on the latest two weeks of the training
data, because how much bids climb late moves from month to month.
Deliberately simple, so it's easy to see why it said what it said.

It backtests itself first: trains on every month but the latest and
forecasts the latest, against the plain "it'll close at the current bid"
guess. Then it forecasts the lots open in data/auction_lots.yaml and saves
them, so the report card (proposal A) can grade them once they close.

  python3 scripts/inference/forecaster.py --out research/inference/forecaster
"""

import argparse
import collections
import datetime as dt
import pathlib
import sys

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

MIN_CELL = 25


def hours_bucket(hours):
    for edge, label in ((2, "under 2h"), (6, "2-6h"), (12, "6-12h"), (24, "12-24h"), (72, "1-3 days")):
        if hours < edge:
            return label
    return "3+ days"


def bid_bucket(bid):
    for edge, label in ((10, "under $10"), (50, "$10-50"), (250, "$50-250"), (1000, "$250-1k")):
        if bid < edge:
            return label
    return "$1k+"


def examples(history, live):
    """One example per closed lot: its last open sighting and its close."""
    out = []
    for key, sightings in live.items():
        row = history.get(key)
        if not row or row.get("price_kind") != "close" or not row.get("price"):
            continue
        closed = c.parse_time(row.get("catalog_closed_at"))
        if not closed:
            continue
        before = [s for s in sightings if c.parse_time(s["observed_at"]) < closed]
        if not before:
            continue
        last = max(before, key=lambda s: s["observed_at"])
        bid = last.get("last_bid") or 0
        if bid <= 0:
            continue
        hours = (closed - c.parse_time(last["observed_at"])).total_seconds() / 3600
        out.append({"category": row.get("category") or "Other", "bid": float(bid), "hours": hours,
                    "close": float(row["price"]), "month": closed.strftime("%Y-%m"), "closed": closed,
                    "title": row.get("title") or ""})
    return out


SHRINK_CHOICES = (0.0, 0.25, 0.5, 0.75, 1.0)
TUNE_DAYS = 14


def lift_of(ratios):
    """The lift that minimises the typical miss measured against the close:
    a median of close/bid, each weighted by bid/close."""
    pairs = sorted((r, 1 / r) for r in ratios if r > 0)
    total, acc = sum(w for _, w in pairs), 0.0
    for r, w in pairs:
        acc += w
        if acc >= total / 2:
            return r
    return 1.0


def typical_miss(pairs):
    errs = [abs(p - a) / max(a, 1) for p, a in pairs]
    return {"n": len(errs), "median_error": c.median(errs),
            "within_25": sum(x <= 0.25 for x in errs) / len(errs)} if errs else None


class Model:
    def __init__(self, train, shrink=None):
        self.cells = collections.defaultdict(list)
        for e in train:
            r = e["close"] / e["bid"]
            hb, bb = hours_bucket(e["hours"]), bid_bucket(e["bid"])
            for key in self.keys(e["category"], hb, bb):
                self.cells[key].append(r)
        self.table = {k: (lift_of(v), len(v)) for k, v in self.cells.items()}
        self.shrink = self.tune(train) if shrink is None else shrink

    @staticmethod
    def tune(train):
        """Pick the shrink factor on the last TUNE_DAYS of the training data,
        fitting lifts on what came before it. No peeking at the test month."""
        if not train:
            return 1.0
        cut = max(e["closed"] for e in train) - dt.timedelta(days=TUNE_DAYS)
        fit = [e for e in train if e["closed"] <= cut]
        hold = [e for e in train if e["closed"] > cut]
        if len(fit) < 200 or len(hold) < 100:
            return 0.5
        inner = Model(fit, shrink=1.0)
        best = min(SHRINK_CHOICES, key=lambda s: typical_miss(
            [(inner.predict(e["category"], e["bid"], e["hours"], shrink=s)[0], e["close"]) for e in hold])["median_error"])
        return best

    @staticmethod
    def keys(cat, hb, bb):
        return [("cat+hours+bid", cat, hb, bb), ("cat+hours", cat, hb, None),
                ("hours+bid", None, hb, bb), ("hours", None, hb, None), ("all", None, None, None)]

    def multiplier(self, cat, bid, hours):
        for key in self.keys(cat, hours_bucket(hours), bid_bucket(bid)):
            m, n = self.table.get(key, (None, 0))
            if n >= MIN_CELL or key[0] == "all":
                return (m or 1.0), key[0], n
        return 1.0, "none", 0

    def predict(self, cat, bid, hours, shrink=None):
        m, level, n = self.multiplier(cat, bid, hours)
        s = self.shrink if shrink is None else shrink
        return max(bid, bid * (1 + s * (m - 1))), level, n


def backtest(exs):
    months = sorted({e["month"] for e in exs})
    if len(months) < 2:
        return None
    test_month = months[-1]
    train = [e for e in exs if e["month"] != test_month]
    test = [e for e in exs if e["month"] == test_month]
    model = Model(train)
    model_pairs = [(model.predict(e["category"], e["bid"], e["hours"])[0], e["close"]) for e in test]
    naive_pairs = [(e["bid"], e["close"]) for e in test]
    by_cat = collections.defaultdict(lambda: ([], []))
    for e, mp, np_ in zip(test, model_pairs, naive_pairs):
        by_cat[e["category"]][0].append(mp)
        by_cat[e["category"]][1].append(np_)

    err = typical_miss
    return {"train_months": months[:-1], "test_month": test_month, "train_n": len(train),
            "shrink": model.shrink,
            "model": err(model_pairs), "naive": err(naive_pairs),
            "categories": {k: (err(m), err(n)) for k, (m, n) in by_cat.items() if len(m) >= 40}}


def open_lots(path, now):
    data = yaml.safe_load(pathlib.Path(path).read_text(encoding="utf-8")) or {}
    out = []
    for lot in data.get("lots") or []:
        url = lot.get("url") or ""
        try:
            lot_id = int(url.split("/lot/")[1].split("/")[0])
        except (IndexError, ValueError):
            continue
        ends = c.parse_time(lot.get("auction_ends_at") or lot.get("close_time"))
        bid = lot.get("current_bid")
        if not ends or not bid or ends <= now:
            continue
        out.append({"platform": lot.get("platform"), "lot_id": lot_id, "title": lot.get("title"),
                    "category": lot.get("category") or "Other", "current_bid": float(bid),
                    "hours_left": (ends - now).total_seconds() / 3600, "ends_at": ends.isoformat()})
    return out


def build(args):
    history = c.load_price_history()
    exs = examples(history, c.load_live_seen())
    bt = backtest(exs)
    model = Model(exs)
    now = c.parse_time(args.now) if args.now else dt.datetime.now(dt.timezone.utc)
    forecasts = []
    for lot in open_lots(args.lots, now):
        pred, level, n = model.predict(lot["category"], lot["current_bid"], lot["hours_left"])
        forecasts.append({**lot, "hours_left": round(lot["hours_left"], 1), "forecast": round(pred),
                          "basis": f"{level} ({n} past lots)", "made_at": now.isoformat()})

    lines = ["# Forecaster (proposal C)", "",
             f"Learned from {len(exs)} lots seen open and then closed.", ""]
    cands = []
    if bt:
        m, nv = bt["model"], bt["naive"]
        lines += [f"## Backtest: trained on {', '.join(bt['train_months'])} ({bt['train_n']} lots), "
                  f"forecast {bt['test_month']} ({m['n']} lots)", "",
                  "| Guess | Typical miss | Within 25% |", "|---|---|---|",
                  f"| Forecaster | {c.pct(m['median_error'], 1)} | {c.pct(m['within_25'])} |",
                  f"| Current bid as the close | {c.pct(nv['median_error'], 1)} | {c.pct(nv['within_25'])} |", ""]
        if bt["categories"]:
            lines.append("By category (40+ test lots), forecaster vs current bid:")
            lines.append("")
            for cat, (mc, nc) in sorted(bt["categories"].items(), key=lambda kv: kv[1][0]["median_error"]):
                lines.append(f"- {cat}: {c.pct(mc['median_error'])} vs {c.pct(nc['median_error'])} over {mc['n']} lots")
            lines.append("")
        lines.append(f"Shrink factor picked on the training data's last {TUNE_DAYS} days: {bt['shrink']} "
                     f"(0 = trust the bid, 1 = trust the full lift). Live model uses {model.shrink}.")
        lines.append("")
        gain = nv["median_error"] - m["median_error"]
        if gain >= 0.01:
            title = "Auction bids keep climbing near the close"
            finding = (f"A lot's bid a few hours before the close understated where it ended. Scaling it "
                       f"by what similar past lots did cut the typical miss from "
                       f"{c.pct(nv['median_error'], 1)} to {c.pct(m['median_error'], 1)}.")
        elif m["within_25"] > nv["within_25"] + 0.02:
            title = "Late auction bids still climb a little"
            finding = (f"Scaling a late bid by what similar past lots did landed within 25% of the close "
                       f"{c.pct(m['within_25'])} of the time, against {c.pct(nv['within_25'])} for the bid "
                       f"alone, though the typical miss stayed about the same "
                       f"({c.pct(m['median_error'], 1)} vs {c.pct(nv['median_error'], 1)}).")
        else:
            title = "Late bids are a fair guess at the close"
            finding = (f"Scaling a late bid by past lots didn't beat the bid itself "
                       f"({c.pct(m['median_error'], 1)} vs {c.pct(nv['median_error'], 1)} typical miss).")
        cands.append(c.candidate(
            id=f"forecaster-backtest-{args.today:%Y-%m}",
            title=title,
            finding=finding,
            detail=(f"Backtest: trained on {', '.join(bt['train_months'])}, tested on {bt['test_month']}. "
                    f"The lift comes from past close-to-bid ratios by category, bid size and hours "
                    f"left, keeping {c.pct(bt['shrink'])} of that lift (picked on the last two weeks of the "
                    f"training data). Bids were last seen 2 to 10 hours before most closes, so this says nothing "
                    "yet about bids days out."),
            confidence="medium" if m["n"] >= 500 else "low",
            evidence=[("Test lots", str(m["n"])), ("Forecaster typical miss", c.pct(m["median_error"], 1)),
                      ("Bid-alone typical miss", c.pct(nv["median_error"], 1)),
                      ("Bid-alone within 25%", c.pct(nv["within_25"])),
                      ("Forecaster within 25%", c.pct(m["within_25"]))],
            sources=["research/price_history/_live_seen.jsonl", "research/price_history/"],
            sections=["/auctions/"], dashboards=["markets"], proposal="C", today=args.today))

    lines.append(f"## Open lots: {len(forecasts)} forecast")
    lines.append("")
    if forecasts:
        lines.append("| Lot | Bid now | Hours left | Forecast close | Basis |")
        lines.append("|---|---|---|---|---|")
        for f in sorted(forecasts, key=lambda f: -f["forecast"])[:20]:
            lines.append(f"| {f['title'][:60]} | {c.money(f['current_bid'])} | {f['hours_left']} | "
                         f"{c.money(f['forecast'])} | {f['basis']} |")
    else:
        lines.append("No open lots with a bid and an end time in the auction file right now.")
    lines.append("")
    lines.append("Saved to forecasts.yaml; the report card grades these once they close.")

    out = c.write_outputs(args.out, cands, lines)
    with open(out / "forecasts.yaml", "w", encoding="utf-8") as fh:
        fh.write("# Close forecasts for lots that were open when the forecaster ran.\n"
                 "# Graded by scripts/inference/report_card.py once they close.\n")
        yaml.safe_dump({"made_at": now.isoformat(), "forecasts": forecasts}, fh, sort_keys=False,
                       allow_unicode=True, width=100)
    return cands, lines


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default="research/inference/forecaster")
    ap.add_argument("--lots", default=str(c.ROOT / "data" / "auction_lots.yaml"))
    ap.add_argument("--now", help="pretend it's this time (ISO), for tests")
    ap.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    args = ap.parse_args(argv)
    cands, lines = build(args)
    print("\n".join(lines))
    print(f"\n{len(cands)} candidate insight(s) written to {args.out}/candidates.yaml")


if __name__ == "__main__":
    main()
