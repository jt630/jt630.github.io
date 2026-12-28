---
title: "Delay inside a feedback loop turns correction into oscillation; the fix is shorter loops or gentler gain, not harder pushing"
date: 2026-12-26
note: concept
pillar: "System dynamics and feedback delays"
tags: [feedback, delay, damping, bullwhip, forrester, meadows, system-dynamics]
up: "[[taylor-shannon-moc]]"
wikinames: ["Feedback delay", "Delay and oscillation"]
---

## Math / physics anchor

- **Discrete correction with delay:** eₜ₊₁ = eₜ − k·eₜ₋d, where e is the gap to target, k the fraction of the observed gap corrected each period, d the delay in periods between the state and the reading you act on.
  - d = 0: eₜ₊₁ = (1 − k)eₜ. Stable for 0 < k < 2, no oscillation for k ≤ 1.
  - d = 1: characteristic equation z² − z + k = 0. Oscillates once k > 1/4 (complex roots, |z| = √k) and is unstable at k ≥ 1.
  - General result (Levin & May, 1976): stable iff 0 < k < 2·sin(π / (2(2d + 1))). Upper bound on k: 2 at d = 0, 1 at d = 1, 0.618 at d = 2, 0.445 at d = 3.
- **Continuous second-order view:** ẍ + 2ζωₙẋ + ωₙ²x = ωₙ²u. For ζ < 1, overshoot = exp(−πζ/√(1 − ζ²)): 16% at ζ = 0.5, 4.6% at ζ = 0.7. A pure delay e^(−sτ) adds phase lag ωτ with no change in gain, eating phase margin until the loop rings or goes unstable.

{{< delayloop k="0.4" d="1" >}}

Set d = 1 and raise k: past 0.25 the gap overshoots (visible by about 0.4), and from 1 up it never settles. Each extra period of delay pulls the safe gain down further.

## Organizational translation

- **Forrester (1961), *Industrial Dynamics*:** small changes in retail demand produced large swings in factory orders because each stage ordered against delayed, amplified signals. This is the bullwhip effect.
- **Sterman (1989), Beer Distribution Game:** players systematically ignore the supply line, meaning orders placed but not yet received. They keep ordering until the pipeline lands, then overshoot. The cause is the structure plus a predictable misperception, not incompetence.
- **Meadows (1999):** delays relative to the rate of system change are one of her twelve leverage points (number 9).
- **Corporate IS cases:**
  - Hiring against backlog. Requisition to productive engineer is often two quarters. If you act on a one-quarter-old backlog (d = 1) and correct more than a quarter of the gap per quarter, the model predicts oscillation: over-hire, freeze, layoffs, rehire.
  - Cloud and license spend. A monthly cost report drives cuts that land after the next report is already compiled. Cut-everything months alternate with emergency scale-ups.
  - Quarterly planning correcting weekly drift: the correction arrives after the drift has already changed sign.
- **Levers, in order of effect:** shorten d (more frequent measurement, leading indicators); lower k (correct a fraction of the gap per period); count the supply line (work, hires and orders already in flight); use feed-forward from the disturbance itself instead of waiting for the error.
- **Caveat:** the formulas assume a linear loop with a fixed delay. Real delays vary and real responses saturate; the qualitative result (more delay forces gentler gain) survives both.

## Where local businesses bleed money from this

- **Books closed six weeks late drive boom and bust in leads.** A contractor's bookkeeper closes the month about three weeks after it ends, so the owner sees a cash squeeze roughly six weeks after it starts (d ≈ 1.5 months). The owner cuts advertising hard. Leads dry up two months later, right as cash recovers, so the owner spends heavily again. That is the delayed loop with too much gain, and the lead flow oscillates.
  - *Fix:* shorten d with a weekly cash and receivables snapshot, and cap how much the ad budget can change in one month.
- **Seasonal hiring against last month's backlog.** A landscaping or HVAC company hires when the backlog peaks. A new tech takes six to eight weeks to be productive, so they arrive as the season turns, and the fall is overstaffed.
  - *Fix:* hire on leading signals (booked jobs, the quote pipeline, the forecast), count trainees already in the pipeline as capacity, and add people in smaller steps.
- **Reordering without counting what's on order.** A specialty retailer reorders when the shelf looks low and forgets the order placed last week. Both arrive and cash sits in stock.
  - *Fix:* reorder point = expected demand over the supplier's lead time + safety stock, and always subtract what is already on order.

Numbers here are illustrative, not measured.

## Suggested cross-links

- In this set: [[tampering-doubles-variance]], [[metrics-observability-goodhart]], [[team-channel-capacity]], [[cross-domain-translation-table]]
- Nodes to build next: [[bullwhip-effect]], [[beer-distribution-game]], [[stocks-and-flows]], [[leverage-points]], [[phase-margin]], [[supply-line]], [[feed-forward-control]]
