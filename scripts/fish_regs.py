#!/usr/bin/env python3
"""Look up official Idaho fishing rules (IDFG Fishing Planner) for any water.

Why this exists: the /fishing/ page rates CONDITIONS (flow, temp, weather). It
knows nothing about LEGALITY. A creek can score 80 and be closed. This script
reads the rules straight from IDFG so the check is fast and repeatable.

  python scripts/fish_regs.py water 70008                  # rules for one water
  python scripts/fish_regs.py spots                        # every spot in data/fishing.yaml
  python scripts/fish_regs.py spots --on 2026-12-01        # ...with a date to reason about

Finding a water's ID: open https://idfg.idaho.gov/ifwis/fishingplanner/ in a
browser, search the water, and copy the number at the end of its URL
(.../water/70008). Rivers are split into stretches with DIFFERENT rules, so
check which stretch you will actually fish.

Data source: IDFG Fishing Planner water pages (public, no key). This script
deliberately does NOT use the planner's name-search API: it returns 403 to
scripts, and a block is a stop sign here, not something to route around. The
script identifies itself honestly in the User-Agent and fetches only the pages
you ask for.

The script PRINTS the rules; it does not decide legality. Seasonal rules are
free text ("December 1 through March 31 - trout - catch-and-release") and the
reader (you, or Claude via /fish-regs) applies them to the trip date.

Stdlib only.
"""
import argparse
import html
import re
import sys
import urllib.request
from pathlib import Path

BASE = "https://idfg.idaho.gov/ifwis/fishingplanner"
UA = "almondfarm-fish-regs/1.0 (personal fishing-trip planning script)"
ROOT = Path(__file__).resolve().parent.parent
FISHING_YAML = ROOT / "data" / "fishing.yaml"

# Bag-limit blocks shown by default (substring match, case-insensitive).
DEFAULT_SPECIES = ("trout", "whitefish", "bass", "bull", "steelhead", "salmon",
                   "sturgeon", "kokanee")

# Rules the planner page doesn't cover. Printed as reminders, never skipped.
NOT_IDFG = {
    "OR": ("Oregon water: IDFG rules do NOT apply. You need an Oregon license "
           "and the ODFW zone rules.\n"
           "  https://www.eregulations.com/oregon/fishing\n"
           "  https://myodfw.com/fishing"),
}
CHECK_ALSO = (
    "Always also check: in-season changes and emergency closures at "
    "https://idfg.idaho.gov/rules/fishing, and that your license is current."
)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def text_of(page):
    page = re.sub(r"(?s)<(script|style).*?</\1>", "", page)
    page = html.unescape(re.sub(r"<[^>]+>", "\n", page))
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", page)).strip()


def water_id(arg):
    """Accept a planner water ID, or a full planner URL that ends in one."""
    m = re.search(r"(\d{4,})\s*$", str(arg).strip().rstrip("/"))
    if not m:
        sys.exit("Give a planner water ID (the number at the end of the "
                 "planner URL), e.g. 70008. This tool does not search by name.")
    return m.group(1)


def parse_water(wid):
    t = text_of(get(f"{BASE}/water/{wid}"))
    title = re.search(r"^(.*?) \| Idaho Fishing Planner", t, re.M)
    miles = re.search(r"is ([\d.]+) miles in length", t)
    a = t.find("Fishing Rules")
    end = t.find("Find an error?")
    rules = t[a:end] if a >= 0 else ""
    bag = re.search(r"\n([A-Za-z ]+) Region Bag Limits\n", rules)
    # The page says "Special Rules" twice: once in boilerplate, once for the
    # water's actual rules right before the regional limits. Take the last one.
    sp = rules.rfind("Special Rules", 0, bag.start()) if bag else rules.find("Special Rules")
    special = rules[sp + len("Special Rules"):bag.start()] if sp >= 0 and bag else ""
    limits = rules[bag.end():] if bag else ""
    return {
        "id": wid,
        "name": title.group(1).strip() if title else wid,
        "miles": miles.group(1) if miles else None,
        "region_bag": (bag.group(1).strip() + " Region") if bag else "?",
        "header": rules[:sp].strip() if sp >= 0 else rules[:300],
        "special": special.strip(),
        "limits": limits.strip(),
        "url": f"{BASE}/water/{wid}",
    }


