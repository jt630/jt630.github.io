---
title: "Putting a price on waiting tells you what to do first and how big each batch should be"
date: 2026-12-26
description: "Cost of delay converts queue time into dollars; dividing it by duration (CD3) gives a schedule, and a U-shaped cost curve gives the batch size."
note: concept
up: "[[flow-queues-moc]]"
wikinames: ["Cost of delay", "CD3", "WSJF", "Batch size U-curve"]
tags: [cost-of-delay, reinertsen, scheduling, batch-size, eoq]
---

## Math / physics anchor

**Cost of delay.** For a job \(j\), let \(c_j\) be the money lost per week it is not done (lost margin, penalties, customers leaving) and \(d_j\) its duration. If jobs run one at a time and job \(j\) finishes at \(C_j\), total delay cost is \(\sum_j c_j C_j\). The schedule that minimises it sorts jobs by

$$
\text{CD3}_j = \frac{c_j}{d_j}
$$

highest first: cost of delay divided by duration. This is Smith's weighted-shortest-processing-time rule from scheduling theory; Reinertsen (2009) made it the centre of *The Principles of Product Development Flow*. SAFe later adopted a relative-score version under the name WSJF (weighted shortest job first).

**Worked number (illustrative).** Three jobs: A costs $3,000 a week of delay and takes 1 week (CD3 = 3,000); B costs $5,000 a week and takes 4 weeks (CD3 = 1,250); C costs $1,000 a week and takes half a week (CD3 = 2,000). Order A, C, B has a total delay cost of $32,000. Doing the "biggest" job B first (B, C, A) costs $41,000. The ordering alone is worth $9,000.

**Batch size U-curve.** Each batch carries a fixed transaction cost \(S\); holding work costs \(H\) per unit per year. For annual demand \(D\) and batch size \(Q\):

$$
TC(Q) = \frac{D S}{Q} + \frac{H Q}{2}, \qquad Q^* = \sqrt{\frac{2 D S}{H}}
$$

This is Harris's economic order quantity (1913). Reinertsen's point is that it applies to work batches too: transaction cost falls with bigger batches, holding cost (delay, stale information, late feedback) rises. The curve is flat at the bottom: \(TC(Q)/TC(Q^*) = \tfrac12(Q/Q^* + Q^*/Q)\), so ordering twice or half the optimum costs only 25% more. Getting the order of magnitude right matters; the third digit does not.

**Worked EOQ (illustrative).** An HVAC shop uses 1,200 filters a year, each order costs $40 of time and freight, and holding a filter costs $2 a year. \(Q^* = \sqrt{2 \cdot 1200 \cdot 40 / 2} \approx 219\) filters, about 5.5 orders a year.

## Organizational translation

- **Priority meetings without a number.** Most backlogs are ordered by who argued loudest. Even a rough cost of delay per item (high, medium, low in dollars per week) beats a priority label because it can be divided by duration.
- **Small batches lower holding cost.** Monthly releases batch a month of changes; a defect found in production then has a month of suspects. Reinertsen's argument is to cut the transaction cost (automated testing, standard changes) so the optimal batch shrinks, rather than forcing small batches with a high transaction cost.
- **Big jobs block small urgent ones.** CD3 says a short, moderately urgent job should jump a long, very urgent one when its ratio is higher, which feels wrong until you compute it.

## Where local businesses bleed money from this

- **Invoicing in monthly batches (illustrative).** A contractor's bookkeeper invoices once a month because each session has setup cost. Completed work waits two weeks on average to be billed, and the payment clock starts late. My reading: the holding cost (cash, plus customers forgetting the job) is high and the transaction cost is low once invoicing is done on a tablet at completion, so the optimum batch is one job.
  - *Fix:* invoice per job at completion. See [[quote-to-cash]].
- **Quote order (illustrative).** An owner works quotes first-in, first-out. A $15,000 replacement that will go to a competitor in three days waits behind a $300 repair estimate that would wait a week happily.
  - *Fix:* tag each quote with a rough value and a "how long will they wait" guess, and sort by value lost per day over hours to write.

## Where the analogy breaks

- Cost of delay is an estimate, often a guess. The ordering is robust to moderate errors in \(c_j\) but not to someone gaming the numbers ([[goodharts-law]]).
- The scheduling rule assumes one server and linear delay costs. Deadlines (a permit that expires, a heat wave) make cost a step function, and the simple ratio no longer gives the optimum.
- EOQ assumes steady demand and no quantity discounts; real supply houses price in breaks, and demand spikes in July.

## Links

- In this set: [[littles-law]], [[kingman-formula]], [[wip-limits]], [[theory-of-constraints]], [[bullwhip-effect]], [[flow-queues-moc]]
- Elsewhere in the notes: [[quote-to-cash]], [[speed-to-lead]], [[goodharts-law]], [[owner-bandwidth]]
- Not written yet: [[batch-size-economics]], [[urgency-profiles]]

## Sources

- Donald G. Reinertsen, *The Principles of Product Development Flow: Second Generation Lean Product Development*, Celeritas Publishing, 2009.
- Ford W. Harris, "How Many Parts to Make at Once," *Factory, The Magazine of Management* 10(2), 1913, pp. 135-136, 152; reprinted in *Operations Research* 38(6), 1990, pp. 947-950. Record: https://econpapers.repec.org/RePEc:inm:oropre:v:38:y:1990:i:6:p:947-950
- W. E. Smith, "Various optimizers for single-stage production," *Naval Research Logistics Quarterly* 3, 1956.
