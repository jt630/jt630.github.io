# Lab inference engine: three working proposals

DASHBOARDS.md leaves one thing open: "wire the Lab's inference engine to
append to insights.yaml". These are three runnable ways to do it, each
built on data the site already collects. All three read repo files only (no
network, no API keys), need only PyYAML, and write candidates in the Lab
Insights shape with `status: proposed`. None of them touches
`data/hub/insights.yaml`. A person copies a candidate over and sets
`status: open`.

Output from a run on 2026-12-14 is committed next to this file, so you can
read what each one says without running anything.

| | A. Report card | B. Discovery sweep | C. Forecaster |
|---|---|---|---|
| Question | How good are the site's own predictions? | What moves together that we didn't expect? | Where will an open lot close? |
| Data | Auction file's git history, price history, Dinger results | Weekly series from price history plus a calendar | Bids seen while lots were open, then their closes |
| Method | Join each estimate to what happened; typical miss, hit rate, bias | Rank correlation of weekly changes, permutation test, false-discovery cut | Bid times a lift learned by category, bid size and hours left; backtested |
| What it found | Comp estimates miss the close by 36% to 38% on a typical lot (392 lots); best on firearms (25%), worst on small engines (47%). Dinger draft order barely tracks weekly homers. | Nothing survives yet across 1,767 comparisons over 18 weeks. That's correct: the strongest pairs are at chance level. | Lands within 25% of the close 73% of the time against 67% for the bid alone (1,945 November lots); typical miss 13.6% vs 14.3%. |
| Confidence it can give | High to medium | Low only (leads) | Medium |
| Runs | Monthly, needs full git history | Weekly or monthly | Daily, beside the auction bot |
| Gets better with | More estimated lots | More weeks | More bid sightings days before a close |

They work together: C saves its forecasts, and A grades them once those
lots close, so the forecaster keeps an honest track record.

## Running them

```
python3 scripts/inference/forecaster.py   --out research/inference/forecaster
python3 scripts/inference/discovery.py    --out research/inference/discovery
python3 scripts/inference/report_card.py  --out research/inference/report_card
```

The report card reads old versions of `data/auction_lots.yaml` from git, so
run it in a clone with full history (`git clone --filter=blob:none` is
enough). A shallow clone only sees the last few versions, and the report
says so.

Tests: `python3 -m unittest discover scripts/tests -p "test_inference.py"`.

## About Huh-Really-

The discovery sweep borrows the Unlikely Correlations method (correlate
everything, then make chance pay with a permutation test and a
false-discovery cut). It doesn't call that project: Huh-Really- joins
tables by county FIPS code, and the site only has data for a handful of
Idaho counties, so a bridge would have almost nothing to work with. The
method travels; the county join doesn't, yet.

## Not built

- No workflow runs these yet. Pick one first, then it gets a schedule.
- Nothing writes to `insights.yaml` by itself. That stays a person's call.
