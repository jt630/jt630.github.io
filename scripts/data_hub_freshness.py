#!/usr/bin/env python3
"""Date every Lab Data Hub dataset by its last commit.

Most files under data/ carry no "generated" timestamp of their own, so the
hub page (layouts/page/data-hub.html) can't say how old they are. This
script asks git when each exported dataset's file last changed and writes
the answers to data/hub_freshness.json, which the page reads at build time
as a fallback for datasets without a `stamp`.

    python scripts/data_hub_freshness.py            # writes data/hub_freshness.json

The deploy workflow runs it right before `hugo`, on a checkout with full
history. The output is a build artifact (gitignored), not committed data.

A shallow clone only knows its newest commit, so every file would look
changed today. In that case the script writes no dates (and says so)
unless --allow-shallow is given.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
from datetime import datetime, timezone

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA_EXTS = (".yaml", ".yml", ".json", ".toml")


def git(root: pathlib.Path, *args: str) -> str:
    out = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True)
    return out.stdout.strip()


def data_file(root: pathlib.Path, parts: list[str]) -> pathlib.Path | None:
    """The file under data/ a registry `data:` path points at."""
    base = root / "data" / pathlib.Path(*parts[:-1])
    for ext in DATA_EXTS:
        f = base / (parts[-1] + ext)
        if f.exists():
            return f
    return None


def last_commit(root: pathlib.Path, path: pathlib.Path) -> str:
    """ISO 8601 committer date of the last commit touching path, or ""."""
    rel = path.relative_to(root) if path.is_absolute() else path
    return git(root, "log", "-1", "--format=%cI", "--", str(rel))


def freshness(root: pathlib.Path, allow_shallow: bool = False) -> dict:
    registry = yaml.safe_load((root / "data" / "lab_hub.yaml").read_text(encoding="utf-8"))
    shallow = git(root, "rev-parse", "--is-shallow-repository") == "true"
    result = {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "git log",
        "shallow": shallow,
        "datasets": {},
    }
    if shallow and not allow_shallow:
        return result
    for ds in registry.get("datasets", []):
        if not ds.get("export"):
            continue
        target = root / ds["tracked"] if ds.get("tracked") else data_file(root, ds["data"])
        if target is None or not target.exists():
            continue
        when = last_commit(root, target)
        if when:
            result["datasets"][ds["id"]] = when
    return result


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=str(ROOT), help="repo root (default: this repo)")
    ap.add_argument("--out", default="", help="output file (default: <root>/data/hub_freshness.json)")
    ap.add_argument("--allow-shallow", action="store_true", help="write dates even from a shallow clone")
    args = ap.parse_args(argv)
    root = pathlib.Path(args.root).resolve()
    out = pathlib.Path(args.out) if args.out else root / "data" / "hub_freshness.json"
    result = freshness(root, args.allow_shallow)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if result["shallow"] and not args.allow_shallow:
        print("shallow clone: no commit dates written (fetch full history, or pass --allow-shallow)", file=sys.stderr)
    print(f"{len(result['datasets'])} datasets dated → {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
