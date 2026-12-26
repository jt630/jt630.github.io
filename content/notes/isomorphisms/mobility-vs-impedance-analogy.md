---
title: "The force-current analogy keeps a machine's topology while the force-voltage analogy turns it inside out"
date: 2026-12-26
description: "Maxwell's impedance analogy maps force to voltage and swaps series with parallel; Firestone's 1933 mobility analogy maps force to current and draws the circuit in the shape of the machine."
note: concept
up: "[[isomorphisms-moc]]"
wikinames: ["Mobility analogy", "Impedance analogy", "Firestone analogy", "Through and across variables"]
tags: [bond-graphs, isomorphisms, network-theory, history, acoustics]
---

## Math / physics anchor

**Universal skeleton.** There are two consistent ways to map mechanics onto circuits, and they differ in which mechanical variable plays effort.

| Mechanical | Impedance analogy (force-voltage) | Mobility analogy (force-current) |
|---|---|---|
| force \(F\) | voltage | current |
| velocity \(v\) | current | voltage |
| mass, \(F = m\dot v\) | inductor \(L = m\) | capacitor to ground \(C = m\) |
| spring, \(\dot F = k v\) | capacitor \(C = 1/k\) | inductor \(L = 1/k\) |
| dashpot, \(F = c v\) | resistor \(R = c\) | resistor \(R = 1/c\) |
| elements sharing a velocity ("parallel" in the machine) | series loop | parallel |
| elements sharing a force ("series" in the machine) | parallel | series |

The **impedance analogy** is traditionally credited to Maxwell (1873), who used mechanical pictures to explain electrical phenomena; Heaviside coined "impedance" only in 1886. It matches the standard bond-graph convention (force as effort; see [[effort-and-flow]]). Its cost: a mechanical node, where several parts share one velocity, becomes an electrical *loop* sharing one current. Converting a mechanical network therefore means drawing its dual graph, and a non-planar graph has no dual, so some machines have no impedance-analogy circuit without extra transformers.

**Firestone (1933)** proposed the **mobility analogy** in "A New Analogy Between Mechanical and Electrical Systems" (J. Acoust. Soc. Am. 3, 249-267). He listed four shortcomings of the force-voltage scheme, among them that it treats force as an "across" quantity when force is transmitted *through* a member, and that it reverses series and parallel. Mapping force to current and velocity to voltage removes these. Each mass connects between its point and the inertial frame (one terminal at ground), so the circuit has a node for every point in the machine. In his words, "the equivalent electrical circuit is drawn to resemble the original mechanical system."

**Trent (1955)**, "Isomorphisms between oriented linear graphs and lumped physical systems" (J. Acoust. Soc. Am. 27, 500ff), generalized this into **through** and **across** variables on an oriented linear graph: across variables (velocity, voltage, pressure, temperature) are measured between two nodes; through variables (force, current, flow, heat flow) pass along a branch and satisfy a node law. When the through quantity is conserved, the node law is Kirchhoff's current law and the model graph has the same topology as the physical system. That is the formal reason mobility preserves topology.

**Worked mapping.** A mass \(m\) on a spring \(k\) and dashpot \(c\) to ground, driven by force \(F(t)\). All three share the mass's velocity. Mobility: current source \(F\) into a node with \(C = m\), \(L = 1/k\), \(R = 1/c\) all in parallel to ground, i.e. a parallel RLC tank. Impedance: voltage source \(F\) driving \(L = m\), \(C = 1/k\), \(R = c\) in series. Both give \(\omega_n = \sqrt{k/m}\); \(\zeta = c/(2\sqrt{km})\) in both (check: parallel RLC \(\zeta = \frac{1}{2R}\sqrt{L/C} = \frac{c}{2}\sqrt{\frac{1}{km}}\)). Same physics, different drawing (see [[second-order-system-across-domains]]).

## Organizational translation

My reading: the choice of analogy is a choice of what you call "effort," and the wrong choice turns your org chart inside out. If you model *work items* as the through variable (conserved at every node, like current), the model's topology matches the actual handoff graph, and node laws are just [[littles-law]] and conservation of tickets. If you model *pressure* as the through variable, the model's diagram stops looking like the organization and nobody can check it against reality. For a diagnostic map that a business owner must recognize, preserve topology.

## Where local businesses bleed money from this

- **Process map nobody recognizes.** Illustrative: a consultant hands an HVAC owner a diagram organized by "pressure sources" rather than by who hands what to whom; the owner cannot find their own dispatcher on it and ignores it. Fix: draw the map along the actual job path (call, dispatch, visit, invoice), with jobs as the conserved through quantity.
- **Wrong conserved quantity.** A retail store tracks "urgency" per vendor instead of units on order, so stock never reconciles. Fix: pick the quantity that is actually conserved (units), and derive urgency from it.

## Where the analogy breaks

Both analogies are exact for linear lumped mechanics; the difference is bookkeeping, not physics. Bond graphs sidestep the argument by using junctions instead of circuit topology (see [[bond-graph-junctions]]). In organizations nothing is perfectly conserved (work is duplicated or dropped), so even the topology-preserving model leaks.

## Links

- In this set: [[effort-and-flow]], [[bond-graph-junctions]], [[generalized-capacitance]], [[generalized-inertance]], [[second-order-system-across-domains]], [[organization-as-bond-graph]]
- Elsewhere in the notes: [[cross-domain-translation-table]], [[littles-law]], [[conways-law]], [[bottleneck-audit]]
- Not written yet: [[linear-graph-modelling]], [[planar-graph-duality]]

## Sources

- F. A. Firestone, "A New Analogy Between Mechanical and Electrical Systems," *J. Acoust. Soc. Am.* 3, 249-267, 1933. Copy fetched: https://www.physics.umd.edu/courses/Phys410/Anlage_Fall14/Firestone%20Electro-Mechanical%20Analogy%20Paper%20AJP%201.1915605.pdf
- H. M. Trent, "Isomorphisms between oriented linear graphs and lumped physical systems," *J. Acoust. Soc. Am.* 27, 1955 (citation details via the Wikipedia article below; paper not opened).
- Wikipedia, "Mechanical-electrical analogies" (Maxwell 1873, Heaviside 1886, Trent citation, topology preservation): https://en.wikipedia.org/wiki/Trent_analogy
- MIT 2.14 handout, "One-port elements" (through and across variables): https://web.mit.edu/2.14/www/Handouts/OnePorts.pdf

## Atomic thesis

Mapping force to voltage (Maxwell) or to current (Firestone, 1933) gives equally correct equations, but only the force-current mapping keeps the machine's topology, because force is the conserved through variable. Trent's through-across formalism (1955) explains why: when the through quantity obeys a node law, the model graph equals the physical graph. Choose the conserved quantity as your through variable and your diagram will look like the system.
