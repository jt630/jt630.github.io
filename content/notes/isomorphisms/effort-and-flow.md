---
title: "Every power-carrying connection is a pair of variables whose product is power"
date: 2026-12-26
description: "Voltage and current, force and velocity, torque and angular velocity, pressure and volume flow: one effort, one flow, and their product is watts."
note: concept
up: "[[isomorphisms-moc]]"
wikinames: ["Effort and flow", "Power variables", "Energy variables"]
tags: [bond-graphs, isomorphisms, physics, system-dynamics]
---

## Math / physics anchor

Henry Paynter's bond graph (introduced in a lecture at Case on 24 April 1959, collected in his 1961 MIT Press book) starts from one observation: wherever two subsystems exchange energy, the exchange is carried by a pair of conjugate variables, an **effort** \(e(t)\) and a **flow** \(f(t)\), with

$$
P(t) = e(t)\,f(t).
$$

Integrating each gives the two **energy variables**:

$$
p(t) = \int e\,dt \quad\text{(generalized momentum)}, \qquad q(t) = \int f\,dt \quad\text{(generalized displacement)}.
$$

Every lumped element is then classified by which of \(e, f, p, q\) it relates: a source fixes \(e\) or \(f\); a resistor relates \(e\) to \(f\); a capacitor relates \(q\) to \(e\); an inertia relates \(p\) to \(f\); transformers and gyrators relate two bonds without storing or losing energy. That four-variable square (\(e, f, p, q\)) is the universal skeleton every note in [[isomorphisms-moc|this set]] reuses.

| Domain | Effort \(e\) | Flow \(f\) | Momentum \(p\) | Displacement \(q\) | Worked power |
|---|---|---|---|---|---|
| Electrical | voltage V | current A | flux linkage V·s | charge C | 12 V × 2 A = 24 W |
| Mech. translational | force N | velocity m/s | momentum N·s | position m | 100 N × 0.5 m/s = 50 W |
| Mech. rotational | torque N·m | angular velocity rad/s | angular momentum N·m·s | angle rad | 0.5 N·m × 300 rad/s = 150 W |
| Hydraulic | pressure Pa | volume flow m³/s | pressure momentum Pa·s | volume m³ | 10 MPa × 1 L/s = 10 kW |
| Acoustic | sound pressure Pa | volume velocity m³/s | Pa·s | m³ | same units as hydraulic |
| Thermal (true) | temperature K | entropy flow W/K | (none used) | entropy J/K | 300 K × 0.333 W/K = 100 W |
| Thermal (pseudo) | temperature difference K | heat flow W | (none) | heat J | product K·W is **not** power |

Effort is what you measure across an element (relative to a reference); flow is what passes through it. The thermal rows matter: in a true bond graph the flow paired with temperature is entropy flow \(\dot S\), because \(T\dot S = \dot Q\) is the power. Most engineers use the pseudo-bond graph with heat flow \(\dot Q\) as the flow, which makes linear thermal resistance and capacitance easy but breaks the power product (see [[where-analogies-break]]).

## Organizational translation

My reading: the useful import is the discipline of always naming *two* variables at every interface. A manager who tracks only pressure (priority, escalations, deadlines) is reading voltage with no ammeter. A dashboard showing only throughput (tickets closed per week) is reading current with no idea what drives it. Power, in the physical sense, needs both; the organizational analogue is "how hard are we pushing, and what is actually moving." The existing [[cross-domain-translation-table]] already maps effort to pressure or priority and flow to work items per unit time. [[team-channel-capacity]] supplies the ceiling on that flow.

## Where local businesses bleed money from this

- **HVAC dispatcher pushing hard, nothing moving.** Illustrative: the owner calls techs five times a day to "hurry up" (high effort), but jobs completed per day stays flat at 4 because parts runs are the real constraint. Fix: log jobs completed per tech-day next to the escalations, and stop pushing where flow does not respond.
- **Dental front desk measuring only flow.** A count of recall calls made per day says nothing about whether patients feel any pull to book. Fix: pair "calls made" with "appointments booked per call."

## Where the analogy breaks

In physics, \(e \cdot f\) has units of watts and is conserved at junctions. Priority times tickets per day has no conserved unit; doubling pressure does not double anything reliably. Treat the pair as a measurement checklist, not an energy budget. Thermal shows the same crack inside physics itself: the convenient variable pair is not a power pair.

## Links

- In this set: [[generalized-resistance]], [[generalized-capacitance]], [[generalized-inertance]], [[transformers-and-gyrators]], [[bond-graph-junctions]], [[organization-as-bond-graph]]
- Elsewhere in the notes: [[cross-domain-translation-table]], [[team-channel-capacity]], [[stocks-and-flows]], [[littles-law]]
- Not written yet: [[port-hamiltonian-systems]]

## Sources

- Henry M. Paynter, *Analysis and Design of Engineering Systems*, MIT Press, 1961.
- Henry M. Paynter, "The Gestation and Birth of Bond Graphs" (2000), hosted by R. Longoria, UT Austin: https://sites.utexas.edu/longoria/wp-content/uploads/sites/6014/2020/10/Birth_of_-Bond_Graphs.pdf
- Dean Karnopp, Donald L. Margolis, Ronald C. Rosenberg, *System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems*, 5th ed., Wiley, 2012.
- MIT 2.14 handout, "One-port elements" (through and across variables; thermal product is not power): https://web.mit.edu/2.14/www/Handouts/OnePorts.pdf

## Atomic thesis

Any lumped energy exchange is a bond carrying an effort and a flow whose product is power, and their time integrals \(p\) and \(q\) are the only state variables physics needs. The same five-element vocabulary then describes circuits, machines, pipes and air cavities. Thermal is the exception that proves the rule: the convenient pair \(T, \dot Q\) does not multiply to power.
