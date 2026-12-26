---
title: "Work is a fluid: queues, stocks and delays decide lead time more than effort does"
date: 2026-12-26
description: "Map of the flow-and-queues notes: how waiting, inventory and pipeline delay set the speed of a business, and what to change instead of asking people to hurry."
note: moc
wikinames: ["Flow and queues", "Flow-queues MOC"]
tags: [moc, queueing, flow, system-dynamics, operations]
---

Most of the time a job spends inside a business is spent waiting, not being worked. A quote sits in the owner's truck, an invoice sits in a folder, a part sits on a back-ordered list. The notes in this set treat that waiting as a physical quantity: a stock that fills and drains, a queue whose length follows from arrival rate and capacity, a pipeline whose contents people forget to count. The math is old (1913 to 2000), short, and checkable with a calculator.

The common thread with [[taylor-shannon-moc|Taylor × Shannon]]: a queue is a buffer between a sender and a receiver, and a delay inside a feedback loop is a phase lag. Flow is the "through" variable of the [[cross-domain-translation-table]]; a backlog is its capacitor.

## Reading order

**1. The conservation laws (what must be true whatever people do)**

- [[littles-law]]: average work in the system equals throughput times average time in the system, so a backlog count and a completion rate already tell you lead time.
- [[stocks-and-flows]]: every backlog, cash balance or pool of trained staff is the integral of inflow minus outflow, which is why it lags and why it cannot be changed by decree.

**2. Why queues blow up (the nonlinear part)**

- [[kingman-formula]]: waiting time scales with \(\rho/(1-\rho)\) times variability, so a single estimator at 95% busy makes customers wait almost five times longer than at 80%.
- [[theory-of-constraints]]: throughput of a chain is set by its narrowest step, so an hour saved anywhere else is worth nothing until the bottleneck moves.

**3. Policies that use those laws**

- [[wip-limits]]: Little's law turned into a rule; cap the work in progress and lead time is capped with it, as long as throughput holds.
- [[cost-of-delay]]: put a price on waiting, schedule by cost of delay divided by duration, and size batches at the bottom of a U-curve rather than at either extreme.

**4. Delays inside feedback loops (where good intentions oscillate)**

- [[supply-line]]: people correct the gap they can see and forget what is already ordered, so they overshoot; Sterman measured that subjects counted about a third of the pipeline.
- [[bullwhip-effect]]: order variance grows at every stage upstream because each stage forecasts, batches, games shortages and chases prices.
- [[beer-distribution-game]]: a board game that makes the bullwhip happen to a room full of smart people in half an hour, which is the cheapest way to make an owner believe it.

## How the set connects to the other themes

- Control: the supply line is a state the controller fails to estimate ([[state-estimation]], [[control-cybernetics-moc]]); the bullwhip is cascaded gain without enough [[phase-margin]]; the existing [[feedback-delay-oscillation]] note gives the stability bounds.
- Measurement: queue length and age are the cheapest honest metrics a small business can keep ([[signal-measurement-moc]], [[metrics-observability-goodhart]]).
- Org design: a single approver is a single server ([[decision-rights]], [[org-design-moc]]); [[team-channel-capacity]] already applies Kingman and Little to decision throughput.
- Isomorphisms: backlog as [[generalized-capacitance]], process friction as [[generalized-resistance]] ([[isomorphisms-moc]]).
- Field work: [[owner-bandwidth]], [[quote-to-cash]], [[speed-to-lead]] and the [[bottleneck-audit]] are where these laws get applied ([[diagnostic-patterns-moc]]).

## Local-business shortlist

My reading: in a Treasure Valley trades shop, four measurements cover most of this set. Count open quotes and quotes written per week (Little), estimate how busy the person who writes them is (Kingman), count jobs finished but not invoiced (a stock), and ask what parts are already on order before anyone orders more (supply line).

## Open questions

- How well does Kingman's approximation hold for an owner whose "service" is interrupted by site visits, i.e. a server with vacations? A note on [[server-vacations]] would need the M/G/1-with-vacations decomposition.
- What is the right cost of delay for a quote: the margin of the job times the probability the customer books elsewhere per day of waiting? That decay curve could be measured from a shop's own CRM.
- Can the beer game be rebuilt around a two-week HVAC heat wave with real parts lead times, and does it reproduce the ordering spikes shops report?
- When does a WIP limit hurt? If arrivals are lost rather than queued (a caller who hangs up), capping WIP turns waiting into lost sales, which is a different trade.
