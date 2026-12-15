#!/usr/bin/env python3
"""Proposal A: the report card. Grades the site's own predictions against
what actually happened.

  Auction estimates  Every comparable-sales estimate (comp_median, comp_wavg)
                     the auction bot ever wrote into data/auction_lots.yaml,
                     read back from git history, joined by lot to the closing
                     price in research/price_history.
  Forecaster         Any forecast proposal C saved whose lot has closed since.
  Dinger Palooza     Projected home runs and draft order against the home
                     runs each pick actually hit that week.

It never edits data. Run from a clone with full history (a shallow clone
only sees the last few versions of the auction file):

  python3 scripts/inference/report_card.py --out research/inference/report_card
"""

import argparse
import collections
import glob
import json
import pathlib
import re
import sys

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as c  # noqa: E402

PREDICTORS = ("comp_median", "comp_wavg", "estimated_value_mid")
LOT_RE = re.compile(r"/lot/(\d+)")


def first_predictions(versions):
    """Earliest estimate of each kind per lot. versions: newest first."""
    preds = {}
    for when, data in reversed(versions):
        for lot in (data or {}).get("lots") or []:
            m = LOT_RE.search(lot.get("url") or "")
            if not m:
                continue
            key = (lot.get("platform"), int(m.group(1)))
            for kind in PREDICTORS:
                value = lot.get(kind)
                if isinstance(value, (int, float)) and value > 0:
                    preds.setdefault((key, kind), {
                        "made_at": when, "value": float(value),
                        "category": lot.get("category") or "Other",
                        "title": lot.get("title") or "",
                        "bid_then": lot.get("current_bid"),
                        "comp_n": lot.get("comp_n"),
                    })
    return preds


def grade(pairs):
    """pairs: list of (predicted, actual). Errors are relative to the actual
    close, so a $10 miss on a $20 lot counts more than on a $2,000 one."""
    if not pairs:
        return None
    errs = [abs(p - a) / max(a, 1) for p, a in pairs]
    ratio = [a / p for p, a in pairs if p]
    return {
        "n": len(pairs),
        "median_error": c.median(errs),
        "within_25": sum(e <= 0.25 for e in errs) / len(errs),
        "close_over_pred": c.median(ratio),
    }


def auction_section(repo, history):
    versions, shallow = c.git_versions(repo, "data/auction_lots.yaml")
    preds = first_predictions(versions)
    by_kind = collections.defaultdict(list)
    by_cat = collections.defaultdict(list)
    baseline = []
    for (key, kind), p in preds.items():
        row = history.get(key)
        if not row or row.get("price_kind") != "close" or not row.get("price"):
            continue
        closed = c.parse_time(row.get("catalog_closed_at"))
        if closed and p["made_at"] > closed:
            continue  # estimate written after the close: not a prediction
        by_kind[kind].append((p["value"], row["price"]))
        if kind == "comp_median":
            by_cat[p["category"]].append((p["value"], row["price"]))
            if p["bid_then"]:
                baseline.append((float(p["bid_then"]), row["price"]))
    return {
        "versions": len(versions), "shallow": shallow,
        "lots_estimated": len({k for k, _ in preds}),
        "kinds": {k: grade(v) for k, v in by_kind.items()},
        "categories": {k: grade(v) for k, v in by_cat.items() if len(v) >= 15},
        "baseline": grade(baseline),
    }


def forecaster_section(history, forecasts_path):
    path = pathlib.Path(forecasts_path)
    if not path.exists():
        return None
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    pairs, naive = [], []
    for f in data.get("forecasts") or []:
        row = history.get((f["platform"], f["lot_id"]))
        if row and row.get("price_kind") == "close" and row.get("price"):
            pairs.append((f["forecast"], row["price"]))
            naive.append((max(f["current_bid"], 1), row["price"]))
    return {"made": len(data.get("forecasts") or []), "graded": grade(pairs), "naive": grade(naive)}


