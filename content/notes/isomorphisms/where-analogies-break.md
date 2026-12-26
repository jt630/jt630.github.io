---
title: "Cross-medium analogies fail exactly where an element is missing, a product is not power, or a law is not a function"
date: 2026-12-26
description: "Thermal has no inertance, heat flow is not a power flow, dry friction and hysteresis are not functions, and reluctance stores rather than dissipates: each break has a precise mathematical cause."
note: concept
up: "[[isomorphisms-moc]]"
wikinames: ["Where analogies break", "Limits of analogy"]
tags: [bond-graphs, isomorphisms, nonlinear, thermodynamics, limits]
---

## Math / physics anchor

**Universal skeleton.** The analogy holds when each domain has the same element set (source, R, C, I, TF, GY), the effort-flow product is power, and each constitutive law is a single-valued function. Every failure below violates one of those three conditions.

**1. Thermal has no inertance.** No known mechanism stores heat as a function of heat-flow rate, so the pseudo-bond-graph thermal domain has only R and C. A lumped thermal network obeys \(C\dot T = -G T + u\), with \(C\) diagonal positive and \(G\) a symmetric positive semidefinite conductance Laplacian (plus ground conductances). Then \(C^{-1}G\) is similar to \(C^{-1/2} G\, C^{-1/2}\), which is symmetric, so every eigenvalue is real and nonnegative: every mode is a decaying exponential, and no RC thermal network can oscillate. (A random 5-node network in numpy gives five real eigenvalues, as it must.) The continuum version, \(\partial_t T = \alpha \nabla^2 T\), is parabolic: first-order in time, infinite propagation speed, no waves. Thermal oscillation needs coupling to something with inertia or delay: a thermostat loop with lag, convection, or the hyperbolic Cattaneo-Vernotte correction that matters only at extremely short timescales.

**2. Heat flow is not a power flow.** \(\dot Q\) is already in watts, so \(\Delta T \cdot \dot Q\) has units K·W. The true power pair is temperature and entropy flow, \(\dot Q = T\dot S\). In that frame a thermal "resistor" conserves \(\dot Q\) but not \(\dot S\): heat passing from \(T_1\) to \(T_2 < T_1\) leaves with entropy flow \(\dot Q/T_2 > \dot Q/T_1\), producing entropy at rate \(\dot Q(1/T_2 - 1/T_1) \ge 0\). It is a two-port that generates entropy, not a one-port that burns power, and thermal capacitance becomes nonlinear (\(dS = m c_p\,dT/T\)).

**3. Dry friction is set-valued.** Coulomb friction is \(F \in -\mu N\,\mathrm{Sgn}(v)\), where \(\mathrm{Sgn}(0) = [-1, 1]\). At zero velocity the force is any value up to \(\mu N\): a relation, not a function \(e = \Phi_R(f)\). The model becomes a differential inclusion (Filippov). With static friction above kinetic, the falling force-velocity slope acts as negative resistance and produces stick-slip limit cycles, which no linear R can.

**4. Compressibility and phase change.** Oil is often treated as incompressible, but a trapped volume has capacitance \(C = V/\beta\) with bulk modulus \(\beta\) (about 2.2 GPa for water); a few percent of entrained air collapses \(\beta\) and multiplies \(C\). Below vapor pressure the fluid cavitates and the column separates: \(C\) jumps discontinuously. In thermal systems, latent heat puts a near-delta spike into \(c_p(T)\) at the transition, so effective C is not a constant.

**5. Saturation and hysteresis.** An iron-core inductor has \(\lambda = \Phi(i)\) with incremental inductance \(d\lambda/di\) collapsing at saturation; that is nonlinear but still a valid I-element. Hysteresis is worse: \(\lambda\) depends on history, so the law is not a function at all, and each cycle loses energy \(\oint i\,d\lambda\) (the loop area). It is storage and dissipation tangled together, neither I nor R.

**6. Magnetic circuits.** Magnetomotive force \(\mathcal F = N i\), flux \(\Phi\), reluctance \(\mathcal R = l/(\mu A)\): \(\mathcal F = \mathcal R \Phi\) looks like Ohm's law, but \(\mathcal F \cdot \Phi\) has units A·Wb = J, energy, not power. The power pair is \(\mathcal F\) and \(\dot\Phi\), so reluctance is a C-element storing \(\tfrac12 \mathcal R \Phi^2\), and the winding is a gyrator (\(\mathcal F = N i\), \(v = N\dot\Phi\)). Worked: an iron path \(l = 0.2\) m, \(A = 1\) cm², \(\mu_r = 2000\) gives \(\mathcal R = 7.96\times10^5\) A/Wb; 100 turns at 1 A gives \(\Phi = 1.26\times10^{-4}\) Wb and 6.3 mJ stored, equal to \(\tfrac12 L i^2\) with \(L = N^2/\mathcal R = 12.6\) mH.

## Organizational translation

My reading: if the analogy breaks inside physics at these six seams, it breaks harder across the physics-to-organization gap. Organizations add three failures physics never has: elements that change their own parameters (people learn, tire, quit), no conserved power, and elements that inject information rather than only transmit energy. [[organization-as-bond-graph]] tries to mark which mappings survive. The ones that do usually rest on a conservation law (items in a queue, see [[littles-law]]), not on an analogy of constitutive laws.

## Where local businesses bleed money from this

- **Stiction in sales follow-up.** Illustrative: a contractor's open quotes sit at zero motion until the customer is nudged hard, then move all at once. A linear "more calls, more closes" model misreads this. Fix: a scheduled 2-day and 7-day follow-up that breaks the static threshold early.
- **Phase change in a dental schedule.** Above about 90% chair utilization the schedule stops absorbing surprises and every late patient cascades. Fix: hold one unbooked slot per half day (see [[kingman-formula]]).

## Where the analogy breaks

This note is the analogy-breaks section for the whole set. The general rule: check the element set, check that \(e \cdot f\) is power, and check that each law is single-valued before trusting a mapping.

## Links

- In this set: [[effort-and-flow]], [[generalized-resistance]], [[generalized-capacitance]], [[generalized-inertance]], [[transformers-and-gyrators]], [[organization-as-bond-graph]]
- Elsewhere in the notes: [[cross-domain-translation-table]], [[feedback-delay-oscillation]], [[kingman-formula]], [[littles-law]], [[never-automate-noise]]
- Not written yet: [[stick-slip-friction]], [[entropy-bond-graphs]]

## Sources

- MIT 2.14 handout, "One-port elements" (no thermal T-type element; thermal product is not power; thermal resistance dissipates no power): https://web.mit.edu/2.14/www/Handouts/OnePorts.pdf
- Dean Karnopp, Donald L. Margolis, Ronald C. Rosenberg, *System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems*, 5th ed., Wiley, 2012.
- Henry M. Paynter, *Analysis and Design of Engineering Systems*, MIT Press, 1961.

## Atomic thesis

An analogy between media holds only when both have the same element set, the effort-flow product is power, and the laws are single-valued functions. Thermal lacks inertance (so RC networks have only real eigenvalues and cannot ring), heat flow is not power, and friction, hysteresis and phase change are not functions. Reluctance looks like resistance but stores energy, a reminder that matching equations is not matching physics.
