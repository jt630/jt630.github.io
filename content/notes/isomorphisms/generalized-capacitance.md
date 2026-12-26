---
title: "A capacitor is any element that integrates net flow and pushes back with effort"
date: 2026-12-26
description: "Capacitors, springs, tanks, thermal masses and air cavities all store the integral of flow and return it as effort, holding energy one half C e squared."
note: concept
up: "[[isomorphisms-moc]]"
wikinames: ["Generalized capacitance", "C-element", "Compliance"]
tags: [bond-graphs, isomorphisms, physics, energy-storage]
---

## Math / physics anchor

**Universal skeleton.** The C-element relates generalized displacement \(q = \int f\,dt\) to effort:

$$
q = \Phi_C(e), \qquad \text{linear: } q = C\,e \;\Rightarrow\; f = C\,\frac{de}{dt}, \qquad E = \int e\,dq = \frac{q^2}{2C} = \tfrac12 C e^2 .
$$

Its natural (integral) causality takes flow in and gives effort out: \(e(t) = \frac1C\left(q_0 + \int_0^t f\,d\tau\right)\). So \(q\) is a state variable, and the element is a pure integrator of net inflow. Role: storage of potential-type energy, the kind that depends on displacement.

| Domain | Component | \(q\) | Law | \(C\) |
|---|---|---|---|---|
| Electrical | capacitor | charge | \(Q = C V\) | F |
| Mech. translational | spring | extension \(x\) | \(x = F/k\) | compliance \(1/k\), m/N |
| Mech. rotational | torsion spring or shaft | angle \(\theta\) | \(\theta = \tau/\kappa\) | \(1/\kappa\), rad/(N·m) |
| Hydraulic | open tank of area \(A\) | volume | \(V = \frac{A}{\rho g}P\) | \(A/(\rho g)\), m³/Pa |
| Hydraulic | gas accumulator | volume | small-signal \(dV = C\,dP\) | \(V_0/(n P_0)\), \(n=1\) isothermal, \(\gamma\) adiabatic |
| Thermal (pseudo) | thermal mass | heat | \(Q_h = m c_p\,\Delta T\) | \(m c_p\), J/K |
| Acoustic | closed cavity | volume displaced | \(V_d = \frac{V}{\rho c^2}p\) | \(V/(\rho c^2)\), m³/Pa |

Worked numbers (all checked in python3):
- Spring \(k = 1000\) N/m under 50 N: \(C = 10^{-3}\) m/N, \(x = 0.05\) m, \(E = \tfrac12 (10^{-3})(50^2) = 1.25\) J.
- Open water tank, \(A = 1\) m²: \(C = 1/(1000 \cdot 9.81) = 1.02\times10^{-4}\) m³/Pa. Adding 0.1 m³ raises bottom pressure by 981 Pa (10 cm of head).
- 1 L air cavity: \(C = 10^{-3}/(1.2 \cdot 343^2) = 7.1\times10^{-9}\) m³/Pa.
- 1 L gas accumulator precharged at 50 bar: \(2.0\times10^{-10}\) m³/Pa isothermal, \(1.4\times10^{-10}\) adiabatic (\(\gamma = 1.4\)).
- 1 kg of water: 4186 J/K, so a 10 K rise stores 41.9 kJ.

Note the convention: in the force-effort bond graph a **mass is not a capacitor**; it is an inertia ([[generalized-inertance]]). In the mobility analogy, mass maps to a capacitor instead (see [[mobility-vs-impedance-analogy]]). The thermal row also differs: its stored energy is \(C\,\Delta T\), linear in effort, because heat itself is the energy.

## Organizational translation

The [[cross-domain-translation-table]] already names backlog as capacitance: it integrates arrivals minus completions, and the pressure people feel rises with it. That is [[stocks-and-flows]] in one line, \(q(t) = q_0 + \int (f_{in} - f_{out})\,dt\). The size of \(C\) is the interesting design variable. A large C (big buffer, deep inventory, cross-trained staff) means a given surge raises pressure only a little. A small C means every surge is felt immediately. My reading: trained bench staff are capacitance too, stored capability that releases flow when pressure rises.

## Where local businesses bleed money from this

- **Plumbing parts stock with C near zero.** Illustrative: a truck carries only today's parts. One unexpected water-heater swap means a 90-minute supply-house run, so one surprise costs two other calls. Fix: a stocked "top 30 parts" bin per truck, sized from last year's invoices.
- **Landscaping crew with too much C.** A backlog of 6 weeks of signed jobs feels safe but hides demand signals and makes customers wait; quotes accepted in April are installed in June. Fix: cap the signed backlog and quote start dates honestly (see [[wip-limits]], [[cost-of-delay]]).

## Where the analogy breaks

A physical capacitor returns its energy on demand. A backlog does not "push back" with a well-defined effort; it decays (requests go stale, customers leave), so it is a leaky capacitor at best, with an R in parallel. Inside physics: thermal storage has the right equation but its energy is linear in \(\Delta T\); gas compliance changes with pressure (\(C \propto 1/P\)); phase change makes effective thermal C nearly infinite at the transition (see [[where-analogies-break]]).

## Links

- In this set: [[effort-and-flow]], [[generalized-resistance]], [[generalized-inertance]], [[second-order-system-across-domains]], [[mobility-vs-impedance-analogy]]
- Elsewhere in the notes: [[cross-domain-translation-table]], [[stocks-and-flows]], [[wip-limits]], [[cost-of-delay]], [[littles-law]]
- Not written yet: [[buffer-sizing-rules]]

## Sources

- Dean Karnopp, Donald L. Margolis, Ronald C. Rosenberg, *System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems*, 5th ed., Wiley, 2012.
- MIT 2.14 handout, "One-port elements" (A-type storage, fluid and thermal capacitance): https://web.mit.edu/2.14/www/Handouts/OnePorts.pdf
- Henry M. Paynter, *Analysis and Design of Engineering Systems*, MIT Press, 1961.

## Atomic thesis

A C-element is an integrator: it accumulates net flow into a displacement \(q\) and expresses it as effort \(e = q/C\), storing \(\tfrac12 C e^2\). Springs, tanks, accumulators, cavities and capacitors differ only in units. The design question is always how large C should be, since it sets how much a surge moves the effort.
