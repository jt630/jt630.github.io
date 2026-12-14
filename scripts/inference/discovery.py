#!/usr/bin/env python3
"""Proposal B: the discovery sweep. Looks for pairs of weekly series that move
together, using the Unlikely Correlations method (the Huh-Really- project):
correlate everything with everything, then make the luck of the draw pay for
it with a permutation test and a Benjamini-Hochberg false-discovery cut.

Series, one value per week (weeks run Monday to Sunday by catalog close):
  per auction category  its share of the week's lots, median close, median
                        bids, share of its lots that vanished unsold
  whole auction         lots closed, median close, median bids, share unsold
                        (compared with the calendar only, since every
                        category is part of it)
  calendar              days in the week that fall in a month's last 7 days,
                        and whether the week holds a US federal holiday

Each series is differenced week to week first, so two things that both
simply grew over the autumn don't look related. Pairs are compared at the
same week and with one series a week ahead. Survivors are leads, not
conclusions: every candidate comes out as confidence: low.

  python3 scripts/inference/discovery.py --out research/inference/discovery
"""

import argparse
import collections
import datetime as dt
import itertools
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

MIN_WEEKS = 12
MIN_LOTS_PER_WEEK = 15  # a category-week with fewer closes is a gap, not a value

# Fixed-date and nth-weekday US federal holidays, enough for a calendar flag.
def us_holidays(year):
    def nth(month, weekday, n):
        d = dt.date(year, month, 1)
        d += dt.timedelta(days=(weekday - d.weekday()) % 7)
        return d + dt.timedelta(weeks=n - 1)

    def last(month, weekday):
        d = dt.date(year, month + 1, 1) - dt.timedelta(days=1) if month < 12 else dt.date(year, 12, 31)
        return d - dt.timedelta(days=(d.weekday() - weekday) % 7)
    return {dt.date(year, 1, 1), nth(1, 0, 3), nth(2, 0, 3), last(5, 0), dt.date(year, 6, 19),
            dt.date(year, 7, 4), nth(9, 0, 1), nth(10, 0, 2), dt.date(year, 11, 11),
            nth(11, 3, 4), dt.date(year, 12, 25)}


def week_of(day):
    return day - dt.timedelta(days=day.weekday())


def build_series(history):
    cells = collections.defaultdict(lambda: collections.defaultdict(list))
    for row in history.values():
        closed = c.parse_time(row.get("catalog_closed_at"))
        if not closed:
            continue
        wk = week_of(closed.date())
        for cat in (row.get("category") or "Other", "All lots"):
            cells[cat][wk].append(row)
    weeks = sorted({wk for cat in cells.values() for wk in cat})
    series = {}
    for cat, by_week in cells.items():
        counts, medians, bids, vanished = {}, {}, {}, {}
        for wk in weeks:
            rows = by_week.get(wk, [])
            counts[wk] = len(rows)
            if len(rows) < MIN_LOTS_PER_WEEK:
                continue
            closes = [r["price"] for r in rows if r.get("price_kind") == "close" and r.get("price")]
            if closes:
                medians[wk] = c.median(closes)
            b = [r["num_bids"] for r in rows if r.get("num_bids") is not None]
            if b:
                bids[wk] = c.median(b)
            vanished[wk] = sum(r.get("price_kind") == "vanished" for r in rows) / len(rows)
        if cat == "All lots":
            series[f"{cat}: lots closed"] = counts
        else:
            # A category's raw count mostly tracks how big that week's catalogs
            # were, so every category would "match" every other. Its share of
            # the week's lots doesn't.
            totals = {wk: len(cells["All lots"].get(wk, [])) for wk in weeks}
            series[f"{cat}: share of the week's lots"] = {
                wk: counts[wk] / totals[wk] for wk in weeks if totals[wk] >= MIN_LOTS_PER_WEEK}
        series[f"{cat}: median close"] = medians
        series[f"{cat}: median bids"] = bids
        series[f"{cat}: share unsold"] = vanished
    holidays = set().union(*(us_holidays(y) for y in {w.year for w in weeks} | {w.year + 1 for w in weeks}))
    series["Calendar: days in a month's last week"] = {
        wk: sum((wk + dt.timedelta(days=i) + dt.timedelta(days=7)).month != (wk + dt.timedelta(days=i)).month
                for i in range(7)) for wk in weeks}
    series["Calendar: holiday week"] = {
        wk: int(any(wk + dt.timedelta(days=i) in holidays for i in range(7))) for wk in weeks}
    return weeks, series


def differenced(series, weeks):
    out = {}
    for wk_prev, wk in zip(weeks, weeks[1:]):
        if wk in series and wk_prev in series:
            out[wk] = series[wk] - series[wk_prev]
    return out


