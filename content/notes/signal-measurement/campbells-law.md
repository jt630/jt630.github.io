---
title: "The more a quantitative indicator drives decisions, the more it corrupts both itself and the process it was meant to watch"
date: 2026-12-26
description: "Donald Campbell's law of indicator corruption: pressure distorts the number and the underlying work, with his own police and testing examples."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Campbell's law", "Indicator corruption"]
tags: [campbell, evaluation, metrics, incentives, goodhart]
---

## Math / physics anchor

Donald T. Campbell's statement, from "Assessing the Impact of Planned Social Change" (presented 1974, circulated as a Dartmouth occasional paper in 1976, published in *Evaluation and Program Planning* 2(1), 1979):

> "The more any quantitative social indicator is used for social decisionmaking, the more subject it will be to corruption pressures and the more apt it will be to distort and corrupt the social processes it is intended to monitor."

Two separate claims sit in that sentence, and it helps to write them as two channels.

1. **Indicator corruption**: the measurement changes while the underlying state does not. Observed \( y = Cx + b(\text{pressure}) \), a bias term that grows with the stakes.
2. **Process corruption**: the state itself changes in a bad direction, because effort is redirected to whatever moves \( y \). Now \( x \) moves, but along a direction the decision-maker did not want.

Goodhart's wording ([[goodharts-law]]) covers the first: the regularity between the measure and the goal collapses. Campbell adds the second, which is the more expensive one. My reading: indicator corruption costs you knowledge; process corruption costs you the operation.

A rough sense of scale (illustrative, not from Campbell): if a clearance-rate target can be hit either by solving 10% more cases or by not recording 10% of complaints, and the second costs a fraction of the effort, a rational unit under pressure chooses mostly the second. The indicator then reports improvement while the real clearance rate is flat or falling.

## Organizational translation

Campbell's own examples, from the reprinted paper:
- **Police clearance rates.** Citing Skolnick, he describes pressure on clearance rates producing "both corruption of the indicator itself and a corruption of the criminal justice administered": complaints went unrecorded or were recorded only once solved, and plea bargains rewarded burglars for confessing to extra unsolved burglaries, some they likely did not commit.
- **Crime rates** under a political crackdown, which he says were mainly changed by under-recording and downgrading offenses.
- **Achievement tests**, which he calls "highly corruptible indicators": when scores become the goal of teaching, they stop measuring education and distort it. In a Texarkana performance-contracting program, contractors paid on score gains reportedly taught answers to the test items.

Corporate IS equivalents:
- **SLA compliance** reported by the team that owns the SLA: tickets get re-categorized to stop the clock (indicator), and hard tickets get deprioritized because they risk breaching (process).
- **Vulnerability counts** as a security KPI: findings are suppressed or rated down (indicator), and scanning scope shrinks (process).
- **Audit checklists**: controls are documented to pass audit rather than operated to reduce risk.

Campbell's remedies were not "measure less". He argued for several independent indicators, for qualitative evidence alongside quantitative (he called quantitative results suspect when they conflict with qualitative ones until the gap is understood), and for keeping the measured parties from controlling their own measurement.

## Where local businesses bleed money from this

- **Contractor, jobs-completed-on-time bonus.** Project managers mark jobs complete before the punch list is done (indicator), and crews skip finish work to close jobs (process). Warranty calls rise three months later. *Fix:* "complete" means the customer signed off in the job app, and pair it with warranty calls per job ([[paired-metrics]]).
- **Retail, shrink target per store.** Managers stop logging damaged goods, then start refusing returns. *Fix:* inventory counts done by someone outside the store, on a random schedule.

## Where the analogy breaks

The \( y = Cx + b \) picture treats corruption as a bias term, but people also change which actions exist, so the model's structure shifts, not only a parameter. Campbell was writing about public programs with political stakes; in a 10-person shop the owner can often see the work directly, which is cheaper than any indicator ([[owner-bandwidth]] permitting).

## Links

- In this set: [[goodharts-law]], [[paired-metrics]], [[principal-agent-problem]], [[regression-to-the-mean]], [[soldiering]]
- Elsewhere in the notes: [[metrics-observability-goodhart]], [[state-estimation]], [[never-automate-noise]], [[owner-bandwidth]]
- Not written yet: [[independent-measurement-channels]]

## Sources

- Donald T. Campbell, "Assessing the impact of planned social change", *Evaluation and Program Planning* 2(1), 67-90, 1979; bibliographic record https://econpapers.repec.org/RePEc:eee:epplan:v:2:y:1979:i:1:p:67-90
- Same paper reprinted in *Journal of MultiDisciplinary Evaluation* 7(15), 2011, https://jmde.com/index.php/jmde_1/article/download/297/292/988 (source of the quotations above).
