---
title: "Transformers scale effort and flow inversely, gyrators swap them, and neither loses a watt"
date: 2026-12-26
description: "Levers, gearboxes, pistons and electrical transformers rescale a bond; DC motors and gyroscopes turn effort on one side into flow on the other; both conserve power exactly."
note: concept
up: "[[isomorphisms-moc]]"
wikinames: ["Transformers and gyrators", "TF element", "GY element", "Gyrator"]
tags: [bond-graphs, isomorphisms, physics, two-ports, mechatronics]
---

## Math / physics anchor

**Universal skeleton.** These are the two ideal two-ports. Neither stores nor dissipates energy; each only re-expresses power arriving on bond 1 as power leaving on bond 2.

$$
\textbf{TF:}\quad e_1 = n\,e_2,\quad f_2 = n\,f_1 \qquad\Rightarrow\qquad e_1 f_1 = n e_2 f_1 = e_2 f_2 .
$$

$$
\textbf{GY:}\quad e_1 = r\,f_2,\quad e_2 = r\,f_1 \qquad\Rightarrow\qquad e_1 f_1 = r f_2 f_1 = e_2 f_2 .
$$

A transformer keeps effort tied to effort and flow tied to flow, scaled in opposite directions. A gyrator crosses them: effort on one side is set by flow on the other. (Sign and direction conventions for \(n\) vary between textbooks; the structure does not.)

| Domain | TF example | Modulus | GY example | Modulus |
|---|---|---|---|---|
| Mech. translational | lever | arm ratio | (none common) | |
| Mech. rotational | gear pair | tooth ratio | gyroscope: torque on one axis, precession rate on the other | spin angular momentum \(H\) |
| Hydraulic to mechanical | piston: \(F = A P\), \(Q = A v\) | area \(A\) | (none common) | |
| Electrical | transformer | turns ratio | Hall-effect gyrator (circuit theory) | |
| Electrical to rotational | (none) | | DC motor: \(\tau = k\,i\), \(v_{\text{emf}} = k\,\omega\) | \(k\) |
| Electrical to acoustic | (none) | | moving-coil loudspeaker: force \(= Bl\,i\), emf \(= Bl\,v\) | \(Bl\) |

**Worked numbers (python3-checked).**
- DC motor, \(k = 0.05\) N·m/A (equivalently V·s/rad; power conservation forces the two constants to be equal in SI): at 10 A and 300 rad/s, torque 0.5 N·m, back-EMF 15 V, and \(15 \times 10 = 0.5 \times 300 = 150\) W on both sides.
- Hydraulic cylinder, \(A = 0.002\) m² at 10 MPa and \(Q = 10^{-4}\) m³/s: force 20 kN, rod speed 0.05 m/s, \(10^7 \times 10^{-4} = 2\times10^4 \times 0.05 = 1\) kW.

**What the two-ports do to the elements behind them.** A TF scales impedances by \(n^2\): a load inertia \(J_L = 0.5\) kg·m² behind a 10:1 reduction looks like \(0.5/10^2 = 0.005\) kg·m² from the motor shaft. A GY dualizes: an element seen through it changes type. Rotor inertia \(J\) seen from the motor terminals behaves as a capacitor \(C = J/k^2\) (from \(\tau = J\dot\omega\), \(k i = J\dot e/k\)); with \(J = 10^{-4}\) kg·m² and \(k = 0.05\) that is 0.04 F. This is why the electrical model of a motor has a capacitor in it even though the motor contains none.

## Organizational translation

My reading: a TF is a faithful translator between levels. A manager who turns "the client is very unhappy" (high effort, low flow of specifics) into "fix these three tickets by Friday" (lower effort, higher flow) is acting as a transformer, and in the ideal case nothing is lost. Real translators lose power, which is the [[data-processing-inequality]] in another guise. A GY is stranger: a conversion where pressure on one side becomes rate on the other. A sales commission plan is a candidate: pressure on margins becomes flow of calls. See [[organization-as-bond-graph]] for how speculative this gets.

## Where local businesses bleed money from this

- **Contractor owner as a lossy transformer.** Illustrative: the client explains the job to the owner, who re-explains it to the foreman, who re-explains it to the crew. Each step drops details; two of every ten jobs need a return trip. Fix: one written scope with photos that travels unchanged from client to crew (see [[tribal-knowledge-capture]]).
- **Mismatched gearing.** A retail shop sets one price-change rule for every SKU, so a promotion that needs fast, small adjustments gets the same slow review as a new product line. Fix: pick the ratio to the load, standing approvals for small changes.

## Where the analogy breaks

Ideal two-ports are lossless by definition; every real gearbox, transformer and middle manager has losses, modeled by adding R-elements. Organizational "translation" also adds noise and changes meaning, which a scalar modulus cannot represent. Inside physics, the modulus can depend on state (a crank's ratio depends on angle, giving a modulated TF), which bond graphs handle but simple analogies do not.

## Links

- In this set: [[effort-and-flow]], [[bond-graph-junctions]], [[generalized-capacitance]], [[generalized-inertance]], [[mobility-vs-impedance-analogy]], [[organization-as-bond-graph]]
- Elsewhere in the notes: [[cross-domain-translation-table]], [[data-processing-inequality]], [[attenuators-and-amplifiers]], [[tribal-knowledge-capture]]
- Not written yet: [[impedance-matching-handoffs]]

## Sources

- Dean Karnopp, Donald L. Margolis, Ronald C. Rosenberg, *System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems*, 5th ed., Wiley, 2012.
- Henry M. Paynter, *Analysis and Design of Engineering Systems*, MIT Press, 1961.

## Atomic thesis

A transformer rescales a bond (effort up, flow down, by the same factor) and reflects impedances by \(n^2\); a gyrator crosses effort into flow and turns a capacitor into an inertia when you look through it. Both are exactly power-conserving, so every loss in a real converter is a separate resistor. The DC motor's equal torque and back-EMF constants are that conservation law made visible.
