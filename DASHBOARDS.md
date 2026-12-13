# Dashboards — Lab Insights spec

The dashboards (Markets, News, Calendar and Lab Insights, all on the
Operations menu's Gadgets shelf since the December 2026 collections layout)
are where the site shows **what the Lab works out**. The Lab is the data hub:
every section's data routes into it, it draws inferences, and the dashboards
are the downstream display. This doc is the contract between the two, so
either side can change without breaking the other.

**Status:** built (Dec 2026). Lab Insights page at `/insights/`, a "From the
Lab" strip on Markets, News and Calendar, a daily snapshot workflow, and seed
content computed from data already in the repo.

---

## The four views

| View | URL | What it means here | Reads |
|---|---|---|---|
| **Insights** | `/insights/` | Findings the Lab draws across sections, each with a confidence level and the numbers behind it | `data/hub/insights.yaml` |
| **Monitoring** | `/insights/monitoring/` | Live status of every data feed (fresh / late / stale / by hand / live in browser / static) plus yes/no health checks | `data/hub/feeds.yaml` + each feed's own timestamp + newest snapshot's `checks` |
| **Snapshots** | `/insights/snapshots/` | Dated captures of tracked numbers, compared day to day, and longer series rebuilt from archives | `data/hub/snapshots/*.yaml`, `data/beer_sheet/snapshots/` |
| **Narratives** | `/insights/narratives/` | Findings written out at length: what the data says, how sure we are, what would change it | `content/insights/narratives/*.md` |

Markets, News and Calendar each include `layouts/partials/lab/dashboard-strip.html`,
which shows up to three open, unexpired insights tagged for that page.

## How the Lab plugs in

Everything the Lab produces lands in `data/hub/` or `content/insights/narratives/`.
Nothing under `layouts/` needs to change when the Lab adds findings, feeds or
narratives.

### 1. Insights — `data/hub/insights.yaml`

Append to the `insights:` list. Retire (`status: retired`) rather than delete,
so links to `/insights/#<id>` keep a home.

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | unique slug, never reused; also the page anchor |
| `date` | yes | `YYYY-MM-DD` the finding was drawn |
| `title` | yes | the finding in a few words |
| `finding` | yes | one plain sentence a visitor can act on or remember |
| `detail` | no | how it was worked out, caveats, what would change it |
| `confidence` | yes | `high`, `medium` or `low` (low = a lead, not a conclusion) |
| `evidence` | no | list of `{label, value}` — the numbers behind it |
| `sources` | yes | repo paths it was computed from |
| `sections` | yes | URLs of the pages the data came from |
| `dashboards` | no | any of `markets`, `news`, `calendar` — where the strip shows it |
| `expires` | no | `YYYY-MM-DD`; strips stop showing it after this day |
| `status` | no | `open` (default) or `retired` |
| `by` | yes | who or what drew it (a person, a script, the inference engine) |
| `narrative` | no | URL of a narrative that explains it |

Rules of thumb: a finding must be checkable against `sources`; say "lead" and
use `low` when a confound is known (see `auction-watchlist-share-falling`);
never edit a past finding's numbers after new data arrives — add a new one, as
THESIS.md does for predictions.

### 2. Monitoring — `data/hub/feeds.yaml`

One entry per feed. Point it at the file and its timestamp field and the page
works out freshness itself:

- `data: [dir, file]` + `stamp: field` — Hugo reads the file directly
- `snapshot: key` — for feeds outside `data/` (e.g. `research/`), read from the
  newest snapshot's `stamps:`; `_latest` means the snapshot itself
- `cadence: hours` — expected gap; fresh ≤ 1.5×, late ≤ 3×, stale beyond. Leave
  it out for hand-run feeds
- `mode: browser | static` and `needs_key` for feeds fetched in the visitor's browser

Ages are computed at build time and recomputed in the browser on page load.

### 3. Snapshots — `scripts/hub_snapshot.py`

Writes `data/hub/snapshots/YYYY-MM-DD.yaml` with `metrics` (key, label, value,
section), `checks` (name, ok, detail, page), `stamps` and `series`. The
`Lab snapshot` workflow runs it daily at 14:00 UTC, after Auction Watch.
To track a new number, add a `_metric(...)` call; to add a health check, append
to `checks`. Keep metric keys stable — the Snapshots table lines days up by key.
Only reads repo files; no network.

### 4. Narratives — `content/insights/narratives/`

Ordinary Markdown posts (`title`, `date`, `description`, `author`). An insight
whose `narrative:` points at a post is listed at the bottom of that post.

## Where things live

- `layouts/insights/` — hub, monitoring, snapshots, narratives, single
- `layouts/partials/lab/` — latest-snapshot, feed-status, insight-card, dashboard-strip, tabs, age
- `assets/css/main.css` — the `LAB INSIGHTS` block (`.lab-*` classes)
- `.github/workflows/hub-snapshot.yml` — daily snapshot
- `scripts/tests/test_hub_snapshot.py` — snapshot shape test

## Next

- When the Lab's Data Hub (`data/lab_hub.yaml`, `/data-hub/`, PR #173) lands,
  fold `data/hub/feeds.yaml` into its registry so there is one list of feeds,
  and have `hub_snapshot.py` count records from it. The Insights page already
  links `/data-hub/` once that page exists.
- Wire the Lab's inference engine (the Lab channel's "connect site data" work)
  to append to `insights.yaml` instead of the hand-seeded entries.
- Category-level auction price series, so the November dip can be split into
  price change vs. mix change.
- Markets: once FRED is live, add a snapshot metric per headline series so
  Markets gets a history.