def dinger_section(root):
    weeks = []
    proj, order = [], []
    for path in sorted(glob.glob(str(root / "data" / "dinger_palooza" / "results" / "week_*.json"))):
        with open(path, encoding="utf-8") as fh:
            week = json.load(fh)
        if week.get("status") != "final":
            continue
        weeks.append(week["week_number"])
        for member in week.get("members") or []:
            for pick in member.get("picks") or []:
                hrs = pick.get("hrs") or 0
                if pick.get("draft_pick") is not None:
                    order.append((pick["draft_pick"], hrs))
                if pick.get("proj_hr") is not None:
                    proj.append((pick["proj_hr"], hrs))

    def corr(pairs):
        if len(pairs) < 8:
            return None
        x, y = zip(*pairs)
        r = c.spearman(list(x), list(y))
        return {"n": len(pairs), "r": r, "p": c.permutation_pvalue(list(x), list(y), r, rounds=2000) if r is not None else None}

    return {"weeks": weeks, "order": corr(order), "proj": corr(proj),
            "hr_rate_by_round": round_rates(order)}


def round_rates(order):
    buckets = collections.defaultdict(list)
    for pick, hrs in order:
        buckets["picks 1-10" if pick <= 10 else "picks 11-20" if pick <= 20 else "picks 21+"].append(hrs)
    return {k: (len(v), sum(v) / len(v)) for k, v in sorted(buckets.items())}


