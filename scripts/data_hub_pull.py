#!/usr/bin/env python3
"""Pull the Lab Data Hub feed down to a local folder.

The site publishes every exported dataset in data/lab_hub.yaml as JSON at
/data-hub/<id>.json, with a manifest at /data-hub/index.json (built by
layouts/page/data-hub.html on every deploy). This script downloads that
feed so a notebook, a model or any other downstream tool can work from one
folder instead of reaching into each section separately.

    python scripts/data_hub_pull.py --out hub/
    python scripts/data_hub_pull.py --out hub/ --only auction-lots,seasons
    python scripts/data_hub_pull.py --out hub/ --csv      # also flat CSVs
    python scripts/data_hub_pull.py --index http://localhost:1313/data-hub/index.json --out hub/

Output:
    hub/index.json        the manifest, as published
    hub/<id>.json         each dataset, unchanged
    hub/<id>.csv          with --csv: one row per record, for datasets whose
                          records are a list of objects (or a map of such
                          lists, joined with a column for each list's key).
                          Nested values are written as JSON text in their cell.

Standard library only, so it runs anywhere Python 3.9+ does.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import urllib.request
from urllib.parse import urljoin

DEFAULT_INDEX = "https://almondfarm.us/data-hub/index.json"
USER_AGENT = "almondfarm-data-hub-pull/1.0"


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def records_of(data, records_key: str, group_field: str = ""):
    """The list of records inside a dataset, or None if it has none.

    records_key "*" means the dataset is a map of lists (one per model, say):
    the lists are joined into one, each record gaining a group_field column
    that holds the key it sat under. A map with no lists at all (one map per
    week, say) uses each map value as one record instead. Same rule as the
    hub page.
    """
    if records_key == "*":
        if not isinstance(data, dict):
            return None
        col = group_field or "group"
        has_lists = any(isinstance(v, list) for v in data.values())
        flat = []
        for key, value in data.items():
            if has_lists and isinstance(value, list):
                flat.extend({col: key, **rec} for rec in value if isinstance(rec, dict))
            elif not has_lists and isinstance(value, dict):
                flat.append({col: key, **value})
        return flat or None
    if records_key:
        data = data.get(records_key) if isinstance(data, dict) else None
    if isinstance(data, list) and data and all(isinstance(r, dict) for r in data):
        return data
    return None


def write_csv(path: str, records: list[dict]) -> int:
    columns: list[str] = []
    for rec in records:
        for key in rec:
            if key not in columns:
                columns.append(key)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns)
        writer.writeheader()
        for rec in records:
            writer.writerow({
                k: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v
                for k, v in rec.items()
            })
    return len(records)


def pull(index_url: str, out_dir: str, only: set[str] | None = None, want_csv: bool = False) -> list[str]:
    index = fetch_json(index_url)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.json"), "w", encoding="utf-8") as fh:
        json.dump(index, fh, indent=2, ensure_ascii=False)

    known = {d["id"] for d in index.get("datasets", [])}
    if only:
        missing = only - known
        if missing:
            raise SystemExit(f"not in the hub: {', '.join(sorted(missing))} (have: {', '.join(sorted(known))})")

    pulled = []
    for ds in index.get("datasets", []):
        if only and ds["id"] not in only:
            continue
        # The manifest carries absolute URLs; resolve relative ones against
        # the index so a local `hugo server` feed works too.
        url = urljoin(index_url, ds["url"])
        data = fetch_json(url)
        with open(os.path.join(out_dir, f"{ds['id']}.json"), "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
        line = f"{ds['id']:<26} {ds.get('records', '?'):>5} {ds.get('unit', '')}"
        if want_csv:
            recs = records_of(data, ds.get("records_key", ""), ds.get("group_field", ""))
            if recs is not None:
                write_csv(os.path.join(out_dir, f"{ds['id']}.csv"), recs)
                line += "  +csv"
        print(line)
        pulled.append(ds["id"])
    return pulled


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--index", default=DEFAULT_INDEX, help=f"manifest URL (default {DEFAULT_INDEX})")
    ap.add_argument("--out", required=True, help="folder to write into")
    ap.add_argument("--only", default="", help="comma-separated dataset ids")
    ap.add_argument("--csv", action="store_true", help="also write a flat CSV per record-list dataset")
    args = ap.parse_args(argv)
    only = {s.strip() for s in args.only.split(",") if s.strip()} or None
    pulled = pull(args.index, args.out, only, args.csv)
    print(f"{len(pulled)} datasets → {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
