---
title: "Stable subassemblies with hidden insides make complex systems buildable, changeable and survivable under interruption"
date: 2026-12-26
description: "Modularity (Simon's near-decomposability, Parnas's information hiding, Baldwin and Clark's design rules) caps how far a disturbance or a change can spread."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Modularity", "Information hiding", "Near-decomposability", "Tempus and Hora"]
tags: [modularity, simon, parnas, baldwin-clark, hierarchy, information-hiding]
---

## Math / physics anchor

**Simon's watchmakers.** In "The Architecture of Complexity" (1962), two watchmakers build watches of about 1,000 parts. Tempus assembles all 1,000 in one go; an interruption makes the partial assembly fall apart. Hora builds stable subassemblies of 10 parts, ten of those into larger units, and ten of those into the watch: \(100 + 10 + 1 = 111\) subassemblies. Each part added carries an interruption probability \(p = 0.01\).

- Tempus finishes a watch uninterrupted with probability \(0.99^{1000} = 4.32 \times 10^{-5}\), about 43 per million attempts (Simon says about 44).
- Hora finishes a subassembly with probability \(0.99^{10} = 0.904\), "nine out of ten."

Expected part-additions to get \(k\) consecutive successes, when any failure restarts the current assembly, is

$$
E_k = \frac{1 - q^{k}}{p\, q^{k}}, \qquad q = 1 - p
$$

Checked with python3: \(E_{1000} \approx 2.32\) million part-additions for Tempus; \(E_{10} \approx 10.57\), times 111 subassemblies \(\approx 1{,}174\) for Hora. Ratio about 2,000. Simon's own back-of-envelope gives "about four thousand times as long"; the gap comes from his rougher approximation, and either way the order of magnitude is the point.

**Near-decomposability.** Simon's term for systems in which "the interactions among subsystems are weak, but not negligible": within-component links are stronger than between-component links, so each subsystem behaves almost independently in the short run, and only aggregates matter between them in the long run. In matrix terms, a dependency matrix that is nearly block-diagonal.

**Parnas's criterion.** David Parnas, "On the criteria to be used in decomposing systems into modules" (*Communications of the ACM*, 1972), argued against splitting a system by processing steps (the flowchart) and for splitting by **design decisions likely to change**, each hidden inside one module behind an interface. That is information hiding: a change touches one module because only that module knew the decision.

**Baldwin and Clark.** *Design Rules, Vol. 1: The Power of Modularity* (2000) separates visible design rules (architecture, interfaces, tests) from hidden parameters, and shows that modules create options: each can be improved, swapped or dropped independently, through operators such as splitting, substituting, augmenting, excluding, inverting and porting.

## Organizational translation

- **Interruption is the normal condition** of offices and job sites. Work broken into stable, completed chunks survives it; long fragile sequences do not. This is Tempus and Hora with phone calls.
- **Interfaces as design rules.** A clear handoff form (what the next stage needs, nothing more) lets each stage change its inside without renegotiation.
- **Information hiding for processes.** Put each likely-to-change decision (pricing, supplier choice, insurance rules) in one owner's hands, behind one document, so a change does not ripple.
- **Coupling measurement.** MacCormack and colleagues' propagation cost is a way to measure near-decomposability in code ([[conways-law]]).

## Where local businesses bleed money from this

- **The Tempus estimator.** A contractor's estimator builds each bid in one sitting from scratch and loses the thread every time the phone rings. Fix: a library of priced assemblies (bathroom rough-in, deck per square foot) so a bid is a few stable subassemblies plus adjustments.
- **Pricing logic everywhere.** A retail shop's prices live on shelf tags, the POS and the website separately, so a supplier increase means three edits and inevitable mismatches. Fix: one price list as the single owner, with the others fed from it.

## Where the analogy breaks

Simon's arithmetic assumes interruptions are independent and that a stable subassembly loses nothing when set aside; people lose context even on a finished chunk. Modularity has costs: interfaces take design effort, and modular systems can be less efficient than integrated ones where performance depends on tight interaction. Organizations are rarely nearly decomposable by accident, and people do not stay hidden behind interfaces the way code does.

## Links

- In this set: [[conways-law]], [[inverse-conway-maneuver]], [[team-topologies]], [[cognitive-load]], [[galbraith-information-processing]], [[brooks-law]]
- Elsewhere in the notes: [[conway-coupling-normal-accidents]], [[bond-graph-junctions]], [[quote-to-cash]], [[tribal-knowledge-capture]]
- Not written yet: [[design-structure-matrix]]

## Sources

- Herbert A. Simon, "The Architecture of Complexity," *Proceedings of the American Philosophical Society* 106(6), 1962, pp. 467 to 482. https://homes.cs.washington.edu/~ztatlock/599z-17sp/papers/complexity-simon-62.pdf
- David L. Parnas, "On the criteria to be used in decomposing systems into modules," *Communications of the ACM* 15(12), 1972.
- Carliss Y. Baldwin and Kim B. Clark, *Design Rules, Vol. 1: The Power of Modularity*, MIT Press, 2000.
