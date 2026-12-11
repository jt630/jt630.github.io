#!/usr/bin/env python3
"""Capture a dated snapshot of what the site's data feeds hold right now.

The Dashboards > Lab Insights pages (/insights/) read the result. One file per
day goes to data/hub/snapshots/YYYY-MM-DD.yaml; re-running on the same day
overwrites that day's file. Spec and data contract: DASHBOARDS.md.

What a snapshot holds:
  metrics  - one row per number worth tracking over time (key, label, value)
  series   - longer series recomputed from archives Hugo can't read itself
             (research/price_history/*.jsonl is outside data/ on purpose)
  checks   - plain yes/no health checks the Monitoring page shows
  stamps   - "newest record" times for feeds that live outside data/

Run:  python scripts/hub_snapshot.py            # today's date
      python scripts/hub_snapshot.py --date 2026-12-11 --dry-run
Only reads repo files; makes no network calls.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import statistics
from datetime import date, datetime, timezone

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA = os.path.join(ROOT, "data")
OUT_DIR = os.path.join(DATA, "hub", "snapshots")
PRICE_HISTORY = os.path.join(ROOT, "research", "price_history")


def _load(rel):
    path = os.path.join(DATA, rel)
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        if path.endswith(".json"):
            return json.load(f)
        return yaml.safe_load(f)


def _metric(metrics, key, label, value, section, unit=None):
    if value is None:
        return
    row = {"key": key, "label": label, "value": value, "section": section}
    if unit:
        row["unit"] = unit
    metrics.append(row)


def _parse_ts(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def auction_metrics(metrics, checks):
    d = _load("auction_lots.yaml")
    if not d:
        return
    lots = d.get("lots") or []
    live = len(lots)
    with_comps = sum(1 for l in lots if l.get("comp_n"))
    valued = sum(1 for l in lots if l.get("estimated_value_mid") is not None)
    flagged = sum(1 for l in lots if l.get("flagged"))
    rare = sum(1 for l in lots if l.get("rare"))
    _metric(metrics, "auctions.live_lots", "Watched lots open now", live, "/auctions/")
    _metric(metrics, "auctions.with_comps", "Open lots with past-sale comps", with_comps, "/auctions/")
    _metric(metrics, "auctions.ai_valued", "Open lots with an AI value estimate", valued, "/auctions/")
    _metric(metrics, "auctions.flagged_deals", "Open lots flagged as deals", flagged, "/auctions/")
    _metric(metrics, "auctions.rare", "Open lots from rare searches", rare, "/auctions/")
    if live:
        checks.append({
            "key": "auctions.ai_values",
            "name": "AI value estimates on open lots",
            "ok": valued > 0,
            "detail": f"{valued} of {live} open lots have an estimate.",
            "page": "/auctions/",
        })


def price_history_series(metrics, checks, series, stamps, today):
    files = sorted(glob.glob(os.path.join(PRICE_HISTORY, "20??-??.jsonl")))
    months = []
    total_closed = 0
    newest = None
    for path in files:
        month = os.path.basename(path)[:7]
        closed, vanished, wl = [], 0, 0
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                r = json.loads(line)
                kind = r.get("price_kind")
                if kind == "vanished":
                    vanished += 1
                elif kind == "close" and r.get("price") is not None:
                    closed.append(r["price"])
                    if r.get("watchlist_matches"):
                        wl += 1
                    ts = _parse_ts(r.get("catalog_closed_at"))
                    if ts and (newest is None or ts > newest):
                        newest = ts
        if not closed and not vanished:
            continue
        total_closed += len(closed)
        months.append({
            "month": month,
            "closed": len(closed),
            "median_close": statistics.median(closed) if closed else None,
            "total_dollars": round(sum(closed)),
            "vanished": vanished,
            "watchlist_share": round(wl / len(closed), 3) if closed else None,
        })
    if not months:
        return
    series["auction_closes_by_month"] = months
    _metric(metrics, "price_history.closed_total", "Closed auction sales on record", total_closed, "/auctions/")
    if newest:
        stamps["price_history.newest_close"] = newest.strftime("%Y-%m-%dT%H:%M:%SZ")
        now = datetime.now(timezone.utc)
        ref = now if now.date() == today else datetime.combine(today, datetime.max.time(), tzinfo=timezone.utc)
        age = (ref - newest).days
        checks.append({
            "key": "price_history.recent",
            "name": "Closed-sale prices recorded in the last 14 days",
            "ok": age <= 14,
            "detail": f"Newest closed sale on record is from {newest:%b %-d} ({age} days before this snapshot).",
            "page": "/auctions/",
        })


def dinger_metrics(metrics):
    s = _load("dinger_palooza/standings.json")
    if not s or not s.get("members"):
        return
    ranked = sorted(s["members"], key=lambda m: m.get("total_points", 0), reverse=True)
    lead = ranked[0]
    _metric(metrics, "dinger.leader_points", f"Dinger Palooza leader points ({lead['name']})",
            lead.get("total_points"), "/dinger-palooza/")
    if len(ranked) > 1:
        _metric(metrics, "dinger.lead_margin", "Dinger Palooza lead over 2nd place",
                lead.get("total_points", 0) - ranked[1].get("total_points", 0), "/dinger-palooza/", "pts")
    _metric(metrics, "dinger.weeks", "Dinger Palooza weeks scored", s.get("total_weeks"), "/dinger-palooza/")


def lab_metrics(metrics):
    api = _load("api_map.yaml")
    if api:
        apis = [a for c in api.get("clusters", []) for a in c.get("apis", [])]
        _metric(metrics, "apis.mapped", "Free data sources mapped", len(apis), "/apis/")
        _metric(metrics, "apis.built", "Mapped sources wired into a page", sum(1 for a in apis if a.get("status") == "built"), "/apis/")
    monkeys = _load("monkey_registry.yaml")
    if monkeys is not None:
        ms = monkeys.get("monkeys") or []
        _metric(metrics, "monkeys.coins", "Monkey coins minted", sum(m.get("total_coins", 0) for m in ms), "/monkeys/")
    cp = _load("coasters/analysis/cross-profile.json")
    if cp:
        summ = (cp.get("data") or {}).get("summary") or {}
        credits = sum((v or {}).get("credits", 0) for v in summ.values())
        _metric(metrics, "coasters.credits", "Coaster credits logged (Jay + Kay)", credits, "/coasters/")


def insight_metrics(metrics):
    ins = _load("hub/insights.yaml") or {}
    items = ins.get("insights") or []
    _metric(metrics, "hub.insights", "Lab insights published", sum(1 for i in items if i.get("status", "open") != "retired"), "/insights/")


def build(today: date) -> dict:
    metrics, checks, series, stamps = [], [], {}, {}
    auction_metrics(metrics, checks)
    price_history_series(metrics, checks, series, stamps, today)
    dinger_metrics(metrics)
    lab_metrics(metrics)
    insight_metrics(metrics)
    return {
        "date": today.isoformat(),
        "captured_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "producer": "scripts/hub_snapshot.py",
        "metrics": metrics,
        "checks": checks,
        "stamps": stamps,
        "series": series,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--date", help="snapshot date, YYYY-MM-DD (default: today, UTC)")
    ap.add_argument("--dry-run", action="store_true", help="print instead of writing")
    args = ap.parse_args()
    today = date.fromisoformat(args.date) if args.date else datetime.now(timezone.utc).date()
    snap = build(today)
    text = yaml.safe_dump(snap, sort_keys=False, allow_unicode=True, width=100)
    if args.dry_run:
        print(text)
        return
    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, f"{today.isoformat()}.yaml")
    with open(out, "w", encoding="utf-8") as f:
        f.write("# Written by scripts/hub_snapshot.py - do not hand-edit; re-run instead.\n")
        f.write(text)
    print(f"wrote {os.path.relpath(out, ROOT)}: {len(snap['metrics'])} metrics, {len(snap['checks'])} checks")


if __name__ == "__main__":
    main()
