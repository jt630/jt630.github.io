# Second brain handoff

Everything a fresh session needs to keep working on J's second brain,
whether it runs in Claude Duet or in Claude Code. Nothing here is built
into the site: Hugo only reads `content/`, `layouts/`, `assets/`,
`static/`, `data/`, `archetypes/` and `i18n/`, so `docs/` never ships to
almondfarm.us. It is still visible to anyone who opens the public repo.

## Picking up in Claude Code

1. Open the repo in Claude Code (`claude` in a local clone, or Claude Code
   on the web with `jt630/jt630.github.io` attached). `CLAUDE.md` loads
   automatically, and on the web the session-start hook installs Hugo
   0.139.0 and builds the site.
2. Read `cycle-log.md`. The last entry says where things stand and what
   to try next.
3. Use the slash commands:

| Command | What it runs |
|---|---|
| `/work-cycle` | One growth and trim session (`work-cycle.md`): small PRs, a log entry, a summary |
| `/kb-build <topic>` | Knowledge-base builder (`prompts/knowledge-base-builder.md`) |
| `/diagnose <scenario>` | Organizational diagnostic (`prompts/org-diagnostic.md`) |
| `/isomorphism <thing>` | Cross-medium physics and bond graphs (`prompts/cross-medium-physics.md`) |

4. Run `/work-cycle` on Monday and Thursday nights by hand, or on any
   schedule your Claude Code setup offers. It never merges: J merges each
   PR, and merging publishes the site.

## What's in this folder

- `work-cycle.md`: the twice-weekly session as a runnable prompt.
- `cycle-log.md`: one entry per cycle; every cycle reads it first and
  appends to it.
- `prompts/`: J's three reusable prompts, as J wrote them, with a short
  header on how their output lands on the site.

## What lives elsewhere

- Site conventions, build, deploy and PR rules: `CLAUDE.md` at the repo
  root.
- The notes themselves: `content/notes/` (once PR #190 merges).
- Things that never belong in this public repo: anything private, and
  real workplace scenarios from J's job. Those stay in the conversation
  or in a private repo.
