# Work cycle log

Every work cycle (see `work-cycle.md`) reads this file first and appends
one entry at the bottom. It is how each cycle builds on the last: what was
tried, what J kept, what J turned down, and what to try next.

Public repo: no private details here. Name PRs by number and title only.

Entry template:

```
## YYYY-MM-DD: cycle N
- Usage at start:
- Lean: breadth | depth, because …
- PRs opened: #N growth: …, #N trim: …
- What J did with the last cycle's PRs: merged …, closed …, comments …
- What that suggests:
- Changed this cycle because of it:
- Try next cycle:
```

---

## Baseline before the cycles (read 2026-12-26)

- J has merged all of the last 60 closed PRs (#124 to #185, Sep 21 to Dec
  19, 2026); none was closed unmerged. So "closed" isn't a signal yet.
  Watch instead for PRs left open across cycles and for J's comments.
- J merges fast when a PR ships something usable on the site: a working
  page or dashboard (Sewing #184 merged within the hour; fishing forecast
  #185 within a day; Outback #182 and #183 same day).
- Long-running subsystems with their own handoff docs: Auction Watch
  (`PRICE-DISCOVERY.md`), Monkeys (`MONKEYS.md`), Skewer pop-up
  (`SKEWER-POPUP.md`), Data Hub and Lab inference (in `CLAUDE.md`).

## 2026-12-26: cycle 0 (set-up night, run by hand from Claude Duet)

- Usage at start: weekly plan usage 0%, free Claude Duet credit paying.
- Lean: breadth. First night, so the aim was to stand up every circuit
  once: features, content, projects, research, consulting and this
  handoff.
- Work started (separate parallel sessions; PRs open as of about 10 AM
  UTC, more may have followed):
  - Second brain features, a stacked series: #186 [[wikilinks]] and a
    "Linked from" panel; #188 graph explorer; #189 math rendering and a
    live oscillator demo; #190 Notes section with the Taylor × Shannon
    notes (MOC, translation table, six concept notes, plus the
    damping-ratio note); #197 delayed-correction demo on the feedback
    delay note; #202 wikilink hover previews. Merge in order, 186 first.
  - Consulting: #187 Bottleneck Audit page and service lineup (owned by
    the work channel).
  - Site content: #192 link related pages across sections; #195 hubs
    (Trail & River, Inventions, Farm to Table refresh); #198 tags and
    summaries for untagged pages; #201 trim: stale registry list, repeated text and typos.
  - Project pages: #191 quilts; #193 Pfaff status and quilting
    checklist; #194 Forester next steps and log; #196 take the Forester
    VIN off the public site; #199 Outback next steps; #200 Project Truck listings age and status.
  - Research: new notes extending the knowledge base: still running.
  - Handoff: #203 this file, `work-cycle.md`, the three reusable prompts,
    Claude Code slash commands, and a start-here section in `CLAUDE.md`.
- What J did with the last cycle's PRs: no earlier cycle.
- Try next cycle:
  - Read what J did with #186 to #203 and any research PRs from tonight;
    that is the first real signal. Eighteen PRs in one night is a lot to
    review: if most are still open, open fewer and smaller next time.
  - If the stack #186 to #190 is still open, don't build on top of it:
    refine it, or ask whether to split it smaller.
  - Lean depth: test and cross-link the Taylor × Shannon notes, turn the
    "nodes to build next" ghost links into notes, and check every
    equation numerically.
  - Trim: look for the site's many root-level planning docs and empty
    stub sections (`docs/prompts/site-wave-1-structure.yaml` already
    describes that clean-up).
