---
title: "The simplest optimal regulator is a function of the system's state, which is narrower and more useful than 'every regulator is a model'"
date: 2026-12-26
description: "Conant and Ashby proved that among regulators that minimize outcome entropy, the simplest picks its action as a deterministic function of the system state; the slogan overstates this, and the internal model principle is the sharper engineering version."
note: concept
up: "[[control-cybernetics-moc]]"
wikinames: ["Good regulator theorem", "Conant-Ashby theorem", "Internal model principle"]
tags: [good-regulator, conant, ashby, internal-model, cybernetics, control]
---

## Math / physics anchor

**Setup (Conant and Ashby, 1970).** A system takes states \(s \in S\) with some probability distribution. A regulator picks a response \(r \in R\). The outcome is \(z = \psi(s, r)\). "Good" means the regulator minimizes the Shannon entropy \(H(Z)\) of outcomes: it holds results as steady as possible.

**What is proved.** Among all regulators that achieve the minimum \(H(Z)\), the simplest one (no needless randomness in its choices) is a mapping \(h: S \to R\), so \(r = h(s)\). Conant and Ashby read that mapping as "the regulator is a model of the system." The mapping is a homomorphism, not an isomorphism: many system states may map to one response, so the model can be coarse.

**What is not proved.** It does not show that every good regulator is a model, only that the simplest optimal one is. A regulator that adds random choices between equally good responses is still optimal and is not a clean mapping. Virgo, Biehl, Baltieri and Capucci (2025) note the paper does not strictly reach its own title and that extensions need strong assumptions. The theorem also says nothing about how a regulator acquires its model.

**Worked number (illustrative).** Four equally likely system states, so \(H(S) = 2\) bits, and outcomes depend on matching the response to the state.

- Regulator ignores the state (constant response): \(H(Z) = 2\) bits. Nothing is regulated.
- Regulator sees only which half the state is in (a 2-class model): \(H(Z) = 1\) bit.
- Regulator's response is a full function of the state: \(H(Z) = 0\).

The quality of regulation is bounded by how finely the regulator's internal mapping partitions the system's states.

**The control-theory cousin.** Francis and Wonham (1976) proved the internal model principle for linear systems: a feedback controller that tracks a reference or rejects a disturbance, and keeps doing so when plant parameters drift slightly (structural stability), must contain a model of the process that generates that reference or disturbance. An integrator in a PI controller is the internal model of a constant disturbance; rejecting a 60 Hz hum needs an oscillator at 60 Hz inside the loop. Wonham's own informal summary: a good controller incorporates a model of the dynamics that generate the signals it is meant to track.

## Organizational translation

- **Change advisory boards.** A board that sees a change ticket and a risk score, but not the dependency map, has a coarse partition of system states. It can only approve or deny by category. Its outcome variance is set by that coarseness, not by diligence.
- **Seasonal IT load.** Month-end close, open enrollment and fiscal-year rollover are periodic disturbances. The internal model principle says a team that rejects them reliably carries a model of the calendar (pre-scaled capacity, change freezes), not just faster reactions.
- **Dashboards as models.** My reading: a dashboard is the regulator's \(h\). If two operationally different states produce the same dashboard reading, the regulator must give them the same response, so one of them is mishandled. See [[metrics-observability-goodhart]] and [[kalman-observability]].

## Where local businesses bleed money from this

- **The office manager who knows every insurer's quirks.** A dental office's claim acceptance rate depends on one person's mental map of payer rules. When that person leaves, \(h\) collapses to a constant response ("submit and hope"). Fix: write the payer-rule map down as a table keyed by payer and procedure code.
- **HVAC tech dispatch by "next available."** The dispatcher ignores job type, so a heat pump specialist lands on a boiler job. Fix: tag jobs and techs by system type so dispatch is a function of the job's state.

## Where the analogy breaks

The theorem works with finite state sets, a fixed outcome function and entropy as the only criterion. Organizations face shifting state sets, care about the cost of regulation, and often accept some outcome variance to save effort. My reading: use it as a design heuristic (the regulator's distinctions bound its performance), not as a proof that more modeling is always better.

## Links

- In this set: [[viable-system-model]], [[attenuators-and-amplifiers]], [[state-estimation]], [[feed-forward-control]], [[kalman-observability]]
- Elsewhere in the notes: [[requisite-variety]], [[metrics-observability-goodhart]], [[cross-domain-translation-table]], [[tribal-knowledge-capture]]
- Not written yet: [[model-fidelity-cost]]

## Sources

- Roger C. Conant and W. Ross Ashby, "Every good regulator of a system must be a model of that system," *International Journal of Systems Science* 1(2): 89-97, 1970.
- B. A. Francis and W. M. Wonham, "The internal model principle of control theory," *Automatica* 12(5): 457-465, 1976. Metadata checked at https://api.crossref.org/works/10.1016%2F0005-1098%2876%2990006-6
- W. M. Wonham, "The Internal Model Principle of Control Theory" (notes), 2018, https://www.control.utoronto.ca/people/profs/wonham/W.M.Wonham_IMP_20180617.pdf
- Nathaniel Virgo, Martin Biehl, Manuel Baltieri and Matteo Capucci, "A 'Good Regulator Theorem' for Embodied Agents," arXiv:2508.06326, 2025, https://arxiv.org/html/2508.06326v2
- Wikipedia, "Good regulator theorem," https://en.wikipedia.org/wiki/Good_regulator_theorem
