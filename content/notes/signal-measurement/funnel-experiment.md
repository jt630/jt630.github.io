---
title: "Of Deming's four funnel rules only leaving the process alone keeps variance at its floor; two of the others make it grow without limit"
date: 2026-12-26
description: "All four funnel rules as difference equations, with rule 3 (overcorrect from target) and rule 4 (copy the last result) shown to diverge."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Funnel experiment", "Deming's funnel", "Funnel rules"]
tags: [deming, tampering, random-walk, variance, feedback]
---

## Math / physics anchor

A marble is dropped through a funnel onto a table with a target. Funnel position \( a_t \), landing point \( y_t = a_t + \varepsilon_t \), noise \( \varepsilon_t \) iid with variance \( \sigma^2 \), target \( T = 0 \). The four rules, as Deming stated them in The New Economics (paraphrased in the University of Alberta course page):

| Rule | Adjustment | Resulting dynamics | Variance of \( y_t \) |
|---|---|---|---|
| 1 | leave the funnel on target, \( a_t = 0 \) | \( y_t = \varepsilon_t \) | \( \sigma^2 \) |
| 2 | move from the last position by the last error, \( a_{t+1} = a_t - y_t \) | \( y_{t+1} = \varepsilon_{t+1} - \varepsilon_t \) | \( 2\sigma^2 \) |
| 3 | set relative to the target, opposite the last error, \( a_{t+1} = -y_t \) | \( y_{t+1} = -y_t + \varepsilon_{t+1} \) | grows as \( t\sigma^2 \) |
| 4 | set over the last landing point, \( a_{t+1} = y_t \) | \( y_{t+1} = y_t + \varepsilon_{t+1} \) | grows as \( t\sigma^2 \) |

Rule 2 is covered in detail in [[tampering-doubles-variance]]: it is stable but the sd is \( \sqrt{2} \) times the floor.

**Rule 3** is an AR(1) with coefficient \( -1 \): a unit root that flips sign each step. Unrolling, \( y_t = \sum_k (-1)^{t-k}\varepsilon_k \), so \( \text{Var}(y_t) = t\sigma^2 \). The marble swings from side to side with growing amplitude. The Alberta page's results table shows this: alternating signs, swinging out to about -14 and +16.

**Rule 4** is a pure random walk, \( y_t = \sum_k \varepsilon_k \), also with \( \text{Var}(y_t) = t\sigma^2 \), but it wanders off to one side and stays. Nothing pulls it back to target, because the target never enters the rule.

Simulation check (python3, 4,000 runs of 50 drops, \( \sigma = 1 \)): variance at drop 50 was 1.03, 2.00, 49.0 and 49.7 for rules 1 to 4. The theory says 1, 2, 50, 50.

In control language: rule 1 is open loop, rule 2 is integral control with gain 1 on a plant that needs none, rule 3 is a feedback gain that puts the closed-loop pole on the unit circle at \( -1 \), and rule 4 discards the reference signal entirely. Compare [[damping-ratio]] and [[phase-margin]]: rule 3 is a loop with zero stability margin.

## Organizational translation

**Rule 3: overcorrect against the target.** The decision uses the right reference but reacts to the last single error with full force.
- Inventory: last month ran 20 units short of target, so order 20 extra on top of the standard; next month you are over, so cut. That is the oscillation of the [[beer-distribution-game]] without any delay needed.
- Staffing a help desk off last week's backlog against a target backlog.
- Sales quotas: a rep who missed by 10% gets a quota cut by 10% below the standard, then a hike after a good quarter.

**Rule 4: copy the last result.** The reference disappears and each step anchors on the previous output.
- **Budget = last year's actual.** Every accident in last year's spending becomes permanent and accumulates.
- **Each new hire trained by the last hire.** Every error and shortcut is inherited and added to. After five generations nobody knows the original procedure. This is why [[tribal-knowledge-capture]] needs a written reference, not a chain of shadowing.
- Deming's own examples (via the Alberta page) include the telephone game and on-the-job training.

## Where local businesses bleed money from this

- **Contractor estimates, rule 4.** The estimator prices each job off the last similar job's estimate, not its actual cost. Drift of a few percent a job compounds into bids that are 20% off (illustrative) within a year. *Fix:* rebase every template against job-cost actuals each quarter.
- **Restaurant or retail ordering, rule 3.** The manager orders against "how wrong last week was". *Fix:* order to a fixed par level and change the par only when a [[control-charts|control chart]] of demand shows a shift.

## Where the analogy breaks

Real organizations rarely run a pure rule for long; someone notices the drift and resets, which caps the growth. Some processes really do drift (tool wear, inflation), and then adjustment is correct, but it should be a planned correction for a known cause, not a reaction to the last point. People also add delay to each rule, which makes rule 3 worse ([[feedback-delay-oscillation]]).

## Links

- In this set: [[common-vs-special-cause]], [[control-charts]], [[red-bead-experiment]], [[regression-to-the-mean]]
- Elsewhere in the notes: [[tampering-doubles-variance]], [[feedback-delay-oscillation]], [[damping-ratio]], [[phase-margin]], [[beer-distribution-game]], [[tribal-knowledge-capture]]
- Not written yet: [[zero-based-budgeting]]

## Sources

- W. Edwards Deming, *The New Economics for Industry, Government, Education*, MIT CAES, 1993 (chapter on the funnel).
- W. Edwards Deming, *Out of the Crisis*, MIT CAES, 1986.
- "The Funnel Experiment", ORGA 432 course page, University of Alberta (based on Deming, The New Economics), https://sites.ualberta.ca/~yreshef/orga432/funnel.html
