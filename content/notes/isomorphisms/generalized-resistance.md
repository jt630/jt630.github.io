---
title: "A resistor is any element that turns flow into effort and burns the product as heat"
date: 2026-12-26
description: "Resistors, dashpots, orifices, thermal and acoustic resistance all obey e = R f and dissipate R f squared."
note: concept
up: "[[isomorphisms-moc]]"
wikinames: ["Generalized resistance", "R-element"]
tags: [bond-graphs, isomorphisms, physics, dissipation]
---

## Math / physics anchor

**Universal skeleton.** The R-element is an algebraic, memoryless relation between the effort and flow on one bond (see [[effort-and-flow]]):

$$
e = \Phi_R(f), \qquad \text{linear: } e = R\,f, \qquad P_{\text{diss}} = e f = R f^2 = e^2/R \ge 0.
$$

It touches neither \(p = \int e\,dt\) nor \(q = \int f\,dt\), so it stores nothing and adds no state to the model. Its role is dissipation: power leaves the modeled domain irreversibly (as heat). Passivity is the defining constraint: \(e f = f\,\Phi_R(f) \ge 0\) at every operating point, which in the linear case means \(R \ge 0\).

| Domain | Component | Law | Typical R |
|---|---|---|---|
| Electrical | resistor | \(V = R I\) | Ω |
| Mech. translational | viscous dashpot | \(F = c\,v\) | N·s/m |
| Mech. rotational | bearing viscous drag | \(\tau = b\,\omega\) | N·m·s/rad |
| Hydraulic | laminar pipe (Hagen-Poiseuille) | \(\Delta P = \frac{8\mu L}{\pi r^4} Q\) | Pa·s/m³ |
| Hydraulic | sharp-edged orifice | \(\Delta P \propto Q^2\) (nonlinear) | linearize about \(Q_0\) |
| Thermal (pseudo) | wall conduction | \(\Delta T = \frac{L}{kA}\dot Q\) | K/W |
| Acoustic | fibrous lining, narrow slits | \(p = R_a U\) | Pa·s/m³ |

**Worked number (hydraulic).** Hydraulic oil (\(\mu = 0.03\) Pa·s, \(\rho = 870\) kg/m³) in a 10 m line of 5 mm bore radius at \(Q = 10^{-4}\) m³/s (6 L/min): \(R = 8\mu L/(\pi r^4) = 1.22\times10^{9}\) Pa·s/m³, so \(\Delta P = 1.22\times10^5\) Pa (1.2 bar) and the line burns \(R Q^2 = 12.2\) W. Reynolds number is 369, so the laminar formula holds. Thermal check: 0.1 m of insulation (\(k = 0.04\) W/m·K) over 10 m² gives \(R = 0.25\) K/W, so a 20 K indoor-outdoor difference leaks 80 W.

## Organizational translation

The [[cross-domain-translation-table]] maps resistance to friction per item: approval steps, re-keying, context switches. The useful sharpening is the \(f^2\) law. Dissipation in a linear resistor grows with the *square* of flow, so friction that is tolerable at low volume becomes the dominant cost at high volume. A three-signature change board that costs nothing at 5 changes a month eats a week of senior attention at 50. The orifice row is the warning: many organizational resistances are nonlinear, cheap at low flow and sharply worse near saturation, which is what [[kingman-formula]] predicts for queues near full utilization.

## Where local businesses bleed money from this

- **Contractor quote approvals.** Illustrative: every quote over $2,000 needs the owner's review, 20 minutes each. At 10 quotes a week that is 3.3 owner-hours; at 30 it is 10 hours and quotes go out days late. Fix: a priced line-item template with a pre-approved margin band, owner reviews exceptions only.
- **Retail double entry.** Receiving staff write counts on paper, then someone types them into the POS. Every unit of flow pays the re-entry cost twice. Fix: scan at the dock.

## Where the analogy breaks

Physical resistance dissipates energy that is gone for good. Organizational friction sometimes carries information (a review step that catches real errors is closer to a filter than a resistor). The test is whether the step changes decisions; if it never does, it is pure R. Also, a dashpot does not get tired; human resistance changes with morale and load, so R is not constant. Inside physics: dry friction is not a resistor at all, since force at zero velocity is set-valued (see [[where-analogies-break]]), and thermal "resistance" dissipates no power in the pseudo-bond graph; in a true bond graph it produces entropy instead.

## Links

- In this set: [[effort-and-flow]], [[generalized-capacitance]], [[generalized-inertance]], [[second-order-system-across-domains]], [[where-analogies-break]]
- Elsewhere in the notes: [[cross-domain-translation-table]], [[kingman-formula]], [[theory-of-constraints]], [[quote-to-cash]], [[damping-ratio]]
- Not written yet: [[approval-chain-cost-model]]

## Sources

- Dean Karnopp, Donald L. Margolis, Ronald C. Rosenberg, *System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems*, 5th ed., Wiley, 2012.
- MIT 2.14 handout, "One-port elements" (D-type elements; thermal resistance dissipates no power): https://web.mit.edu/2.14/www/Handouts/OnePorts.pdf
- Henry M. Paynter, *Analysis and Design of Engineering Systems*, MIT Press, 1961.

## Atomic thesis

An R-element is a memoryless, passive map from flow to effort that dissipates \(R f^2\), and it is the only one of the basic elements that adds damping without adding state. In every domain it is what turns a ringing system into a settling one. Because dissipation scales with the square of flow, friction that is cheap at low volume dominates at high volume.