def sweep(weeks, series, rounds, q_cut):
    diffs = {}
    for name, s in series.items():
        if name.startswith("Calendar:"):
            diffs[name] = s  # a calendar flag is already "this week", no trend to remove
        else:
            d = differenced(s, weeks)
            if len(d) >= MIN_WEEKS and len(set(d.values())) > 2:
                diffs[name] = d
    tests = []
    for a, b in itertools.combinations(sorted(diffs), 2):
        ga, gb = a.split(":")[0], b.split(":")[0]
        if ga == gb:
            continue  # two measures of the same lots: bids and price move together by design
        if "All lots" in (ga, gb) and "Calendar" not in (ga, gb):
            continue  # a category is part of the whole, so it always matches it
        if a.startswith("Calendar:") and b.startswith("Calendar:"):
            continue
        for lag in (0, 1):
            for x_name, y_name in ((a, b), (b, a)) if lag else ((a, b),):
                xs, ys = [], []
                for wk, xv in diffs[x_name].items():
                    later = wk + dt.timedelta(weeks=lag)
                    if later in diffs[y_name]:
                        xs.append(xv)
                        ys.append(diffs[y_name][later])
                if len(xs) < MIN_WEEKS:
                    continue
                r = c.spearman(xs, ys)
                if r is None:
                    continue
                tests.append({"x": x_name, "y": y_name, "lag": lag, "n": len(xs), "r": r,
                              "p_screen": c.t_pvalue(r, len(xs)), "xs": xs, "ys": ys})
    q = c.benjamini_hochberg([t["p_screen"] for t in tests])
    for t, qv in zip(tests, q):
        t["q_screen"] = qv
    survivors = [t for t in tests if t["q_screen"] <= q_cut * 2]
    for t in survivors:
        t["p_perm"] = c.permutation_pvalue(t["xs"], t["ys"], t["r"], rounds=rounds)
    # Final cut: permutation p, corrected for every test run, not just the survivors.
    final_q = c.benjamini_hochberg([t.get("p_perm", 1.0) if t in survivors else t["p_screen"] for t in tests])
    for t, qv in zip(tests, final_q):
        t["q"] = qv
    leads = sorted((t for t in survivors if t["q"] <= q_cut), key=lambda t: t["q"])
    return tests, diffs, leads


def describe(t):
    rel = "rose together" if t["r"] > 0 else "moved opposite ways"
    when = "in the same week" if t["lag"] == 0 else "with the second a week behind the first"
    return f"Week-to-week changes in {t['x'].lower()} and {t['y'].lower()} {rel} {when}"


def build(args):
    history = c.load_price_history()
    weeks, series = build_series(history)
    tests, diffs, leads = sweep(weeks, series, args.rounds, args.q)
    lines = ["# Discovery sweep (proposal B)", "",
             f"{len(weeks)} weeks of auction closes ({weeks[0]} to {weeks[-1]}), "
             f"{len(series)} series built, {len(diffs)} long enough to test, "
             f"{len(tests)} comparisons run.",
             f"Kept pairs with a false-discovery rate under {c.pct(args.q)} after a "
             f"{args.rounds}-round permutation test.", ""]
    cands = []
    if not leads:
        lines.append(f"Nothing survived. With {len(weeks)} weeks and {len(tests)} comparisons that's "
                     "the honest answer: the strongest pairs below are about what chance alone "
                     "produces. The sweep gets sharper as weeks pile up, and the test suite plants "
                     "a real pattern to show it does catch one.")
    else:
        lines.append("| Lead | Weeks | Rank corr. | Perm. p | FDR q |")
        lines.append("|---|---|---|---|---|")
    for t in leads[: args.top]:
        lines.append(f"| {describe(t)} | {t['n']} | {t['r']:+.2f} | {t['p_perm']:.4f} | {t['q']:.3f} |")
    lines.append("")
    lines.append("Strongest raw pairs, survivors or not, for a feel of the noise floor:")
    lines.append("")
    for t in sorted(tests, key=lambda t: t["p_screen"])[:8]:
        lines.append(f"- {describe(t)}: {t['r']:+.2f} over {t['n']} weeks, q {t['q']:.2f}")

    for i, t in enumerate(leads[: args.top], 1):
        slug = "-".join(w for w in "".join(ch if ch.isalnum() else " " for ch in f"{t['x']} {t['y']}").lower().split())[:60]
        cands.append(c.candidate(
            id=f"discovery-{args.today:%Y-%m}-{slug}",
            title="A pattern worth a second look",
            finding=describe(t) + ".",
            detail=("Found by the discovery sweep: Spearman rank correlation of week-to-week "
                    f"changes, {args.rounds}-round permutation test, Benjamini-Hochberg across all "
                    f"{len(tests)} comparisons. A lead, not a cause: check it against what was "
                    "on the auction calendar those weeks before telling anyone."),
            confidence="low",
            evidence=[("Weeks compared", str(t["n"])), ("Rank correlation", f"{t['r']:+.2f}"),
                      ("Permutation p", f"{t['p_perm']:.4f}"), ("False-discovery q", f"{t['q']:.3f}"),
                      ("Comparisons run", str(len(tests)))],
            sources=["research/price_history/"], sections=["/auctions/"], dashboards=["markets"],
            proposal="B", expires=args.today + dt.timedelta(days=45), today=args.today))
    c.write_outputs(args.out, cands, lines)
    return cands, lines


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default="research/inference/discovery")
    ap.add_argument("--rounds", type=int, default=5000, help="permutation rounds per surviving pair")
    ap.add_argument("--q", type=float, default=0.10, help="false-discovery rate to keep")
    ap.add_argument("--top", type=int, default=5, help="most leads to write as candidates")
    ap.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    args = ap.parse_args(argv)
    cands, lines = build(args)
    print("\n".join(lines))
    print(f"\n{len(cands)} candidate insight(s) written to {args.out}/candidates.yaml")


if __name__ == "__main__":
    main()
