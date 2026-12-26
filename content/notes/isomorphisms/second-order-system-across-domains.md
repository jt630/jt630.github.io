---
title: "One inertia, one compliance and one resistance give the same second-order ODE in every medium"
date: 2026-12-26
description: "Series RLC, mass-spring-damper, hydraulic line with accumulator, Helmholtz resonator and torsional pendulum are one equation with different units, so natural frequency and damping ratio carry over."
note: concept
up: "[[isomorphisms-moc]]"
wikinames: ["Second-order system across domains", "Universal oscillator"]
tags: [bond-graphs, isomorphisms, odes, vibration, damping]
---

## Math / physics anchor

**Universal skeleton.** Put an I-element, a C-element and an R-element on one 1-junction (shared flow) with an effort source \(e_s(t)\). Efforts sum: \(I\dot f + R f + q/C = e_s\), and since \(f = \dot q\),

$$
I\,\ddot q + R\,\dot q + \frac{1}{C}\,q = e_s(t), \qquad
\omega_n = \frac{1}{\sqrt{IC}}, \qquad \zeta = \frac{R}{2}\sqrt{\frac{C}{I}} .
$$

Dividing through gives the normalized form \(\ddot q + 2\zeta\omega_n\dot q + \omega_n^2 q = \omega_n^2 C\,e_s\). Everything about step response, overshoot and resonance peak then follows from \(\zeta\) alone and is already worked out in [[damping-ratio]]; this note only supplies the per-domain dictionary. The bond graph and state matrix are in [[bond-graph-junctions]].

| System | \(q\) | \(I\) | \(R\) | \(C\) | \(\omega_n\) | \(\zeta\) |
|---|---|---|---|---|---|---|
| Series RLC | charge | \(L\) | \(R\) | \(C\) | \(1/\sqrt{LC}\) | \(\frac{R}{2}\sqrt{C/L}\) |
| Mass-spring-damper | position | \(m\) | \(c\) | \(1/k\) | \(\sqrt{k/m}\) | \(c/(2\sqrt{km})\) |
| Torsional pendulum | angle | \(J\) | \(b\) | \(1/\kappa\) | \(\sqrt{\kappa/J}\) | \(b/(2\sqrt{\kappa J})\) |
| Hydraulic line into accumulator | volume | \(\rho L/A\) | line resistance \(R_h\) | accumulator \(C_h\) | \(1/\sqrt{I_h C_h}\) | \(\frac{R_h}{2}\sqrt{C_h/I_h}\) |
| Helmholtz resonator | volume through neck | \(\rho L_{\text{eff}}/A\) | radiation + viscous \(R_a\) | \(V/(\rho c^2)\) | \(c\sqrt{A/(V L_{\text{eff}})}\) | \(\frac{R_a}{2}\sqrt{C_a/M_a}\) |

The Helmholtz row reduces cleanly: \(\omega_n^2 = \frac{1}{M_a C_a} = \frac{A}{\rho L_{\text{eff}}}\cdot\frac{\rho c^2}{V} = \frac{c^2 A}{V L_{\text{eff}}}\), so \(f = \frac{c}{2\pi}\sqrt{\frac{A}{V L_{\text{eff}}}}\), and the density cancels.

**Worked numbers (python3).**

1. *Electrical.* \(L = 10\) mH, \(C = 1\) µF, \(R = 50\) Ω: \(\omega_n = 10^4\) rad/s (1592 Hz), \(\zeta = 25\sqrt{10^{-6}/10^{-2}} = 0.25\).
2. *Mechanical (quarter-car, illustrative).* \(m = 400\) kg, \(k = 20\) kN/m, \(c = 1.5\) kN·s/m: \(\omega_n = 7.07\) rad/s (1.13 Hz), \(\zeta = 1500/(2\sqrt{8\times10^6}) = 0.265\).

