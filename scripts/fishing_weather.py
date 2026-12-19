"""Save a weather forecast for every /fishing/ spot to data/fishing_weather.json.

The fishing page used to get its weather only from the National Weather
Service, live in the visitor's browser. When NWS turns a browser away (it
blocks some networks, cloud servers included) the page shows no weather at
all and rates the spots on water alone. This script runs in GitHub Actions
(.github/workflows/fishing-weather.yml) on a schedule and saves a forecast
the page can read first; the live NWS call stays as the fallback.

Source: OpenWeatherMap's free 5-day / 3-hour forecast, the same service and
the same OWM_API_KEY secret the Dinger Palooza weather agent uses. Each spot
is looked up by its lat/lon from data/fishing.yaml.

Units written (what the page's scoring already expects):
  temp_f    air temperature, deg F
  wind_mph  sustained wind, mph
  gust_mph  gust, mph (null when OWM gives none)
  cloud     sky cover, percent
  pop       chance of precipitation, percent
  qpf_mm    rain + snow water over the block, mm (the page spreads it per hour)
Each block starts at `t` (Unix seconds, UTC) and lasts `hours` (3).

Run:  OWM_API_KEY=... python scripts/fishing_weather.py
      python scripts/fishing_weather.py --dry-run   # print, don't write
Stdlib + PyYAML only.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPOTS_FILE = ROOT / "data" / "fishing.yaml"
OUT_FILE = ROOT / "data" / "fishing_weather.json"
OWM_FORECAST = "https://api.openweathermap.org/data/2.5/forecast"
BLOCK_HOURS = 3


def owm_url(lat: float, lon: float, key: str) -> str:
    q = urllib.parse.urlencode({"lat": lat, "lon": lon, "appid": key, "units": "imperial", "cnt": 40})
    return f"{OWM_FORECAST}?{q}"


def fetch_json(url: str, timeout: float = 20.0) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "almondfarm.us fishing report (GitHub Actions)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def convert_block(b: dict) -> dict:
    """One OWM 3-hour block -> the page's units."""
    wind = b.get("wind") or {}
    gust = wind.get("gust")
    precip = 0.0
    for kind in ("rain", "snow"):
        precip += float((b.get(kind) or {}).get("3h", 0) or 0)
    return {
        "t": int(b["dt"]),
        "hours": BLOCK_HOURS,
        "temp_f": round(float(b["main"]["temp"]), 1),
        "wind_mph": round(float(wind.get("speed", 0) or 0), 1),
        "gust_mph": round(float(gust), 1) if gust is not None else None,
        "cloud": int((b.get("clouds") or {}).get("all", 0) or 0),
        "pop": round(float(b.get("pop", 0) or 0) * 100),
        "qpf_mm": round(precip, 2),
    }


def build(spots: list[dict], fetch, now: datetime | None = None) -> dict:
    """Fetch every spot with `fetch(lat, lon) -> OWM json` and build the file.

    A spot whose fetch fails is listed in `failed` and left out of `spots`,
    so the page falls back to the live NWS call for that spot only.
    """
    now = now or datetime.now(timezone.utc)
    out, failed = [], []
    for s in spots:
        try:
            j = fetch(s["lat"], s["lon"])
            blocks = [convert_block(b) for b in j.get("list", [])]
            if not blocks:
                raise ValueError("no forecast blocks")
            out.append({"id": s["id"], "blocks": blocks})
        except (urllib.error.URLError, ValueError, KeyError, TypeError, OSError) as e:
            print(f"fishing_weather: {s['id']}: {e}", file=sys.stderr)
            failed.append(s["id"])
    return {
        "generated": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "OpenWeatherMap 5-day / 3-hour forecast",
        "spots": out,
        "failed": failed,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dry-run", action="store_true", help="print the result instead of writing it")
    args = ap.parse_args(argv)

    key = os.environ.get("OWM_API_KEY", "")
    if not key:
        print("fishing_weather: OWM_API_KEY is not set", file=sys.stderr)
        return 2
    spots = yaml.safe_load(SPOTS_FILE.read_text())["spots"]
    data = build(spots, lambda lat, lon: fetch_json(owm_url(lat, lon, key)))
    if not data["spots"]:
        # Keep the last good file rather than overwrite it with nothing.
        print("fishing_weather: every spot failed, leaving the saved file as it was", file=sys.stderr)
        return 1
    text = json.dumps(data, indent=1) + "\n"
    if args.dry_run:
        print(text)
    else:
        OUT_FILE.write_text(text)
        print(f"fishing_weather: saved {len(data['spots'])} spots, {len(data['failed'])} failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