def limit_blocks(limits):
    """Split the bag-limit text into {species-heading: body}. Headings are the
    short lines that precede the body, so this is a best-effort grouping."""
    heads = ["Bass", "Brook Trout", "Bull Trout", "Kokanee", "Salmon",
             "Steelhead", "Sturgeon", "Tiger Muskie", "Trout", "Walleye",
             "Whitefish", "Protected Nongame Fish", "All Other Fish Species",
             "Catfish", "Crappie", "Perch", "Cutthroat", "Pike"]
    # A heading is a WHOLE line ("Bass", "Trout"), not the start of a sentence
    # like "Bass limit is 6".
    pat = r"(?m)^(%s)[ ]*$" % "|".join(re.escape(h) for h in heads)
    idx = [(m.start(), m.group(1)) for m in re.finditer(pat, limits)]
    out = {}
    for i, (s, name) in enumerate(idx):
        e = idx[i + 1][0] if i + 1 < len(idx) else len(limits)
        out.setdefault(name, limits[s:e].strip())
    return out


def show(w, species, show_all, on=None):
    print("=" * 72)
    print(f"{w['name']}  [{w['id']}]" + (f"  {w['miles']} mi" if w["miles"] else ""))
    print(w["url"])
    if on:
        print(f"Trip date: {on}  -> apply the date-based rules below by hand.")
    print("-" * 72)
    print("SPECIAL RULES (override the regional limits):")
    print(w["special"] or "  (none found; check the page)")
    print("-" * 72)
    print(f"{w['region_bag'].upper()} BAG LIMITS (apply unless a special rule above says otherwise):")
    if show_all:
        print(w["limits"])
    else:
        blocks = limit_blocks(w["limits"])
        shown = 0
        for name, body in blocks.items():
            if any(s in name.lower() for s in species):
                print(body + "\n")
                shown += 1
        if not shown:
            print(w["limits"])
    print()


def yaml_spots():
    """Tiny reader for the spots[] blocks in data/fishing.yaml (stdlib only,
    so no PyYAML dependency): id, name, and regs: {agency, waters:[...]}."""
    spots, cur = [], None
    for line in FISHING_YAML.read_text().splitlines():
        if line.startswith("seasons:"):
            break
        m = re.match(r"\s+- id:\s*(\S+)", line)
        if m:
            cur = {"id": m.group(1), "name": "", "agency": "idfg", "waters": [], "note": ""}
            spots.append(cur)
            continue
        if cur is None:
            continue
        m = re.match(r"\s+name:\s*(.+)", line)
        if m:
            cur["name"] = m.group(1).strip()
        m = re.match(r"\s+regs:\s*\{(.*)\}", line)
        if m:
            body = m.group(1)
            ag = re.search(r"agency:\s*(\w+)", body)
            ws = re.search(r"waters:\s*\[([^\]]*)\]", body)
            nt = re.search(r'note:\s*"([^"]*)"', body)
            if ag:
                cur["agency"] = ag.group(1).lower()
            if ws:
                cur["waters"] = [x.strip() for x in ws.group(1).split(",") if x.strip()]
            if nt:
                cur["note"] = nt.group(1)
    return spots


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("water", help="rules for one water (planner ID or URL)")
    w.add_argument("water")
    w.add_argument("--all", action="store_true", help="show every species' limits")
    w.add_argument("--species", default=",".join(DEFAULT_SPECIES))
    w.add_argument("--on", help="trip date YYYY-MM-DD (printed as a reminder)")
    p = sub.add_parser("spots", help="rules for every spot in data/fishing.yaml")
    p.add_argument("--all", action="store_true")
    p.add_argument("--species", default=",".join(DEFAULT_SPECIES))
    p.add_argument("--on")
    a = ap.parse_args()

    species = tuple(x.strip().lower() for x in getattr(a, "species", "").split(",") if x.strip())
    if a.cmd == "water":
        show(parse_water(water_id(a.water)), species, a.all, a.on)
    else:
        for sp in yaml_spots():
            print("#" * 72)
            print(f"# SPOT: {sp['name']}  ({sp['id']})")
            if sp["agency"].upper() in NOT_IDFG:
                print(NOT_IDFG[sp["agency"].upper()])
                continue
            if not sp["waters"]:
                print("  No `regs:` mapping in data/fishing.yaml. Find the planner ID in the IDFG planner URL and add one.")
                continue
            if sp["note"]:
                print(f"  NOTE: {sp['note']}")
            for wid in sp["waters"]:
                show(parse_water(wid), species, a.all, a.on)
    print(CHECK_ALSO)


if __name__ == "__main__":
    main()
