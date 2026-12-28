---
title: "An extreme result is partly luck, so the next result drifts back toward average no matter what you did in between"
date: 2026-12-26
description: "Regression to the mean, its one-line formula for standardized scores, and how it makes punishment look effective and praise look harmful."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Regression to the mean", "Regression toward mediocrity", "Galton regression"]
tags: [galton, kahneman, statistics, performance-reviews, causal-inference]
---

## Math / physics anchor

Francis Galton noticed in the 1880s that children of very tall parents were, on average, tall but less extreme than their parents ("regression towards mediocrity"). The general statement: if \( X \) and \( Y \) are standardized (mean 0, sd 1) with correlation \( \rho \), and the relationship is linear (exactly so for a bivariate normal),

$$
E[\,Y \mid X = x\,] = \rho\, x
$$

With \( \lvert \rho \rvert < 1 \), the predicted follow-up is always closer to the mean than the first observation. Nothing causal is required; it falls out of \( Y \) sharing only part of what made \( X \) extreme.

Worked number: two quarters of store performance with \( \rho = 0.5 \). A store at \( x = 2 \) (two sd above average) is expected at \( 1.0 \) next quarter. Selecting the bottom 10% of stores, their average is about \( -1.75 \) sd in quarter one and about \( -0.88 \) sd in quarter two, half the gap closed with no intervention at all. (Exact: \( E[X \mid X < z_{0.1}] = -\phi(1.2816)/0.1 \approx -1.755 \); simulated with python3 on 200,000 pairs.)

My reading: think of each observation as signal plus noise, \( X = S + N_1 \), \( Y = S + N_2 \). Selecting on extreme \( X \) selects for extreme \( N_1 \) as well, and \( N_2 \) does not follow. This is the same mechanism as the "regressional" variant of [[goodharts-law]].

## Organizational translation

Kahneman (Thinking, Fast and Slow) tells of teaching Israeli Air Force flight instructors that rewarding good performance works better than punishing mistakes. A senior instructor objected: cadets he praised after an excellent maneuver usually did worse next time, and cadets he screamed at after a bad one usually did better. Kahneman's point was that the instructor was watching regression to the mean: an unusually good or bad run is followed by a more ordinary one regardless of what the instructor said. Because we tend to praise after peaks and punish after troughs, the world appears to reward punishment.

The same illusion in corporate settings:
- **Performance improvement plans** are opened after a bad review period. Most people "improve", and the PIP gets the credit.
- **Turnaround teams** sent to the worst-performing site report success.
- **The incident review** after the worst month of outages is followed by a better month.
- **Top performer awards** followed by a "sophomore slump", blamed on complacency.

The defense is a comparison group: what did similar units, which got no intervention, do over the same period? Without one, before-and-after on a selected extreme proves nothing. Campbell made the same warning about programs that enroll only the lowest pretest scorers ([[campbells-law]]).

## Where local businesses bleed money from this

- **Multi-location retail or franchise, "worst store" intervention.** The owner sends the best manager to fix the lowest-revenue store each quarter. Revenue rises the next quarter, the manager gets a bonus, and the owner concludes the playbook works. Part or all of that rise would have happened anyway. *Fix:* chart every store ([[control-charts]]) and intervene only on a store outside its own limits; compare against the other stores' change over the same quarter.
- **HVAC owner coaching techs.** The tech with the worst month of callbacks gets a ride-along and a lecture, and improves. The tech with the best month gets a public shout-out and slips. The owner stops praising. *Fix:* use 6 to 12 months per tech before reacting ([[red-bead-experiment]]).

## Where the analogy breaks

Regression to the mean does not mean interventions never work. It means a before-and-after comparison on a group chosen for being extreme cannot tell you. Also, if \( \rho \) is near 1 (a skill-dominated measure, measured precisely), regression is small and extremes are informative. Estimating \( \rho \) for your own metric (the correlation of this period with the next) tells you how much of a ranking is signal.

## Links

- In this set: [[red-bead-experiment]], [[common-vs-special-cause]], [[control-charts]], [[goodharts-law]], [[campbells-law]]
- Elsewhere in the notes: [[tampering-doubles-variance]], [[metrics-observability-goodhart]], [[state-estimation]]
- Not written yet: [[comparison-groups-for-small-business]], [[shrinkage-estimators]]

## Sources

- Francis Galton, "Regression towards mediocrity in hereditary stature", *Journal of the Anthropological Institute of Great Britain and Ireland*, 1886.
- Daniel Kahneman, *Thinking, Fast and Slow*, Farrar, Straus and Giroux, 2011 (chapter on regression to the mean; story paraphrased).
- Donald T. Campbell, "Assessing the Impact of Planned Social Change", reprinted in *Journal of MultiDisciplinary Evaluation* 7(15), 2011, https://jmde.com/index.php/jmde_1/article/download/297/292/988
