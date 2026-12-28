---
title: "Isomorphisms: one set of equations for circuits, machines, pipes, air and heat"
date: 2026-12-26
description: "Map of the bond-graph notes: effort, flow and five element types describe every lumped energy domain, and the seams where that breaks are as instructive as the matches."
note: moc
wikinames: ["Isomorphisms", "Bond graphs"]
tags: [moc, bond-graphs, isomorphisms, physics, system-dynamics]
---

# Isomorphisms across media

**Thesis.** Henry Paynter's bond graphs (1959, published 1961) show that electrical, mechanical, rotational, hydraulic and acoustic systems share one structure: a power bond of effort times flow, three one-port elements (R, C, I), two two-ports (TF, GY), and two junctions. This set builds that structure, tests it on the classic second-order system, then marks where it fails, because the failures decide how far the mapping onto organizations in [[taylor-shannon-moc|Taylor × Shannon]] can be trusted.

## Reading order

**The skeleton**
1. [[effort-and-flow]]: every energy exchange is an effort-flow pair whose product is power; \(p = \int e\) and \(q = \int f\) are the state variables.
2. [[generalized-resistance]]: \(e = Rf\), memoryless, dissipates \(Rf^2\); friction that is cheap at low volume dominates at high volume.
3. [[generalized-capacitance]]: \(q = Ce\), integrates net flow, stores \(\tfrac12 Ce^2\); springs, tanks, cavities, backlogs.
4. [[generalized-inertance]]: \(p = If\), integrates effort, stores \(\tfrac12 If^2\); masses, fluid columns, and water hammer when you stop them fast.
5. [[transformers-and-gyrators]]: lossless two-ports; TF rescales by \(n\) and reflects impedances by \(n^2\), GY swaps effort and flow and turns C into I.
6. [[bond-graph-junctions]]: 0 (common effort) and 1 (common flow) are Kirchhoff's laws for every domain, and causality strokes write \(\dot x = Ax + Bu\).

**The payoff**
7. [[second-order-system-across-domains]]: RLC, mass-spring-damper, hydraulic line, Helmholtz resonator and torsional pendulum are one ODE with \(\omega_n = 1/\sqrt{IC}\), \(\zeta = \frac R2\sqrt{C/I}\); pairs with [[damping-ratio]].
8. [[mobility-vs-impedance-analogy]]: force-voltage (Maxwell) and force-current (Firestone 1933) both work, but only the second preserves topology; pick the conserved quantity as the through variable.

**The limits**
9. [[where-analogies-break]]: thermal has no inertance and RC networks cannot ring, heat flow is not power, friction and hysteresis are not functions, reluctance stores rather than dissipates.
10. [[organization-as-bond-graph]] (seed, speculative): J's element-by-element mapping onto organizations, graded usable, partial or metaphor; only conservation of work items transfers exactly.

## Connections to the other themes

- [[taylor-shannon-moc]]: the parent theme; [[cross-domain-translation-table]] is the bridge row-by-row.
- [[flow-queues-moc]]: the quantitative side of the org mapping (Little, Kingman, stocks and flows).
- [[control-cybernetics-moc]]: state-space, observability and feed-forward built on the \(\dot x = Ax + Bu\) this set derives.
- [[signal-measurement-moc]]: how to measure the flow and effort variables without fooling yourself.
- [[org-design-moc]]: the topology that the junctions describe.
- [[diagnostic-patterns-moc]]: where these models meet Boise trades, dental offices and contractors.

## Open questions

- Is there a measurable organizational effort (cost of delay per item-week is the lead candidate) whose product with flow is conserved across handoffs?
- Which real organizational interfaces behave like gyrators rather than transformers?
- Can team inertance be estimated from observed step responses, such as the output ramp after a hire or a reorg?
- Port-Hamiltonian form gives passivity guarantees for physical networks; is there any organizational analogue of a storage function that cannot increase without input?
- Distributed systems (transmission lines, heat conduction) need PDEs, not lumped elements; at what scale does an organization stop being lumped?

## Atomic thesis

Five element types, two junctions and one power bond describe every lumped linear energy system, so one set of equations covers circuits, machines, pipes and air. The analogy is exact where the element sets match and \(e \cdot f\) is power, and it fails in precise, teachable ways elsewhere. Carry it into organizations only as far as conservation laws carry it.
