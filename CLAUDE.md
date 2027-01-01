# Almond Farm — Claude Code Guide

A Hugo static site deployed to GitHub Pages at [almondfarm.us](https://almondfarm.us).
J (the owner) uses it as a second brain: five collections (Work, Make,
Play, Operations, Lab) in the `hugo.toml` menu, hubs that tie stories
across sections, live dashboards fed by `data/` and scheduled workflows,
and research notes.

## Start here

- **Merging publishes.** A push to `main` deploys the live site, so every
  change goes through a pull request and **J merges; Claude never does.**
  `main` is protected anyway.
- **The repo is public.** Nothing private goes in it: no email addresses,
  account or card numbers, VINs, home addresses, health or money details,
  other people's information, or unreleased work for J's employer or
  clients.
- **Ongoing second brain work** (research notes, growth and trim PRs) runs
  as a twice-weekly work cycle. Its prompt, its log and J's reusable
  prompts live in **`docs/second-brain/`**: read its `README.md`, then the
  last entry of `cycle-log.md`, before any second brain session. Slash
  commands: `/work-cycle`, `/kb-build`, `/diagnose`, `/isomorphism`.
- This file and `docs/second-brain/` are how a session in Claude Code picks
  up where a session in Claude Duet left off. Keep them current: a PR that
  changes a convention updates them too.

## Stack

- **Hugo 0.139.0 extended** — static site generator (same version in
  `deploy.yml`, `hub-checks.yml` and the session-start hook)
- **Single CSS file** — `assets/css/main.css` (no framework)
- **Vanilla JS** — per-feature scripts in `assets/js/` and inline in
  layouts (menu, search, dashboards, graphs); no framework or bundler
- **GitHub Actions** — auto-deploys on push to `main` (`.github/workflows/deploy.yml`);
  `hub-checks.yml` runs the Python tests and a full Hugo build on every PR;
  other workflows refresh dashboard data on schedules (auctions, fishing
  weather, Dinger Palooza, snapshots)
- **Not built:** `docs/`, `research/`, `scripts/` and the root `*.md`
  planning docs. Hugo reads only `content/`, `layouts/`, `assets/`,
  `static/`, `data/` and `archetypes/`.

## Key commands

```bash
hugo server          # local dev server at localhost:1313
hugo --minify        # production build → ./public/
hugo new content/blog/my-post.md   # scaffold a post (or use /new-post)
```

## Content structure

Every section is either a `content/<section>/` directory of markdown posts, or
a single `content/<section>.md` page. Some pages are hand-written; others
(`music.md`, `books.md`, `about.md`, `gallery.md`) render from a `data/*.yaml`
file or a `static/` scan instead of prose. Which is which, whether a section
has a menu entry and homepage card, and whether it has a `layouts/` override
is **not tracked here** — it drifts. Run `python scripts/site_audit.py` (or
read the current **`SITE-MAP.md`**) for the live picture instead of trusting a
hand-written list.

### Front matter

Every page has `title` and `description` (cards, previews and search use
it). Posts add `date`. Optional: `tags: ["a", "b"]` (lowercase, few pages
are tagged yet), `draft: true` to hold a page back (its menu entries vanish
with it), `type`/`layout` to pick a custom layout, `tabTitle`. A collection
item's menu entry carries `params.shelf` (`gadgets` or `journal`), see the
comments in `hugo.toml`. Hubs list pages under `members:` (`path`, `note`).
Never put a `.csv` or `.jsonl` in `data/`: Hugo fails the whole build.

### Monkeys subsystem

The Infinite Monkey Theorem project lives under `content/monkeys/`. Full design
spec, architecture, and build plan are in **`MONKEYS.md`** — read it before any
monkeys session.

Key files:
- `MONKEYS.md` — project spec, design decisions, and session build plans
- `data/monkey_registry.yaml` — one entry per language (name, coins, progress)
- `data/dictionaries/{lang}.txt` — word lists per language *(to be built)*
- `data/hamlet/{lang}.txt` — Hamlet plaintext per language *(to be built)*
- `scripts/generate_monkey_post.py` — mint script *(to be built)*
- `scripts/hamlet_scan.py` — Hamlet n-gram scanner *(to be built)*
- `content/monkeys/{lang}_{YYYYMMDD}.md` — individual coin posts
- `layouts/monkeys/` — coin display templates

### Auction Watch subsystem

Boise-metro auction monitoring (`/auctions/`, `/grandpas-shop/`), and the
broader AI-price-discovery direction it's growing into. **`PRICE-DISCOVERY.md`**
is the cornerstone doc — the vision, the roadmap, the non-negotiables — read
it before any session that scales this to new sources or touches pricing.
`docs/AUCTION-MONITORING.md` is the running engineering log: real findings
from live debug runs, markup notes, what's actually verified vs. guessed.

**Start every auction session with PRICE-DISCOVERY.md's "▶ Where we are /
next session" block**: current state, what's blocked, the next tasks in
order. Update it before ending the session. **Collection etiquette is a
hard rule:** Musick is behind AWS WAF and has already blocked us once.
Probe a handful of pages per session from the owner's PC
(`scripts/probe.py`), never in loops, and stop for the day at the first
sign of a block. Never work around one.

Key files:
- `PRICE-DISCOVERY.md` — vision, roadmap, open questions
- `THESIS.md` — the research framing: pre-registered hypotheses and a lab
  notebook. Predictions there are **never edited after data arrives**, only
  amended in the notebook with a date and a reason.
- `docs/AUCTION-MONITORING.md` — engineering log, verified findings
- `scripts/auction_finder.py` — fetch/parse/keep-bar pipeline
- `scripts/auction_value.py` — eBay-comp + AI valuation, deal flagging
- `scripts/business_agent.py` — stub, not wired in (see PRICE-DISCOVERY.md Phase 4)
- `data/auction_watchlist.yaml` — the personal search/keep-bar, edit freely
- `data/search_profiles/` — the reasoning behind watchlist groups (use `/refine-search`)
- `scripts/watchlist_test.py` — test keywords against real titles before shipping them
- `data/auction_lots.yaml` — live snapshot, overwritten every run

### Skewer Pop-up subsystem

A late-night Basque-Japanese skewer pop-up in downtown Boise, run as a cheap
experiment before a truck/storefront. **`SKEWER-POPUP.md`** is the spec,
README, and success-criteria doc — read it first; its "Where we are / next"
block is the handoff. Plain CLI + CSV, no database or web page.

**Gotcha:** the CSVs live in `research/skewer_popup/`, *not* `data/` — Hugo
fails the whole site build on a `.csv` in `data/` (verified on 0.139).

Key files:
- `research/skewer_popup/menu.yaml` — items, size/price variants, costs (placeholders flagged `confirm:`)
- `research/skewer_popup/nights.csv`, `night_items.csv` — the log (one row per night / per night×item×size×price)
- `scripts/skewer_log.py` (`open`/`close`), `skewer_prep.py`, `skewer_report.py`, shared `skewer_common.py`
- `scripts/tests/test_skewer_*.py` — run with `python -m unittest discover scripts/tests`

### Lab Data Hub

`/data-hub/` (Operations menu, Gadgets shelf) is the site's data layer in one place. It reads every
section's `data/` file through one registry and republishes it as a JSON feed
that downstream tools pull from.

- `data/lab_hub.yaml` — the registry: one entry per dataset (data path,
  section, records key, how it's refreshed, `export`), plus hand-picked
  `connections` between datasets. **Add a dataset here when a section gets a
  new data file.** Only data some public page already renders gets
  `export: true`; personal files (contacts, pantry, receipts, valuations,
  search profiles) stay `false`.
- `layouts/page/data-hub.html` — counts records at build time, lists them by
  menu group with each dataset's date and freshness, matches datasets on
  declared `join_keys` only (never on field names that merely coincide), and
  publishes `/data-hub/<id>.json` plus the manifest `/data-hub/index.json`.
  A bad data path, section URL, connection id or join key fails the build
  (`errorf`). A file that's a map of lists (listings per model) uses
  `records: "*"` + `group_field`, so its listings are counted, not its keys.
  A map of maps (one per week) uses the same setting, one record per map.
- The page also shows each dataset's fields with their type and how often
  they're filled (scanned over the first 500 records), a 3-record preview,
  an "empty" badge, and a search box. The manifest carries `schema` and a
  content `hash` per dataset, so a downstream tool can skip unchanged ones.
- `.github/workflows/hub-checks.yml` runs the Python tests and a Hugo build
  on every pull request, so a bad registry entry fails before it merges.
- Freshness: a dataset's own `stamp`, else its file's last commit from
  `data/hub_freshness.json`, which `scripts/data_hub_freshness.py` writes in
  the deploy (gitignored; needs full history, so a local shallow clone shows
  unstamped datasets as "not dated"). Set `cadence` (hours) only for files a
  workflow refreshes on a schedule; fresh/late/stale uses the same 1.5x / 3x
  rule as Lab Insights monitoring.
- `scripts/data_hub_pull.py` — downloads the feed to a folder (`--csv` for
  flat tables). Stdlib only.
- `scripts/tests/test_data_hub.py` — checks the registry without Hugo.

### Lab inference engine (proposals)

`scripts/inference/` holds three runnable proposals for the inference engine
DASHBOARDS.md asks for: `report_card.py` (grades the site's own predictions),
`discovery.py` (weekly correlation sweep with permutation test and
false-discovery cut) and `forecaster.py` (forecasts open auction lots from
late bids). They share `common.py`, read repo files only, and write
`candidates.yaml` (Lab Insights shape, `status: proposed`) plus `report.md`
under `research/inference/<name>/`. Nothing appends to
`data/hub/insights.yaml` automatically. Comparison and run commands:
`research/inference/README.md`. Tests: `scripts/tests/test_inference.py`.

### Second brain: notes, [[wikilinks]], backlinks, graph

`/notes/` (Lab menu) holds atomic notes; `/graph/` maps every page.

- **Notes** live in `content/notes/` (`hugo new content/notes/x.md` uses
  `archetypes/notes.md`). Front matter: `title` is the claim,
  `description` the one-line thesis, `note: moc | concept | reference |
  seed`, `wikinames` other names links can use, `up` the map it belongs
  to. Never `type:` (that picks a Hugo layout). Layouts: `layouts/notes/`.
- **Wikilinks** work on any page rendered through
  `partial "wiki/content.html"` (default single/list, hubs, notes):
  `[[Title]]`, `[[Title|label]]`, `[[Title#Heading]]`, `[[section/slug]]`,
  `[[slug]]`. Names resolve through `partials/wiki/index.html` (title,
  `wikinames` front matter, path, slug; case and smart quotes ignored).
  Unknown targets render dashed ("not written yet"). Text in code is left
  alone. In a Markdown table write `[[Title\|label]]`.
- **Backlinks**: `partials/wiki/backlinks.html` runs on every page from
  `baseof.html` and lists pages that link here by wikilink, plain site link
  (`](/path/)` or `href="/path/"`), hub membership or a note's `up:`.
  `nobacklinks: true` hides it. Edges come from `partials/wiki/graph.html`,
  cached once per build.
- **Graph**: `/graph/` (Lab menu). `partials/wiki/graph-json.html`
  publishes `/graph/data.json`; `assets/js/brain-graph.js` draws it (full
  on `/graph/`, scoped with `data-mode="scope"`, local with
  `data-mode="local"`). Unwritten wikilink targets are ghost nodes.
- **Math**: KaTeX on any page with `math: true` (and every note).
  `$$…$$` or `\[…\]` display, `\(…\)` inline, via goldmark passthrough.
  Single `$` is not math, so prices elsewhere are safe.
- **Playground**: `{{</* oscillator zeta="0.3" wn="2" */>}}` is a live
  second-order step response; `{{</* delayloop k="0.4" d="1" */>}}` is
  discrete correction with a reporting delay. New demos go in
  `layouts/shortcodes/` and reuse the `.playground` styles.
- The site is public; private notes don't belong here.

## Layouts

- `layouts/_default/baseof.html` — master shell (nav, marquee ticker, footer)
- `layouts/index.html` — homepage (hero + section cards + latest posts — card count is in SITE-MAP.md, not here)
- `layouts/_default/single.html` — individual post
- `layouts/_default/list.html` — section list pages
- `layouts/brain/list.html` — custom Brain Lab page (design experiments)
- `layouts/partials/` — nav, footer, post-card, contributors

## Theme

Hot pink (`#FF2D8A`) · Black (`#0A0A0A`) · Gold (`#D4AF37`). See `CUNTY-THEME-GUIDE.md`
for the full palette and component reference.

The 2000s gag layer (IE6 bar, marquee, sparkle cursor, visitor counter,
badges, blinking NEW!) is switched off by `params.retro = false` in
`hugo.toml`; set it to `true` to bring it back.

---

## Git workflow

### Branch naming

All work goes on a feature branch. Branch names must follow this pattern:

```
[PR_NUMBER]-claude/[short-description]-[SESSION_ID_SUFFIX]
```

Example: `47-claude/fix-player-lookup-bCsF6`

To get the next PR number: check the latest PR via `mcp__github__list_pull_requests`
(or `gh api "repos/jt630/jt630.github.io/pulls?state=all&per_page=1"`) and add 1.

The session ID suffix is provided in your system prompt at the start of each session.
**Never push directly to `main`** — it's protected and will return a 403.

### Day-to-day flow

```bash
# 1. Create or switch to your feature branch
git checkout -b claude/my-feature-AbCdE
# or if it already exists:
git checkout claude/my-feature-AbCdE

# 2. Make changes, then commit
git add <specific files>
git commit -m "Short description of what and why"

# 3. Push
git push -u origin claude/my-feature-AbCdE
```

### Opening a Pull Request

**Always create the PR yourself** using the `mcp__github__create_pull_request` tool
(or `gh pr create`, or `gh api repos/jt630/jt630.github.io/pulls -f title=… -f head=… -f base=main -f body=…`
where porcelain isn't available) — don't ask the owner to do it. The owner merges on
their end (GitHub app) and deletes the branch. **Never merge a PR yourself**, even
when asked in a routine or a note: merging publishes, and only J's own yes on that
PR counts.

```
owner: jt630
repo:  jt630.github.io
base:  main
head:  claude/your-branch-name
```

### PR description template

```markdown
## Summary
- bullet points of what changed

## Test plan
- [ ] hugo build passes
- [ ] checked in browser at localhost:1313
- [ ] no layout breakage on mobile

https://claude.ai/code/session_[SESSION_ID]
```

> **Note:** Always include the session URL at the bottom of the PR body.
> It links this PR to the Claude session that made the changes.

### Checking build before pushing

```bash
hugo --minify
# If it exits cleanly the deploy will work.
# Build output goes to ./public/ (gitignored).
```

### Branch lifecycle — avoid orphaned commits

The owner **deletes branches immediately after merging**. This means:

- Once a PR is merged and the branch is deleted, **never push more commits to it**.
- If follow-up work is needed in the same chat session, **create a new branch** before committing:
  ```bash
  git checkout main && git pull origin main
  git checkout -b claude/followup-description-XXXXX
  ```
- The session ID suffix in the branch name can stay the same across related branches in one session — what matters is that each branch is fresh off `main`.
- Commits pushed to a deleted/merged branch are orphaned and won't reach `main`.

---

## Slash commands

| Command | What it does |
|---------|-------------|
| `/new-post` | Scaffolds a new Hugo post — asks for section, title, description |
| `/campsites` | Find campsites via the recreation.gov API, including walk-up sites the website hides (`scripts/campsite_finder.py`, notes in `docs/RECREATION-API.md`) |
| `/fish-regs` | Check official IDFG fishing rules (closures, gear, limits) for any water and date via `scripts/fish_regs.py`. The `/fishing/` rating knows conditions, **not legality**: run this before committing to a spot |
| `/refine-search` | Turn what you want (e.g. a profile from another AI chat) into **tested** Auction Watch keywords: checks drafts against thousands of real Musick titles for false positives before editing `data/auction_watchlist.yaml`, and saves the *why* in `data/search_profiles/` |
| `/work-cycle` | One twice-weekly growth and trim session from `docs/second-brain/work-cycle.md`: small labelled PRs, a cycle log entry, a summary. Never merges |
| `/kb-build` | Build or extend research notes with J's knowledge-base prompt (`docs/second-brain/prompts/`) |
| `/diagnose` | J's organizational systems diagnostic for a workplace scenario; answers in chat, commits nothing from the scenario |
| `/isomorphism` | J's cross-medium physics and bond-graph prompt for a device, phenomenon or ODE |
| `/mint` | Mint a monkey coin — picks language, runs generation, commits *(planned)* |
| `/plan` | **TODO (general Claude files)** — Pre-flight parallelization planner. Reads a task spec, maps file dependencies, estimates output size per subtask, and produces a chunked execution graph with parallel lanes before any code is written. Prevents oversized single-agent tasks that timeout. |

## Claude Code best practices for this project

These patterns apply across sessions. Follow them.

### Parallel agents for research
When a task requires looking up multiple independent things (baby names for 10
countries, dictionaries for 10 languages, checking 10 files), use **parallel
Agent calls** — launch them all in one message. Don't research sequentially.

### Worktree isolation for risky experiments
When trying something that might break the site (new layout, big CSS refactor,
theme experiment), use `isolation: "worktree"` on the Agent tool. This gives
you a throwaway copy of the repo. If it works, merge it. If not, it disappears.

### Build verification
Always run `hugo --minify` after making changes and before committing. The
session-start hook checks this automatically, but you should verify after
each significant change too.

### Read MONKEYS.md first
Before any monkeys session, read `MONKEYS.md`. It contains design decisions,
front matter schema, naming conventions, and the session build plan. Without
it you'll make decisions that conflict with prior work.

---

## Learning philosophy

**The owner is learning to use AI tools through building this project.** The site
is real, but the deeper goal is developing fluency with AI-assisted development
workflows. This changes how you should work:

### Explain what's happening
Don't just execute — narrate. When you use a Claude Code feature (parallel agents,
worktrees, background tasks, hooks, slash commands), explain **what it is, why you
chose it, and when the user would reach for it again** in future projects. Treat
every session as a chance to transfer a portable skill.

### Suggest the tool, not just the fix
When you see a chance to use a Claude Code capability the user hasn't tried yet,
call it out even if it's not strictly necessary. "This would be a good place to
use X because..." is more valuable than silently doing it the simple way.

### Portable skills to build through this project

These are the AI workflow skills this project is designed to teach, roughly in
the order they'll come up:

1. **Spec-driven development** — writing a design doc (MONKEYS.md) before code,
   so AI sessions have context and constraints instead of blank-slate guessing.
   *Transferable to: any multi-session AI project.*

2. **Session handoff via documentation** — using CLAUDE.md and MONKEYS.md as
   persistent memory across sessions. The AI has no memory between sessions;
   your docs ARE the memory. The better the docs, the smarter every future session.
   *Transferable to: all AI-assisted work. This is the single highest-leverage skill.*

3. **Slash commands as workflow shortcuts** — building `/mint`, `/new-post` etc.
   Custom commands encode your workflows so you don't re-explain them each time.
   *Transferable to: any repetitive AI task.*

4. **Parallel agent orchestration** — launching multiple research tasks at once
   instead of waiting for each to finish. Understanding when tasks are independent
   vs. dependent.
   *Transferable to: research, bulk operations, any fan-out work.*

5. **Worktree isolation** — experimenting safely by running agents in throwaway
   copies of your repo. Understanding when to prototype vs. commit directly.
   *Transferable to: any project where you want to try something risky.*

6. **Hooks and automation** — session-start hooks, pre-commit checks, CI/CD.
   Making the environment enforce quality so you don't have to remember to.
   *Transferable to: all software projects.*

7. **Data-driven content** — YAML registries rendered by templates. Understanding
   the separation between data and presentation. Hugo's data templates are one
   instance of a universal pattern (config vs. code, data vs. view).
   *Transferable to: any project with structured content.*

8. **Prompt engineering through docs** — CLAUDE.md IS a prompt. The "Context for
   Sonnet" blocks in session todos ARE prompts. Learning to write instructions
   that constrain AI behavior effectively is the meta-skill underneath everything.
   *Transferable to: literally every AI interaction you'll ever have.*

### When to surface learning moments
- When introducing a new tool or technique for the first time
- When a task could be done two ways and the choice teaches something
- When a mistake reveals a workflow gap (missing docs, no pre-commit hook, etc.)
- When the user asks "how am I underutilizing this?" — answer honestly
