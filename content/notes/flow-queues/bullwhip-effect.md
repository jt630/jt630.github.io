---
title: "Order swings grow at every stage upstream because each stage amplifies the signal it passes on"
date: 2026-12-26
description: "The bullwhip effect: forecasting, batching, price games and shortage gaming make order variance exceed demand variance, and the gains multiply along the chain."
note: concept
up: "[[flow-queues-moc]]"
wikinames: ["Bullwhip effect", "Bullwhip"]
tags: [supply-chain, bullwhip, variance, forecasting, amplification]
---

## Math / physics anchor

Let \(B_k = \operatorname{Var}(\text{orders out of stage } k) / \operatorname{Var}(\text{orders into stage } k)\). If every stage has \(B_k > 1\), the chain behaves like cascaded amplifiers: the factory sees a variance gain of \(\prod_k B_k\).

**A computed case.** Chen, Drezner, Ryan and Simchi-Levi (2000, *Management Science*) modelled a retailer using an order-up-to policy with a \(p\)-period moving-average forecast and lead time \(L\) (restatements differ on whether the review period is folded into \(L\)). For their model,

$$
\frac{\operatorname{Var}(q)}{\operatorname{Var}(D)} \ge 1 + \frac{2L}{p} + \frac{2L^2}{p^2}
$$

With multiple stages, sharing customer demand data turns the product of stage gains into a single expression in the total lead time, which is smaller but still above 1 (as restated in Simchi-Levi's MIT lecture notes). Their conclusion: centralized demand information reduces the bullwhip but does not eliminate it.

**Worked numbers (checked in Python).** With \(L = 2\) and \(p = 4\), one stage gives a variance ratio of at least 2.5 (standard deviation up 58%). Four stages each forecasting from their own incoming orders: at least \(2.5^4 \approx 39\), a standard-deviation gain of about 6.3. Four stages all using customer demand, with total lead time 8: \(1 + 4 + 8 = 13\), about 3.6.

A companion paper (Chen, Ryan and Simchi-Levi, 2000, *Naval Research Logistics*) shows exponential smoothing forecasts cause the effect too. The form \(1 + 2L\alpha + 2L^2\alpha^2/(2-\alpha)\) reproduces the values Dejonckheere et al. (2003) report for it (4.111, 2.437, 1.677 at \(L = 5\) and \(\alpha = 1/5, 1/9, 1/17\)); I could not read the original paper to confirm it is stated that way there.

## Organizational translation

Lee, Padmanabhan and Whang (1997) named four causes, each with a counter-measure:

1. **Demand signal processing.** Each stage reads a spike in its incoming orders as a trend and orders extra. *Counter:* share point-of-sale data upstream, use one forecaster (vendor-managed inventory), shorten lead times.
2. **Order batching.** Fixed ordering costs and periodic review make orders lumpy; when buyers all order at month end, the swing compounds. *Counter:* lower the cost of ordering so batches can shrink, spread order days.
3. **Price fluctuation.** Promotions cause forward buying, then nothing. *Counter:* everyday low pricing, contracts that fix price but stagger delivery.
4. **Rationing and shortage gaming.** When supply is allocated in proportion to orders, buyers inflate orders, then cancel. *Counter:* allocate by past sales, share capacity information.

In IT the same structure shows up in internal requests: teams pad capacity asks because they expect to be rationed, the central team over-provisions on the padded asks, then cuts budgets when utilization reports arrive.

## Where local businesses bleed money from this

- **HVAC parts in a heat wave (illustrative).** Homeowners' AC failures roughly double for two weeks. Each shop orders three times its usual capacitors (signal processing), the supply house sees every shop do it, places a huge order with the manufacturer and starts rationing (shortage gaming), so shops inflate orders further. When the heat breaks, cancellations flood back and shops carry stock into fall.
  - *Fix:* reorder from actual installs and on-hand + on-order counts, not from how frantic the week felt; agree a standing pre-season stock with the supply house.
- **Retail promotions (illustrative).** A garden center buys deep at a spring distributor discount, sells the same as always, and has cash locked in stock until June.
  - *Fix:* compare the discount to the holding cost per month before buying ahead ([[cost-of-delay]]).

## Where the analogy breaks

- Amplifier gains are fixed; human ordering gains change with mood, news and memory of the last shortage.
- Variance ratios measure swings, not cost. A stage can have a high ratio and still be cheap if holding costs are low.
- The formulas assume stationary demand and a specific policy. Real demand has seasons and trends, and real buyers do not follow order-up-to rules exactly.

## Links

- In this set: [[supply-line]], [[beer-distribution-game]], [[stocks-and-flows]], [[cost-of-delay]], [[flow-queues-moc]]
- Elsewhere in the notes: [[feedback-delay-oscillation]], [[tampering-doubles-variance]], [[phase-margin]], [[attenuators-and-amplifiers]], [[feed-forward-control]]
- Not written yet: [[demand-sensing]], [[vendor-managed-inventory]]

## Sources

- Hau L. Lee, V. Padmanabhan and Seungjin Whang, "Information Distortion in a Supply Chain: The Bullwhip Effect," *Management Science* 43(4), 1997, pp. 546-558. Record: https://econpapers.repec.org/RePEc:inm:ormnsc:v:43:y:1997:i:4:p:546-558 ; PDF read: https://courses.ie.bilkent.edu.tr/ie102/wp-content/uploads/sites/12/2019/02/Lee-Padmanabhan-Whang-1997-MS.pdf
- Hau L. Lee, V. Padmanabhan and Seungjin Whang, "The Bullwhip Effect in Supply Chains," *Sloan Management Review* 38(3), Spring 1997. Page: https://sloanreview.mit.edu/article/the-bullwhip-effect-in-supply-chains
- Frank Chen, Zvi Drezner, Jennifer K. Ryan and David Simchi-Levi, "Quantifying the Bullwhip Effect in a Simple Supply Chain: The Impact of Forecasting, Lead Times, and Information," *Management Science* 46(3), 2000, pp. 436-443. Record: https://econpapers.repec.org/RePEc:inm:ormnsc:v:46:y:2000:i:3:p:436-443
- Frank Chen, Jennifer K. Ryan and David Simchi-Levi, "The impact of exponential smoothing forecasts on the bullwhip effect," *Naval Research Logistics* 47(4), 2000, pp. 269-286. Record: https://econpapers.repec.org/RePEc:wly:navres:v:47:y:2000:i:4:p:269-286
- David Simchi-Levi, MIT ESD.273J lecture 7 notes, Fall 2009: https://ocw.mit.edu/courses/esd-273j-logistics-and-supply-chain-management-fall-2009/7c024f2f9223e821089500803d96f580_MITESD_273JF09_lec07.pdf
- J. Dejonckheere, S. M. Disney, M. R. Lambrecht and D. R. Towill, "Measuring and avoiding the bullwhip effect: A control theoretic approach," *European Journal of Operational Research* 147(3), 2003, pp. 567-590. Postprint: https://orca.cardiff.ac.uk/2871/1/Disney-%20Measuring%20and%20Eliminating%20the%20Bullwhip%20Effect%20Postprint.pdf
