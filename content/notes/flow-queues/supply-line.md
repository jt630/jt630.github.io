---
title: "People correct the gap they can see and forget what is already on order, so they overshoot"
date: 2026-12-26
description: "Sterman's 1989 beer-game experiment showed that decision makers give the supply line about a third of the weight it deserves, which makes delayed systems oscillate."
note: concept
up: "[[flow-queues-moc]]"
wikinames: ["Supply line", "Supply-line underweighting", "Anchoring and adjustment ordering"]
tags: [system-dynamics, sterman, supply-line, delay, oscillation, inventory]
---

## Math / physics anchor

Sterman (1989, *Management Science*) fitted this ordering rule to players of the [[beer-distribution-game]]:

$$
O_t = \max\big(0,\; \hat{L}_t + \alpha_S\,(S' - S_t - \beta\, SL_t)\big)
$$

- \(O_t\): order placed this week.
- \(\hat{L}_t\): expected demand, updated by exponential smoothing of incoming orders (the anchor).
- \(S_t\): on-hand inventory minus backlog; \(SL_t\): the supply line, goods ordered but not yet received.
- \(\alpha_S\): fraction of the inventory gap corrected each week.
- \(\beta\): fraction of the supply line taken into account; \(S'\) folds the desired inventory and desired supply line into one target.

In the simulation below, my simplified version writes the supply-line term as \(\beta(SL^* - SL_t)\) with \(SL^*\) the pipeline needed to cover expected demand over the delay. A rational rule has \(\beta = 1\): stock on order counts as much as stock on the shelf. Sterman's estimated average \(\beta\) was 0.34, and only 5 of 44 subjects (11%) counted more than two-thirds of the supply line. Team costs averaged about ten times a simple benchmark.

**Worked simulation (illustrative, my model).** One stage, 4-week delay from order to receipt, target inventory 12, demand steps from 4 to 8 at week 5, \(\alpha_S = 0.5\), demand smoothing 0.3. Checked in Python:

| Weight on supply line | Peak inventory | After the peak |
|---|---|---|
| 1.0 (rational) | 12 (no overshoot) | settles by about week 27 |
| 0.34 (Sterman's average) | 18.5 | damped swings, still about 0.6 off target at week 40 |
| 0 (ignore it) | about 35 | sustained swings from about -8 to +35 every 13 to 14 weeks |

The same structure with the same demand produces calm or chaos depending only on whether orders in transit are counted.

## Organizational translation

- **Hiring pipelines.** Accepted offers not yet started are a supply line. Managers who keep opening requisitions until new people show up overshoot, then freeze hiring.
- **Cloud capacity and licenses.** Provisioning requests in flight are often invisible to the person deciding whether to request more.
- **Fixes in flight.** A team that keeps escalating an incident because the metric has not moved yet, while three fixes are already deploying, is ignoring its supply line.
- **Why it happens.** My reading: on-hand stock is visible and painful; the supply line is a number in a different system or in someone's memory. Sterman's subjects had the information and still underweighted it, so making it visible is necessary but not sufficient; the rule itself must include it. This is a [[state-estimation]] failure: the controller acts on a partial state.

## Where local businesses bleed money from this

- **HVAC parts before a heat wave (illustrative).** A shop is short of capacitors and orders 50. Distributor lead time is a week. Two days later the shelf still looks empty, so a second tech orders another 50. Then the office orders 30 more after a busy Monday. All 130 arrive the next week, the heat breaks, and the shop holds a summer's worth of capacitors.
  - *Fix:* one person orders, from a sheet that shows on hand + on order; reorder point = expected use over the lead time + safety stock − on order.
- **Ad spend (illustrative).** A contractor turns on more lead ads because the phone is quiet, forgetting that last week's spend produces calls with a lag. The calls arrive in a burst the crews cannot handle.
  - *Fix:* count recent spend as "leads on order" and change budgets in small steps.

## Where the analogy breaks

- The fitted rule is a description of average behaviour, not a law; individual players varied widely.
- Real lead times are random and sometimes unknown, so the supply line itself is uncertain; counting it fully can be wrong if orders get lost or cancelled.
- In the game players cannot talk. In a real shop, a phone call to the supplier can reveal the pipeline, which is a structural fix the model does not include.

## Links

- In this set: [[beer-distribution-game]], [[bullwhip-effect]], [[stocks-and-flows]], [[littles-law]], [[flow-queues-moc]]
- Elsewhere in the notes: [[feedback-delay-oscillation]], [[state-estimation]], [[damping-ratio]], [[feed-forward-control]], [[bounded-rationality]]
- Not written yet: [[reorder-point]]

## Sources

- John D. Sterman, "Modeling Managerial Behavior: Misperceptions of Feedback in a Dynamic Decision Making Experiment," *Management Science* 35(3), 1989, pp. 321-339. Working paper version read: https://dspace.mit.edu/bitstream/handle/1721.1/2184/SWP-1933-18213539.pdf?sequence=1
- John D. Sterman, "Teaching Takes Off" (beer game page): https://web.mit.edu/jsterman/www/SDG/beergame.html
