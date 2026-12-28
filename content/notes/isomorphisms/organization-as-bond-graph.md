---
title: "An organization can be drawn as a bond graph, but only its queues conserve anything"
date: 2026-12-26
description: "A speculative element-by-element mapping of bond-graph parts onto organizations, graded by which pieces are quantitatively usable and which are metaphor."
note: seed
up: "[[isomorphisms-moc]]"
wikinames: ["Organization as bond graph", "Org bond graph"]
tags: [bond-graphs, isomorphisms, organizations, speculative, seed]
---

> **Seed, speculative.** This is J's own mapping, extended from the effort-flow rows of [[cross-domain-translation-table]]. It is a working hypothesis to test on real engagements, not established theory. Each row says how far it can be trusted.

## Math / physics anchor

**Universal skeleton.** A bond graph needs four things: an effort and a flow whose product is conserved power ([[effort-and-flow]]); storage elements with \(q = \int f\,dt\) and \(p = \int e\,dt\); junctions that conserve ([[bond-graph-junctions]]); and constitutive laws. Organizations reliably supply only one of these: a conserved *count* of work items. So the test for each mapping below is whether it rests on that conservation or on resemblance.

| Bond-graph part | Organizational candidate | Status |
|---|---|---|
| Flow \(f\) | work items or decisions per unit time | **Usable.** Countable, and conserved at every node. |
| Displacement \(q = \int f\,dt\) | cumulative items completed; backlog \(= \int (f_{in} - f_{out})\,dt\) | **Usable.** Exact bookkeeping (see [[stocks-and-flows]]). |
| Effort \(e\) | pressure, priority, deadline proximity | **Metaphor.** No unit, not conserved. My reading: cost of delay in dollars per item-week ([[cost-of-delay]]) is the best candidate for a measurable effort. |
| C-element | backlog, buffer stock, cross-trained staff | **Partly usable.** The integral is exact; the law \(e = q/C\) (pressure proportional to backlog) is a guess. |
| I-element | momentum of habit, roadmap commitment, hiring pipeline | **Speculative.** Lag is real, but there is no conserved momentum and no constitutive law. |
| R-element | approvals, re-keying, context switching | **Partly usable.** Time per item is measurable, and queue delay grows like \(\rho/(1-\rho)\) ([[kingman-formula]]), so it is a nonlinear R, not a linear one. |
| TF | a manager translating goals into tasks | **Metaphor.** Real translators lose information ([[data-processing-inequality]]); the modulus is not constant. |
| GY | a handoff where pressure on one side becomes rate on the other (commission plans, SLAs) | **Speculative.** An open question, see below. |
| 0-junction | shared queue or inbox: common backlog, arrivals split among servers | **Usable.** Flows sum exactly. |
| 1-junction | serial pipeline: in steady state every stage passes the same throughput, and delays add | **Usable.** Throughput equals the bottleneck rate ([[theory-of-constraints]]); time in system is the sum of stage times. |

**The one law that transfers exactly.** Little's law \(L = \lambda W\) holds for any stable system regardless of distributions ([[littles-law]]). Illustrative: 30 open jobs completing at 6 per day means an average of 5 days from sign to finish. The R-like row does carry real numbers under stated assumptions: for an M/M/1 stage with 1-hour mean service, mean wait in queue is \(\frac{\rho}{1-\rho}\) hours, so 4 h at 80% utilization, 9 h at 90%, 19 h at 95%.

## Organizational translation

My reading: use the bond graph as a drawing discipline, not a simulator. Draw nodes as 0-junctions (shared queues) or 1-junctions (serial steps), mark every store, and label each connection with what flows and what pushes. The drawing forces two questions at every interface: what is the flow, and what sets it. Anywhere the answer to "what is the flow" is fuzzy, the information flow is broken, and per [[never-automate-noise]] that is the first fix.

## Where local businesses bleed money from this

- **HVAC shop, no store drawn.** Illustrative: the owner thinks of jobs as call-to-invoice, but there is an unmarked C between "job done" and "invoice sent" (paper tickets on the dash). 12 jobs × $1,500 sitting there is $18,000 of unbilled work. Fix: draw it, then shrink it (see [[quote-to-cash]]).
- **Dental office, wrong junction.** Front desk and hygienists are run as a pipeline (1-junction) when they actually share a schedule (0-junction). Fix: one shared schedule view with flows summed.

## Where the analogy breaks

There is no conserved power, so energy methods (passivity, Lyapunov functions from stored energy) do not carry over. Elements change their own parameters: people learn, tire and quit. People inject information and intent, which no passive element does. And the "effort" side has no instrument. Everything left of the conservation of items is metaphor until measured.

## Open questions

- Is there an effort variable whose product with items per week is conserved across handoffs? Cost of delay is the first candidate to test.
- Does any real handoff behave like a gyrator, with pressure on one side setting rate on the other, and is a C seen through it experienced as an I?
- Can the "inertance" of a team be estimated from step responses, such as the ramp after a hire?

## Links

- In this set: [[effort-and-flow]], [[bond-graph-junctions]], [[transformers-and-gyrators]], [[where-analogies-break]], [[mobility-vs-impedance-analogy]]
- Elsewhere in the notes: [[cross-domain-translation-table]], [[littles-law]], [[kingman-formula]], [[stocks-and-flows]], [[cost-of-delay]], [[theory-of-constraints]], [[wip-limits]], [[team-channel-capacity]], [[bottleneck-audit]]
- Not written yet: [[cost-of-delay-as-effort]]

## Sources

- Dean Karnopp, Donald L. Margolis, Ronald C. Rosenberg, *System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems*, 5th ed., Wiley, 2012.
- John D. C. Little, "A Proof for the Queuing Formula: L = λW," *Operations Research* 9(3), 1961.
- Henry M. Paynter, *Analysis and Design of Engineering Systems*, MIT Press, 1961.

## Atomic thesis

Drawing an organization as a bond graph is honest only where items are conserved: flows, backlogs, shared queues and serial pipelines obey exact bookkeeping and Little's law. Effort, inertance, transformers and gyrators are metaphors until someone finds a measurable effort whose product with flow is conserved. Use the graph to force "what flows and what pushes" at every interface, not to simulate.
