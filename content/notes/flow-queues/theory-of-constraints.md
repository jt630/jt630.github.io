---
title: "A chain's throughput is set by its narrowest step, so improvement anywhere else is wasted until the bottleneck moves"
date: 2026-12-26
description: "Goldratt's theory of constraints: find the bottleneck, keep it busy on the right work, make everything else serve it, then widen it."
note: concept
up: "[[flow-queues-moc]]"
wikinames: ["Theory of constraints", "TOC", "Drum-buffer-rope", "Five focusing steps"]
tags: [bottleneck, goldratt, throughput, max-flow, operations]
---

## Math / physics anchor

**Saturating steps in series.** If stage \(i\) can process at most \(\mu_i\) jobs per week, a serial line delivers

$$
\lambda_{\max} = \min_i \mu_i
$$

**Network form.** In any flow network, the maximum flow from source to sink equals the capacity of the minimum cut, the smallest total capacity of edges whose removal disconnects the two (Ford and Fulkerson, 1956). For a simple chain the min cut is the single narrowest pipe; in a network with parallel paths it can be a combination of edges.

**Resistances.** For linear resistances in series, flow is \(Q = \Delta P / \sum_i R_i\): every resistance counts, but the largest dominates. My reading: real work steps behave more like saturating valves than linear resistors, so the min rule is the better model at high load and the sum rule at low load.

**Worked number (illustrative).** A shop takes 40 leads a week, can write 12 quotes, and can install 15 jobs. Throughput into installs is at most 12 a week. Hiring a third install crew (raising 15 to 22) adds nothing; one more quote a week adds one job a week.

## Organizational translation

Goldratt's novel *The Goal* (1984, with Jeff Cox) gave the idea its popular form. The five focusing steps:

1. **Identify** the constraint: where does work pile up, and which step, if it gained an hour, would raise output?
2. **Exploit** it: never let it idle, never let it work on defective inputs or low-value items.
3. **Subordinate** everything else to it: other steps run at its pace, even if that leaves them idle.
4. **Elevate** it: add capacity only after the first three are done.
5. **Repeat**, and do not let inertia (yesterday's rules) become the new constraint.

**Drum-buffer-rope** (Goldratt and Fox, *The Race*, 1986): the bottleneck is the drum that sets the pace; a time buffer of work in front of it protects it from upstream hiccups; a rope ties the release of new work to the drum's consumption. That rope is a [[wip-limits|WIP limit]] anchored at the bottleneck.

In corporate IT the constraint is often a person or board rather than a machine: the one DBA who can approve schema changes, the security review, the change advisory board. Local efficiency projects elsewhere (faster builds, more developers) only lengthen the queue in front of that person.

## Where local businesses bleed money from this

- **The owner's quoting hour (illustrative).** If quoting is the constraint, a quote takes 2 owner-hours, closes 30% of the time and the average job is $4,000, then each quote is worth $1,200 of expected revenue and each owner-hour at the quoting desk is worth about $600. An hour the owner spends driving to pick up parts costs the business $600 of throughput, not the owner's wage.
  - *Fix:* move every non-quoting task off the owner (parts runs, scheduling calls, invoicing), and have the office pre-qualify leads so the owner never spends a constraint hour on a tire-kicker. See [[owner-bandwidth]].
- **Landscaping crew waiting on materials (illustrative).** A crew that can install two patios a week does one because the supply yard delivers late. The constraint is material release, not labour.
  - *Fix:* order and stage materials one job ahead (the buffer), tied to the install schedule (the rope).

## Where the analogy breaks

- Pipes do not choose their capacity. People at the bottleneck tire, and running them flat-out pushes them up the [[kingman-formula|Kingman]] curve, so "exploit" must still leave some slack.
- The constraint moves. Fix quoting and installs may become the bottleneck; in a seasonal business it can move every few months.
- Some constraints are in the market (not enough demand) or in policy (a rule nobody questioned). Those have no pipe diameter to widen.
- Min-cut assumes fixed capacities. With variable job sizes, the bottleneck can shift week to week, and the "narrowest pipe" is a distribution, not a number.

## Links

- In this set: [[littles-law]], [[kingman-formula]], [[wip-limits]], [[cost-of-delay]], [[flow-queues-moc]]
- Elsewhere in the notes: [[owner-bandwidth]], [[bottleneck-audit]], [[generalized-resistance]], [[team-channel-capacity]], [[decision-rights]]
- Not written yet: [[max-flow-min-cut]], [[shifting-bottlenecks]]

## Sources

- Eliyahu M. Goldratt and Jeff Cox, *The Goal: A Process of Ongoing Improvement*, North River Press, 1984.
- Eliyahu M. Goldratt and Robert E. Fox, *The Race*, North River Press, 1986.
- L. R. Ford Jr. and D. R. Fulkerson, "Maximal flow through a network," *Canadian Journal of Mathematics* 8, 1956.
