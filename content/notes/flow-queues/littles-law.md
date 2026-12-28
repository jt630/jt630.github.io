---
title: "Lead time is backlog divided by completion rate, whatever the distribution of the work"
date: 2026-12-26
description: "Little's law, L = λW, ties the number of items waiting, the rate they finish and the time each one spends inside, with almost no assumptions."
note: concept
up: "[[flow-queues-moc]]"
wikinames: ["Little's law", "L = λW"]
tags: [queueing, littles-law, lead-time, flow, conservation]
---

## Math / physics anchor

$$
L = \lambda W
$$

- \(L\): long-run average number of items in the system (open tickets, quotes, unbilled jobs).
- \(\lambda\): long-run average arrival rate, which in a stable system equals the throughput.
- \(W\): long-run average time an item spends in the system, from arrival to exit.

John Little published the first proof in 1961 in *Operations Research*. His conditions were that the three means are finite and the underlying processes strictly stationary, with an arrival process that is metrically transitive (ergodic). Nothing is assumed about the shape of the arrival or service distributions, the number of servers, or the order in which items are served. In his 50th-anniversary review (2011), Little gives the sample-path version: if the limits defining \(\lambda\) and \(W\) exist and are finite, then \(L\) exists and \(L = \lambda W\). He also shows a finite-window version that holds exactly when the system is empty at both ends of the window (his supermarket example), and with a correction for items already inside at the start (his wine cellar example).

**Hydraulic analogy.** A tank of volume \(V\) with steady through-flow \(Q\) has mean residence time \(\tau = V/Q\). A 600 L tank fed at 20 L/min holds each litre, on average, for 30 minutes. Little's law is that statement for discrete items: volume = flow × residence time.

**Worked number (illustrative).** An IT service desk has 180 open tickets on average and closes 30 a day. Then \(W = L/\lambda = 180/30 = 6\) days. No ticket-level timestamps were needed.

## Organizational translation

- **Lead time from two counts.** Most ticketing and project tools report open items and closures per week. Divide one by the other and you have mean lead time, a number many teams claim they cannot measure.
- **Change advisory boards.** A board with 60 changes pending that approves 15 a week has a 4-week mean wait. Adding a second meeting does not change that unless it raises the approval rate.
- **Hiring.** A recruiting pipeline with 40 candidates in process and 5 hires a month holds each candidate about 8 months on average if nobody drops out. Since candidates do drop out, the right \(\lambda\) is total exits (hires plus rejections plus withdrawals), a common mistake.
- **What it does not give.** Little's law yields averages, not tails. Six days on average can hide a few tickets aged 60 days. Pair it with an age histogram ([[paired-metrics]]).

## Where local businesses bleed money from this

- **Quote backlog (illustrative).** A plumbing owner has 30 quotes waiting and writes 10 a week. Mean wait: 3 weeks. Homeowners book whoever answers first ([[speed-to-lead]]), so much of that backlog is revenue leaving.
  - *Fix:* a price book for the 20 most common jobs so techs quote on site, which raises \(\lambda\) for the owner's queue by removing easy items from it.
- **Invoice backlog (illustrative).** An HVAC shop finishes 8 jobs a week and carries 24 completed-but-unbilled jobs. Each job waits 3 weeks to be invoiced; at an average ticket of $1,200, about $28,800 sits as interest-free credit to customers before the payment clock even starts.
  - *Fix:* invoice from the truck on job completion, which drives \(L\) for that stage toward zero. See [[quote-to-cash]].

## Where the analogy breaks

- The law needs a system that is roughly stable over the window. A shop whose backlog doubled in a heat wave is not in steady state; use the finite-window form or a [[stocks-and-flows]] view instead.
- Items must be counted consistently in and out. If "done" means different things to different people, \(\lambda\) is noise.
- Unlike water, work items are not identical. A mean over a mix of 10-minute repairs and two-week installs is true but may not be useful; split the queue by job class and apply the law to each.
- Customers who leave (balk) are exits too. Ignoring them understates \(\lambda\) and overstates \(W\).

## Links

- In this set: [[kingman-formula]], [[wip-limits]], [[stocks-and-flows]], [[theory-of-constraints]], [[flow-queues-moc]]
- Elsewhere in the notes: [[team-channel-capacity]], [[cross-domain-translation-table]], [[quote-to-cash]], [[speed-to-lead]], [[owner-bandwidth]], [[paired-metrics]]
- Not written yet: [[queue-age-histogram]]

## Sources

- John D. C. Little, "A Proof for the Queuing Formula: L = λW," *Operations Research* 9(3), 1961, pp. 383-387. Record: https://econpapers.repec.org/RePEc:inm:oropre:v:9:y:1961:i:3:p:383-387
- John D. C. Little, "Little's Law as Viewed on Its 50th Anniversary," *Operations Research* 59(3), 2011, pp. 536-549. PDF: https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf
