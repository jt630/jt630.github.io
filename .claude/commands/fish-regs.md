Check the official fishing regulations for a trip, for any water, any date.

## Why this exists

The `/fishing/` page rates CONDITIONS (flow, water temp, weather). It knows
nothing about LEGALITY. On 2026-12-01 it scored Silver Creek 81 "Prime" while
IDFG rules had that stretch **closed to fishing** (Dec 1 through the Friday
before Memorial Day). Never recommend a spot from the rating alone: run this
first, and say so if a top-rated spot is closed.

## Steps

1. Get from the user, only what they haven't said: **where** (a saved spot, or
   any Idaho water), **the date**, and **what they'll fish for / how** (fly,
   spin, bait, keeping fish or releasing).

2. Saved spots (`data/fishing.yaml`, each has a `regs:` mapping):

   ```bash
   python scripts/fish_regs.py spots --on YYYY-MM-DD
   ```

   Any other water, by IDFG Fishing Planner ID:

   ```bash
   python scripts/fish_regs.py water 70008 --on YYYY-MM-DD
   ```

   Finding an ID: open https://idfg.idaho.gov/ifwis/fishingplanner/ , search the
   water, copy the number at the end of the URL (`.../water/70008`). A web
   search for "IDFG fishing planner <water name>" also surfaces these URLs.
   **Rivers are split into stretches with different rules**, so work out which
   stretch they'll actually fish (bridge, access point, mile marker). If the
   spot's `regs:` lists two stretches, ask which, or show both.

   Add `--all` for every species' limits, or `--species trout,whitefish,bass`.

3. **Apply the trip date yourself.** The script prints the text; it does not
   decide. Seasonal rules look like "December 1 through March 31 - trout -
   catch-and-release". Walk through them for the trip date and state the result
   plainly: open / closed / catch-and-release / limit N, minimum size, gear
   (barbless, no bait, fly-only, no boats/rafts), motors.

4. Always cover, even when nothing special applies: bull trout and sturgeon are
   catch-and-release statewide in these regions; whitefish limit; license
   (Idaho license; Oregon license for the Owyhee); and that a **closure** or
   **gear rule** beats a good conditions rating.

5. Oregon spots (`agency: OR`): the script only prints pointers. IDFG rules do
   not apply. Check ODFW (https://myodfw.com/fishing and
   https://www.eregulations.com/oregon/fishing) for the zone and stretch, and
   say plainly that you could not verify them if you couldn't.

6. Check for in-season changes: https://idfg.idaho.gov/rules/fishing lists
   emergency closures and booklet revisions. Link it, and tell the owner to look
   before they go. Do not claim the rules are "confirmed current" beyond what
   the planner page shows.

## Output

Lead with the answer for the date: **Legal to fish? Keep or release? Gear
limits?** Then the exact rule text you relied on, quoted, with the planner URL.
Then anything uncertain (which stretch, Oregon, stale data). This is a planning
aid, not legal advice: the owner confirms with IDFG/ODFW or a conservation
officer when it matters.

## Hard rules

- **Do not work around the planner's bot protection.** Its name-search API
  (`/api/2.0/autocomplete`) returns 403 to scripts. Do not spoof browser
  headers, Referer, or X-Requested-With to get past it. Same etiquette as
  Auction Watch: a block is a stop sign. Use the water pages by ID, which are
  public, and have the owner or a web search supply the ID.
- Fetch only the pages you need; never loop over the whole planner.

## Adding a new saved spot's regs

In `data/fishing.yaml` add to the spot:

```yaml
regs: {agency: idfg, waters: [PLANNER_ID], note: "stretch caveat"}
```

Use `agency: OR` for Oregon water. Hugo ignores the key; only the script reads it.