def build(args):
    history = c.load_price_history()
    auction = auction_section(pathlib.Path(args.repo).resolve(), history)
    forecasts = forecaster_section(history, args.forecasts)
    dinger = dinger_section(c.ROOT)

    cands, lines = [], ["# Report card (proposal A)", ""]
    lines += ["Grades the site's own predictions against what happened. Errors are",
              "measured against the actual close, as a share of it.", ""]

    lines.append("## Auction price estimates")
    lines.append("")
    if auction["shallow"]:
        lines.append("Warning: shallow clone, so only recent versions of the auction file were read.")
        lines.append("")
    lines.append(f"Read {auction['versions']} versions of data/auction_lots.yaml; "
                 f"{auction['lots_estimated']} lots ever had an estimate.")
    lines.append("")
    lines.append("| Estimate | Lots graded | Typical miss | Within 25% | Close vs estimate |")
    lines.append("|---|---|---|---|---|")
    rows = dict(auction["kinds"])
    if auction["baseline"]:
        rows["current bid at the time (baseline)"] = auction["baseline"]
    for kind, g in rows.items():
        lines.append(f"| {kind} | {g['n']} | {c.pct(g['median_error'])} | {c.pct(g['within_25'])} | "
                     f"{g['close_over_pred']:.2f}x |")
    lines.append("")
    cats = sorted(auction["categories"].items(), key=lambda kv: kv[1]["median_error"])
    if cats:
        lines.append("comp_median by category (15+ lots):")
        lines.append("")
        for cat, g in cats:
            lines.append(f"- {cat}: {g['n']} lots, typical miss {c.pct(g['median_error'])}, "
                         f"closes ran {g['close_over_pred']:.2f}x the estimate")
        lines.append("")

    best = min(auction["kinds"].items(), key=lambda kv: kv[1]["median_error"], default=None)
    if best and best[1]["n"] >= 30:
        kind, g = best
        n = g["n"]
        conf = "high" if n >= 300 else "medium" if n >= 100 else "low"
        ev = [(f"{k} typical miss", f"{c.pct(v['median_error'])} over {v['n']} lots") for k, v in auction["kinds"].items()]
        if auction["baseline"]:
            ev.append(("Current bid as a guess", f"{c.pct(auction['baseline']['median_error'])} typical miss"))
        if cats:
            ev.append(("Best category", f"{cats[0][0]} ({c.pct(cats[0][1]['median_error'])} miss)"))
            ev.append(("Worst category", f"{cats[-1][0]} ({c.pct(cats[-1][1]['median_error'])} miss)"))
        cands.append(c.candidate(
            id=f"report-card-auction-estimates-{args.today:%Y-%m}",
            title="How close the auction estimates land",
            finding=(f"The comparable-sales estimate ({kind}) missed the final close by "
                     f"{c.pct(g['median_error'])} on a typical lot, and landed within 25% "
                     f"{c.pct(g['within_25'])} of the time across {n} closed lots."),
            detail=("Each lot's first estimate in the auction file's git history, joined to its "
                    "close in research/price_history. Estimates written after a lot closed are "
                    "left out. Rerun monthly; a drift in the miss means the comps need a look."),
            confidence=conf, evidence=ev,
            sources=["data/auction_lots.yaml (git history)", "research/price_history/"],
            sections=["/auctions/"], dashboards=["markets"], proposal="A", today=args.today))

    lines.append("## Forecaster (proposal C)")
    lines.append("")
    if not forecasts:
        lines.append("No saved forecasts yet. Run proposal C, then rerun this after those lots close.")
    elif not forecasts["graded"]:
        lines.append(f"{forecasts['made']} forecasts saved; none of those lots have closed yet.")
    else:
        g, nv = forecasts["graded"], forecasts["naive"]
        lines.append(f"{g['n']} of {forecasts['made']} forecast lots have closed. Typical miss "
                     f"{c.pct(g['median_error'])} against {c.pct(nv['median_error'])} for the bid alone.")
    lines.append("")

    lines.append("## Dinger Palooza picks")
    lines.append("")
    lines.append(f"Final weeks on file: {', '.join(str(w) for w in dinger['weeks']) or 'none'}.")
    for label, key in (("Draft order vs home runs", "order"), ("Projected HR vs home runs", "proj")):
        s = dinger[key]
        if s:
            lines.append(f"- {label}: {s['n']} picks, rank correlation {s['r']:+.2f} (permutation p {s['p']:.2f})")
        else:
            lines.append(f"- {label}: too few picks to grade")
    for bucket, (n, rate) in dinger["hr_rate_by_round"].items():
        lines.append(f"- {bucket}: {rate:.2f} HR per pick-week ({n} pick-weeks)")
    lines.append("")
    s = dinger["order"]
    if s and s["p"] is not None:
        strong = s["p"] < 0.05 and s["r"] < 0
        rates = dinger["hr_rate_by_round"]
        cands.append(c.candidate(
            id=f"report-card-dinger-draft-order-{args.today:%Y-%m}",
            title="Does draft order predict Dinger homers?",
            finding=(("Earlier draft picks hit more home runs in the weeks on file."
                      if strong else
                      "In the weeks on file, a player's draft spot barely told you how many homers they'd hit that week.")),
            detail=(f"Rank correlation of draft pick number against home runs that week, over "
                    f"{s['n']} pick-weeks from weeks {', '.join(map(str, dinger['weeks']))}. Weeks 4 to 8 "
                    "were never saved, so this is a thin sample."),
            confidence="low",
            evidence=[("Rank correlation", f"{s['r']:+.2f} (p {s['p']:.2f})")] +
                     [(b, f"{r:.2f} HR per pick-week") for b, (_, r) in rates.items()],
            sources=["data/dinger_palooza/results/"], sections=["/dinger-palooza/"],
            dashboards=["news"], proposal="A", today=args.today))

    lines.append("## Not graded yet")
    lines.append("")
    lines.append("- Forester service schedule: the file lists features, not dated predictions.")
    lines.append("- Car deal ratings: listings aren't followed to a sale price.")
    c.write_outputs(args.out, cands, lines)
    return cands, lines


def main(argv=None):
    import datetime as dt
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", default=str(c.ROOT), help="clone whose git history holds the old auction files (needs full history)")
    ap.add_argument("--out", default="research/inference/report_card")
    ap.add_argument("--forecasts", default="research/inference/forecaster/forecasts.yaml")
    ap.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    args = ap.parse_args(argv)
    cands, lines = build(args)
    print("\n".join(lines))
    print(f"\n{len(cands)} candidate insight(s) written to {args.out}/candidates.yaml")


if __name__ == "__main__":
    main()
