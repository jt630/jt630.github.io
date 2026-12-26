---
title: "Cross-Domain Translation Table"
date: 2026-12-26
note: reference
tags: [reference, analogies, control-theory, information-theory]
up: "[[taylor-shannon-moc]]"
wikinames: ["Cross-domain translation table", "Translation table"]
---

Each row is an analogy, not an identity. The math tells you which variables to look for and which failure modes to expect; the units do not transfer.

## Core rows

| Concept | Math / physics anchor | Corporate IS and management reality | Lever it suggests |
|---|---|---|---|
| Channel capacity | C = B·log₂(1 + S/N). For rate R > C, error probability cannot be driven to zero by any coding. | The maximum rate at which a team, board or manager can make correct decisions. Past it you get errors and queues, not more output. | Cut demand (pre-approved standard changes), add parallel channels, raise the S/N of what reaches the decider. |
| Latency / phase lag | A pure delay τ adds phase −ωτ with no change in gain. Discrete loop eₜ₊₁ = eₜ − k·eₜ₋d is stable only for 0 < k < 2·sin(π / (2(2d+1))). | Reporting cycles, approval waits, hiring lead time. Decisions are made on stale readings. | Shorten the loop, correct only a fraction of the gap per period, count work already in flight. |
| Impedance mismatch | Reflection coefficient Γ = (Z_L − Z_S)/(Z_L + Z_S); reflected power fraction is \|Γ\|². Maximum power transfer at Z_L = Z_S* (conjugate match). | A handoff between teams with different cadence, batch size or format. The mismatch comes back as rework, clarification loops and queues. | Interface contracts, buffers, matched batch sizes and release cadence. |
| Damping ratio | ẍ + 2ζωₙẋ + ωₙ²x = ωₙ²u. Overshoot = exp(−πζ/√(1−ζ²)) for ζ < 1: 16% at ζ = 0.5, 4.6% at ζ = 0.7. | How hard the organization reacts. ζ ≪ 1: whiplash reorgs and priority swings. ζ ≫ 1: slow, committee-bound response. | Aim near ζ ≈ 0.7: proportionate corrections on a fixed review cadence. |
| Entropy | H(X) = −Σ pᵢ·log₂ pᵢ bits. Eight equally likely request types = 3 bits; a skewed mix carries fewer. | Unpredictability of the incoming work mix; the information needed to route a request correctly. | Classify intake. Route the high-probability cases cheaply and spend expert attention on the tail. |
| Observability | x′ = Ax + Bu, y = Cx. Observable iff rank [C; CA; …; CAⁿ⁻¹] = n. | Whether dashboards plus history can reconstruct the real state: tech debt, key-person risk, customer trust. | Add independent measurements; inspect directly to re-estimate hidden states. |
| Controllability | Controllable iff rank [B, AB, …, Aⁿ⁻¹B] = n. | Whether your levers (budget, headcount, priority, policy) can reach the state you want in the horizon you have. | Find new actuators, or stop setting targets on states no lever reaches. |

## Extended rows (from the effort–flow model)

| Concept | Math / physics anchor | Corporate IS and management reality | Lever it suggests |
|---|---|---|---|
| Effort and flow | Bond-graph pair: power P = e·f (voltage × current, force × velocity). | Effort = pressure or priority applied; flow = work items completed per unit time. | Measure both. Pressure without flow is wasted power. |
| Resistance | e = R·f. Dissipates power as heat. | Friction per item: approval steps, manual handoffs, context switches. | Remove steps that carry no decision-relevant information. |
| Capacitance | q = ∫(f_in − f_out) dt, e = q/C. Stores the integral of net flow. | Backlog. It accumulates the difference between arrivals and completions, and pressure rises with it. | Size buffers on purpose; set WIP limits. |
| Inductance (inertance) | e = L·df/dt. Resists changes in flow, not flow itself. | Throughput inertia: raising a team's output rate takes sustained push (hiring, onboarding ramp). | Expect lag; don't read early non-response as failure. |
| LC resonance | Capacitor + inductor oscillate at ω = 1/√(LC). | Backlog (C) plus throughput inertia (L) produce boom–bust cycles in staffing and delivery. | Add damping (R in the loop): steady hiring rate, capped corrections. |
| Signal-to-noise | Signal variance over noise variance. For a stable process, month-to-month differences have σ·√2 of pure noise. | Whether a monthly metric change means anything beyond common-cause variation. | Control chart before a root-cause meeting. |
| Requisite variety | V(O) ≥ V(D) − V(R), in log units. | Central team or service catalog versus the variety of demand. | Attenuate incoming variety or amplify response variety. |
| Data processing inequality | For X → Y → Z, I(X;Z) ≤ I(X;Y). | Each layer of summarization in a reporting chain can only lose information about the frontline. | Fewer hops; let deciders sample the source. |

## Notes using these rows

- [[team-channel-capacity]] (channel capacity, entropy, data processing inequality)
- [[requisite-variety]] (requisite variety, entropy)
- [[feedback-delay-oscillation]] (phase lag, damping, LC resonance)
- [[tampering-doubles-variance]] (signal-to-noise)
- [[metrics-observability-goodhart]] (observability, controllability)
- [[conway-coupling-normal-accidents]] (impedance mismatch, coupling)