Two systems 1400 times apart in frequency have nearly the same \(\zeta\), so their normalized step responses are almost indistinguishable: about 44% overshoot at \(\zeta = 0.25\), per the formula in [[damping-ratio]].

3. *Hydraulic.* The water line from [[generalized-inertance]] (\(I = 3.18\times10^7\) kg/m⁴) feeding a 1 L accumulator at 50 bar (\(C = 2\times10^{-10}\) m³/Pa isothermal): \(\omega_n = 12.5\) rad/s (2.0 Hz). With only laminar wall friction (\(R = 8\mu L/(\pi r^4) = 2.5\times10^6\) Pa·s/m³) the small-signal \(\zeta \approx 0.003\): hydraulic lines ring, which is why pressure gauges get snubbers.
4. *Acoustic (illustrative).* A 750 mL bottle, neck radius 9.5 mm, length 7 cm, assumed end correction \(1.5r\) (so \(L_{\text{eff}} = 8.4\) cm): \(f = 116\) Hz.
5. *Torsional (illustrative).* \(J = 0.01\) kg·m², \(\kappa = 0.5\) N·m/rad, \(b = 0.002\) N·m·s: \(\omega_n = 7.07\) rad/s, \(\zeta = 0.014\).

## Organizational translation

The [[cross-domain-translation-table]] row "LC resonance" says backlog (C) plus throughput inertia (I) produce boom-bust cycles. This note adds the quantitative half: the cycle period scales as \(2\pi\sqrt{IC}\), and the only element that kills ringing is R in the loop, with \(\zeta\) rising as \(R\sqrt{C/I}\). My reading: bigger buffers (C) slow the cycle; more inertia (I, long hiring lead times) slows it too and reduces damping; proportionate corrections (R) are the damping. [[feedback-delay-oscillation]] covers the case where delay, not inertia, is the second storage.

## Where local businesses bleed money from this

- **Hire-fire cycle at a landscaping company.** Illustrative: backlog builds in spring, owner hires (6-week ramp, the I), backlog drains in July, owner lays off, backlog rebuilds. Period around a season, very low damping. Fix: steady hiring rate plus a seasonal temp pool, which is adding R.
- **Retail reorder ringing.** Reordering when shelves look empty, with two-week lead time, overshoots every cycle. Fix: order to a forecast with partial correction (see [[bullwhip-effect]]).

## Where the analogy breaks

The ODE is exact only for linear, lumped elements. Real hydraulic lines are distributed (wave equation, many modes), the Helmholtz end correction is approximate, dampers saturate, and dry friction is not a linear R (see [[where-analogies-break]]). Organizational "oscillators" have time-varying parameters, so \(\omega_n\) and \(\zeta\) are qualitative there.

## Links

- In this set: [[generalized-resistance]], [[generalized-capacitance]], [[generalized-inertance]], [[bond-graph-junctions]], [[where-analogies-break]], [[mobility-vs-impedance-analogy]]
- Elsewhere in the notes: [[damping-ratio]], [[feedback-delay-oscillation]], [[bullwhip-effect]], [[phase-margin]], [[cross-domain-translation-table]]
- Not written yet: [[transmission-line-models]]

## Sources

- Dean Karnopp, Donald L. Margolis, Ronald C. Rosenberg, *System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems*, 5th ed., Wiley, 2012.
- Henry M. Paynter, *Analysis and Design of Engineering Systems*, MIT Press, 1961.
- MIT 2.14 handout, "One-port elements" (fluid inertance and capacitance): https://web.mit.edu/2.14/www/Handouts/OnePorts.pdf

## Atomic thesis

Any single I, C and R sharing one flow obey \(I\ddot q + R\dot q + q/C = e_s\), so \(\omega_n = 1/\sqrt{IC}\) and \(\zeta = \frac R2\sqrt{C/I}\) in every medium. An RLC filter and a car suspension with the same \(\zeta\) have the same normalized step response. Learn the damping ratio once and you can read a bottle, a hydraulic line or a staffing cycle.
