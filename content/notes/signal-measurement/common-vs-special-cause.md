---
title: "Variation is either the system's own noise or a specific event, and acting on the wrong kind costs money in both directions"
date: 2026-12-26
description: "Shewhart's split of variation into common and special causes, and the two opposite errors managers make with it."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Common vs special cause", "Common cause", "Special cause", "Assignable cause"]
tags: [shewhart, deming, variation, control-charts, decision-errors]
---

## Math / physics anchor

Model a stable process as \( x_t = \mu + \varepsilon_t \), with \( \varepsilon_t \) independent, mean 0, variance \( \sigma^2 \). This is **common-cause** variation: many small, unnamed causes that are always present. A **special cause** (Shewhart's "assignable cause") is a term that shows up at some times and not others: \( x_t = \mu + \delta_t + \varepsilon_t \), where \( \delta_t \neq 0 \) only when something specific happened.

Shewhart (1931) set the decision boundary at three sigma: treat a point beyond \( \mu \pm 3\sigma \) as a signal worth investigating. If the noise were normal, a single point falls outside by chance with probability about 0.0027, roughly 1 in 370. Shewhart's argument was economic, not probabilistic: three sigma was the place where, across many real processes, the cost of hunting false causes and the cost of missing real ones roughly balanced. Wheeler stresses that the limits work for most distribution shapes managers meet, not only the normal.

The two errors are a classic hypothesis-test pair:

| Error | What you do | Statistical name | Cost |
|---|---|---|---|
| Mistake 1 | treat common cause as special | false positive | tampering, blame, churn |
| Mistake 2 | treat special cause as common | false negative | a real problem keeps running |

You cannot drive both to zero. Tighter limits buy fewer misses with more false alarms.

## Organizational translation

Deming's version (Out of the Crisis) is that most variation belongs to the system, so only management, by changing the system, can reduce it. Asking a person to explain a common-cause dip is asking them to invent a story. Deming called the reflex of adjusting after every result **tampering**; the funnel shows it adds variance ([[tampering-doubles-variance]], [[funnel-experiment]]).

Corporate cases:
- **Monthly ops review.** Every metric that went down gets an owner and an action item. If the metrics are stable, roughly half go down every month by symmetry. That is a standing meeting devoted to Mistake 1.
- **Change advisory board after an outage.** One outage produces three new approval steps. If the outage rate was stable before, the steps add delay ([[feedback-delay-oscillation]]) without changing the rate.
- **Mistake 2 in IT:** a slow creep in failed logins or disk latency lives inside "normal fluctuation" until it is an incident. Run rules on a [[control-charts|control chart]] catch drift that single-point limits miss.

My reading: the dividing line is not "big vs small" but "explained by the system's ordinary mechanism vs not". A huge swing can be common cause in a noisy process; a small one can be special in a quiet process.

## Where local businesses bleed money from this

- **Dental office, Mistake 1.** New-patient bookings run 30 to 45 a month (illustrative). A 31 month triggers a new ad agency. The next month is 40, the new agency gets credit, and the office now pays $1,500 a month (illustrative) for regression to the mean ([[regression-to-the-mean]]). *Fix:* chart 12 months first and act only on points outside the limits.
- **HVAC shop, Mistake 2.** Callback rate drifts from 4% to 7% over five months after a supplier change, never with one alarming month. Nobody looks because each month is "within normal". *Fix:* keep the pre-change center line and apply the run rule (eight points in a row on one side). The drift shows up as a run well before any single point breaches a limit, and the supplier change is the obvious candidate cause.

## Where the analogy breaks

A factory process has fixed physics between samples. A business changes underneath you: seasonality, a new hire, a price change. A control chart assumes the system is the same system across the baseline. When it is not, recompute limits per regime, and do not mistake a regime change (a real special cause) for a new normal without naming what changed. People also respond to being charted, which machines do not ([[goodharts-law]]).

## Links

- In this set: [[control-charts]], [[red-bead-experiment]], [[funnel-experiment]], [[regression-to-the-mean]], [[goodharts-law]]
- Elsewhere in the notes: [[tampering-doubles-variance]], [[metrics-observability-goodhart]], [[feedback-delay-oscillation]], [[never-automate-noise]], [[taylor-shannon-moc]]
- Not written yet: [[seasonal-baselines]], [[attribute-charts-for-small-counts]]

## Sources

- Walter A. Shewhart, *Economic Control of Quality of Manufactured Product*, Van Nostrand, 1931.
- W. Edwards Deming, *Out of the Crisis*, MIT Center for Advanced Engineering Study, 1986 (first circulated 1982 as *Quality, Productivity, and Competitive Position*).
- Donald J. Wheeler, *Understanding Variation: The Key to Managing Chaos*, SPC Press, 1993.
- NIST/SEMATECH e-Handbook of Statistical Methods, individuals control charts, https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm
