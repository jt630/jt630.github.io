---
title: "When the system produces the defects, ranking the workers who handle them is ranking a binomial random variable"
date: 2026-12-26
description: "Deming's red bead demonstration, its binomial arithmetic, and why performance rankings built on system-driven outcomes reward luck."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Red bead experiment", "Red beads", "Willing workers"]
tags: [deming, binomial, performance-reviews, variation, incentives]
---

## Math / physics anchor

Deming's setup (as described in Out of the Crisis and his seminars): a box of 4,000 beads, 800 red and 3,200 white, so the red fraction is \( p = 0.2 \). Six "willing workers" each dip a paddle with 50 holes and must deliver white beads; red beads are defects. Inspectors count, a recorder posts the results, the foreman exhorts, praises and threatens. The workers repeat for four "days".

Each dip is (to a good approximation, since 50 is small against 4,000) a binomial draw:

$$
R \sim \text{Bin}(n = 50,\ p = 0.2), \quad E[R] = np = 10, \quad \text{sd}(R) = \sqrt{np(1-p)} = \sqrt{8} \approx 2.83
$$

Three-sigma limits: \( 10 \pm 3 \times 2.83 \), roughly **1.5 to 18.5** red beads. Every result a worker can produce with that paddle lands in that band almost all the time. Exact binomial tail checks (python3): \( P(R \le 4) \approx 0.018 \) and \( P(R \ge 16) \approx 0.031 \). So in 24 dips, seeing a "star" with 4 or fewer and a "problem worker" with 16 or more is unremarkable.

Over a whole four-day run each worker's total is Bin(200, 0.2): mean 40, sd 5.66. A simulation of six such workers (20,000 runs) gives an average gap of about 14 beads between the best and worst total. That gap is what the foreman ranks, praises and fires on. In the version reported on Deming's MAAW summary, daily means ranged from 7.75 to 10.75, all inside the limits.

The only way to change the outcome is to change the system: the supplier's bead mix, the paddle, the procedure. In Deming's framing that is management's job.

## Organizational translation

- **Stack ranking.** If individual output is mostly system-determined (ticket mix, territory, which queue they were assigned), forced ranking sorts people by the luck of the draw. The bottom 10% this year will be about the middle next year ([[regression-to-the-mean]]), and the review process will credit the improvement plan.
- **Merit pay on noisy numbers** teaches people that effort is unrelated to reward, which is true in this setup.
- **Exhortation** ("zero defects!") cannot change \( p \). Deming's point 10 in Out of the Crisis is to eliminate slogans and targets for the workforce for exactly this reason.

My reading: the experiment is a control-theory statement. The workers have no actuator connected to \( p \). Holding them accountable for \( p \) is asking for control through a channel of zero capacity ([[team-channel-capacity]]).

## Where local businesses bleed money from this

- **Landscaping crews, small-business version.** Three crews; complaints per month per crew average 2 (illustrative), Poisson. The owner posts a leaderboard and docks the bonus of whichever crew has the most. With Poisson(2), the chance a given crew has 4 or more in a month is about 14%, so most months somebody looks bad by chance. Crews learn to discourage complaints instead of fixing them. *Fix:* chart total complaints for the company; investigate a crew only when its count is outside its own limits over several months, and look at the jobs (soil, client type, route) before the people.
- **Dental front desk.** Two schedulers, one gets the Monday phone rush. The no-show rate differs because the patient mix differs. *Fix:* compare like with like or chart the office, not the person.

## Where the analogy breaks

Real workers are not interchangeable paddle-dippers; skill differences exist. The experiment shows that you cannot see them in system-dominated output, not that they are zero. If one person sits outside limits consistently, that is a special cause worth a conversation. Also, real people respond to the ranking, which makes the system worse over time ([[goodharts-law]], [[principal-agent-problem]]).

## Links

- In this set: [[common-vs-special-cause]], [[control-charts]], [[regression-to-the-mean]], [[funnel-experiment]], [[soldiering]]
- Elsewhere in the notes: [[tampering-doubles-variance]], [[team-channel-capacity]], [[taylor-shannon-moc]], [[owner-bandwidth]]
- Not written yet: [[attribute-charts-for-small-counts]], [[deming-14-points]]

## Sources

- W. Edwards Deming, *Out of the Crisis*, MIT CAES, 1986.
- W. Edwards Deming, *The New Economics for Industry, Government, Education*, MIT CAES, 1993.
- James R. Martin, summary page on Deming's red bead experiment, MAAW (Management And Accounting Web), https://maaw.info/DemingsRedbeads.htm
