"""Shared pieces for the three Lab inference-engine proposals.

Every proposal reads repo files only (no network) and writes two things to
an output folder:

  candidates.yaml  findings in the Lab Insights shape (DASHBOARDS.md), with
                   status: proposed. Nothing is appended to
                   data/hub/insights.yaml. A person copies a candidate over
                   and sets status: open once they agree with it.
  report.md        what the run did and found, for a person to read.

Stdlib plus PyYAML, the same as the rest of scripts/.
"""

import datetime as dt
import glob
import json
import math
import os
import pathlib
import random
import statistics
import subprocess

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
PRICE_HISTORY = ROOT / "research" / "price_history"


# ---------------------------------------------------------------- loading

def parse_time(value):
    if not value:
        return None
    if isinstance(value, dt.datetime):
        return value if value.tzinfo else value.replace(tzinfo=dt.timezone.utc)
    return dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))


def load_price_history(folder=PRICE_HISTORY):
    """Every closed or vanished lot, keyed by (platform, lot_id). Later
    sightings of the same lot replace earlier ones."""
    rows = {}
    for path in sorted(glob.glob(os.path.join(folder, "20*.jsonl"))):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    r = json.loads(line)
                    rows[(r["platform"], r["lot_id"])] = r
    return rows


def load_live_seen(folder=PRICE_HISTORY):
    """Bid sightings of lots while they were open, grouped by lot."""
    seen = {}
    path = os.path.join(folder, "_live_seen.jsonl")
    if not os.path.exists(path):
        return seen
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                r = json.loads(line)
                seen.setdefault((r["platform"], r["lot_id"]), []).append(r)
    return seen


def git_versions(repo, path, limit=None):
    """(commit_time, parsed_yaml) for every committed version of a file,
    newest first. Says so if the clone is shallow, since old versions are
    then missing."""
    shallow = subprocess.run(["git", "-C", str(repo), "rev-parse", "--is-shallow-repository"],
                             capture_output=True, text=True).stdout.strip() == "true"
    out = subprocess.run(["git", "-C", str(repo), "log", "--format=%H %cI", "--", path],
                         capture_output=True, text=True, check=True).stdout.split()
    versions = []
    for sha, when in list(zip(out[::2], out[1::2]))[:limit]:
        blob = subprocess.run(["git", "-C", str(repo), "show", f"{sha}:{path}"],
                              capture_output=True, text=True)
        if blob.returncode != 0:
            continue
        try:
            versions.append((parse_time(when), yaml.safe_load(blob.stdout)))
        except yaml.YAMLError:
            continue
    return versions, shallow


# ---------------------------------------------------------------- statistics

def ranks(values):
    order = sorted(range(len(values)), key=lambda i: values[i])
    out = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return out


def pearson(x, y):
    n = len(x)
    if n < 3:
        return None
    mx, my = sum(x) / n, sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    if sxx == 0 or syy == 0:
        return None
    return sxy / math.sqrt(sxx * syy)


def spearman(x, y):
    return pearson(ranks(x), ranks(y))


def t_pvalue(r, n):
    """Two-sided p for a correlation via the t approximation (normal tail
    for the t statistic; fine as a screen, confirmed by permutation)."""
    if r is None or n < 4:
        return 1.0
    r = max(min(r, 0.999999), -0.999999)
    t = abs(r) * math.sqrt((n - 2) / (1 - r * r))
    return math.erfc(t / math.sqrt(2))


def permutation_pvalue(x, y, observed, rounds=2000, seed=7, stat=spearman):
    rng = random.Random(seed)
    y = list(y)
    hits = 0
    for _ in range(rounds):
        rng.shuffle(y)
        r = stat(x, y)
        if r is not None and abs(r) >= abs(observed):
            hits += 1
    return (hits + 1) / (rounds + 1)


def benjamini_hochberg(pvalues):
    """Adjusted p-values (q-values), same order as given."""
    m = len(pvalues)
    order = sorted(range(m), key=lambda i: pvalues[i])
    q = [1.0] * m
    running = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        running = min(running, pvalues[i] * m / rank)
        q[i] = running
    return q


def median(values):
    return statistics.median(values) if values else None


def money(v):
    return f"${v:,.0f}" if v is not None else "n/a"


def pct(v, digits=0):
    return f"{v * 100:.{digits}f}%" if v is not None else "n/a"


# ---------------------------------------------------------------- output

def candidate(*, id, title, finding, detail, confidence, evidence, sources,
              sections, dashboards, proposal, expires=None, today=None):
    today = today or dt.date.today()
    item = {
        "id": id,
        "date": today.isoformat(),
        "title": title,
        "finding": finding,
        "detail": detail,
        "confidence": confidence,
        "evidence": [{"label": k, "value": v} for k, v in evidence],
        "sources": sources,
        "sections": sections,
        "dashboards": dashboards,
        "status": "proposed",
        "by": f"inference engine (proposal {proposal})",
    }
    if expires:
        item["expires"] = expires.isoformat()
    return item


def write_outputs(out_dir, candidates, report_lines):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    header = ("# Candidate Lab insights. Not live: copy one into data/hub/insights.yaml\n"
              "# and set status: open once a person agrees with it.\n")
    with open(out / "candidates.yaml", "w", encoding="utf-8") as fh:
        fh.write(header)
        yaml.safe_dump({"candidates": candidates}, fh, sort_keys=False, allow_unicode=True, width=88)
    with open(out / "report.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(report_lines).rstrip() + "\n")
    return out
