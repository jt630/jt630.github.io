---
title: "Adjusting a stable process after each result increases its variance; most corrections to common-cause noise are tampering"
date: 2026-12-26
note: concept
pillar: "Statistical signal vs. noise"
tags: [deming, shewhart, control-charts, variation, signal-to-noise]
up: "[[taylor-shannon-moc]]"
wikinames: ["Tampering", "Signal vs noise"]
---

## Math / physics anchor

- **Stable process:** yₜ = aₜ + εₜ, where aₜ is the setting and εₜ is independent noise with mean 0 and variance σ². Target T.
- **Deming's funnel, rule 1 (leave it alone):** aₜ = T. Then Var(y) = σ².
- **Rule 2 (compensate for the last error):** aₜ₊₁ = aₜ − (yₜ − T). Substituting gives yₜ₊₁ − T = εₜ₊₁ − εₜ, so Var(y) = 2σ². The spread grows by a factor of √2 ≈ 1.41.
- **Rule 4 (set to the last result):** aₜ₊₁ = yₜ. Now y is a random walk and its variance grows linearly with t. Nothing pulls it back.
- **Shewhart individuals chart:** limits at x̄ ± 3σ̂, with σ̂ = (average moving range)/1.128. Points inside the limits with no non-random patterns are common cause: a property of the system. A point outside is special cause: investigate that instance.
- **Signal-to-noise of a single change:** the difference of two independent readings from a stable process has standard deviation σ·√2. A month-over-month move is noise unless it is large relative to that.

## Organizational translation

- **Shewhart and Deming:** common-cause variation belongs to the system and only a change to the system reduces it. Treating it as special cause (explaining, blaming, adjusting each instance) is tampering. Deming estimated that about 94% of problems belong to the system, which is management's responsibility, and about 6% to special causes.
- **Taylor contrast:** Taylor attributed output variance largely to the worker ("soldiering") and responded with tighter individual standards. Deming's red bead experiment shows the opposite case: workers ranked, praised and fired on output that is entirely produced by a random process they cannot influence.
- **Corporate IS case:** a service desk's monthly first-response SLA averages 91% with σ̂ = 2.5 points, so the limits are about 83.5% to 98.5%. A drop from 93% to 88% sits inside the limits. A root-cause meeting, a new escalation rule or a staffing change on that evidence alone is rule 2: it adds variance.
- **Where reaction is right:** a point outside the limits, a run of eight or more on one side of the mean, or a sustained trend. Those carry signal.
- **Practical rule:** chart a metric before anyone presents an explanation for its latest movement. Many monthly narratives are stories fitted to noise.

## Where local businesses bleed money from this

- **A new rule every Monday after a bad review week.** A shop gets about five Google reviews a week. If single ratings vary by about one star, the weekly average has a standard deviation of about 0.45 stars (1/√5), and the week-to-week difference about 0.63. A drop from 4.8 to 4.2 is less than one standard deviation of pure noise. An owner who changes the process each time is running funnel rule 2: techs whipsaw between rules and the service gets less consistent.
  - *Fix:* chart the monthly average over a year and change the process only on a point outside the limits or a sustained run.
- **Ranking techs on a month of callbacks.** If callbacks average two per tech per month and follow a Poisson count, a tech with no real problem has about a 32% chance of three or more in a given month. Calling that tech in, or praising the one with zero, is the red bead experiment with real people. Good techs quit over it.
  - *Fix:* use a c-chart per tech over 6 to 12 months, and look at the jobs themselves before talking to anyone.

Numbers here are illustrative, not measured.

## Suggested cross-links

- In this set: [[metrics-observability-goodhart]], [[feedback-delay-oscillation]], [[cross-domain-translation-table]]
- Nodes to build next: [[control-charts]], [[common-vs-special-cause]], [[funnel-experiment]], [[red-bead-experiment]], [[regression-to-the-mean]], [[soldiering]]
