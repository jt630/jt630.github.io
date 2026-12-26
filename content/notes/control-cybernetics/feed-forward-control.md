---
title: "Feedforward acts on a measured disturbance before it reaches the output, and its accuracy is capped by the accuracy of your model"
date: 2026-12-26
description: "Measuring the cause and acting early removes the delay that feedback cannot avoid; perfect cancellation needs the inverse of the plant, so in practice feedforward does the bulk and feedback cleans up the residual."
note: concept
up: "[[control-cybernetics-moc]]"
wikinames: ["Feedforward", "Feed-forward control"]
tags: [feedforward, control, disturbance-rejection, forecasting, staffing]
---

## Math / physics anchor

Output \(y\) driven by a control input \(u\) through plant \(P\) and by a disturbance \(d\) through \(P_d\) (transfer functions, or simple gains in the static case):

$$
y = P\,u + P_d\,d
$$

Feedback waits for \(y\) to deviate, then corrects, so the error has already happened and the loop's delay limits how fast it can react (see [[phase-margin]]). Feedforward measures or forecasts \(d\) and applies

$$
u_{ff} = -P^{-1} P_d\, \hat{d}
$$

If the model is exact and \(\hat{d} = d\), the disturbance cancels before \(y\) moves. Two things stop that in practice:

- **Model error.** If the true disturbance gain is \(P_d\) but you use \(\tilde{P}_d = (1 - \epsilon) P_d\), a fraction \(\epsilon\) of the disturbance gets through.
- **Measurement or forecast error.** \(d - \hat{d}\) passes straight to the output.
- \(P^{-1}\) may also not exist in a usable form: a plant with a pure delay cannot be inverted (it would require acting before the cause), so you need lead time on the disturbance at least as long as the plant's delay.

The standard design is two degrees of freedom: \(u = u_{ff} + u_{fb}\). Feedforward handles the predictable part, feedback handles everything else, and feedforward does not affect loop stability because it adds no loop.

**Worked number (illustrative).** An HVAC company sees about 4 extra service calls per day for each °F the high exceeds 95°F, and a tech clears about 5 calls a day. The forecast says 103°F.

- Feedforward: \(4 \times 8 = 32\) extra calls, \(32 / 5 = 6.4\), so schedule 7 extra techs the day before.
- If the true sensitivity is 5 calls per °F, actual extra calls are 40 and 8 get through: \(\epsilon = 0.2\), so feedforward removed 80% of the surge.
- A forecast error of 3°F (one standard deviation) adds about 12 calls of spread, roughly 2.4 techs. That is what the on-call list (feedback) is for.

## Organizational translation

- **Marketing calendar → support staffing.** A product email to 20,000 customers with a historical 1.5% contact rate predicts about 300 tickets; at 40 tickets per agent-day that is 7.5 agent-days of load (illustrative). Staff the day of the send, not the day after the queue blows up.
- **Change calendar → incident staffing.** Major releases predict incident load. Putting senior engineers on call for release week is feedforward.
- **Fiscal calendar → capacity.** Month-end close and open enrollment are known disturbances. Pre-scaling servers or license pools for them is cheaper than reacting to the outage.
- My reading: most organizations already have the disturbance signals (calendars, forecasts, pipeline) but route them to people who do not control the relevant input. Feedforward is often an information-flow fix, Meadows's leverage point 6 (see [[leverage-points]]).

## Where local businesses bleed money from this

- **Weather-blind scheduling.** Irrigation and HVAC shops staff by the day of week and lose the first two days of every heat wave to overflow (illustrative). Fix: a simple rule that ties next-day staffing to the forecast high.
- **Dental recall blind to school calendars.** Summer and winter break spike demand for kids' cleanings. Fix: open extra hygiene slots six weeks before breaks and send recall texts then.

## Where the analogy breaks

Feedforward assumes the disturbance-to-output relationship is stable. Customers adapt (they learn the shop is busy in heat waves and call earlier), so the gain drifts and needs re-estimating each season. Over-trusting the model is the classic failure: feedforward without a feedback loop has no way to notice that it is wrong.

## Links

- In this set: [[phase-margin]], [[state-estimation]], [[good-regulator-theorem]], [[leverage-points]], [[control-cybernetics-moc]]
- Elsewhere in the notes: [[feedback-delay-oscillation]], [[bullwhip-effect]], [[supply-line]], [[speed-to-lead]], [[missed-call-capture]], [[kingman-formula]]
- Not written yet: [[demand-signal-inventory]]

## Sources

- Karl J. Åström and Richard M. Murray, *Feedback Systems: An Introduction for Scientists and Engineers*, 2nd ed., Princeton University Press (chapter 2, "Feedback and Feedforward"; chapter 12, "Feedforward Design"), https://www.cds.caltech.edu/~murray/amwiki/Second_Edition.html
- B. A. Francis and W. M. Wonham, "The internal model principle of control theory," *Automatica* 12(5): 457-465, 1976 (for why rejecting a known disturbance class needs a model of it).
