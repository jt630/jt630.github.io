---
title: "A manager should update beliefs like a Kalman filter: predict from the model, then move toward the report by a gain set by relative uncertainty"
date: 2026-12-26
description: "The scalar Kalman filter says how much to believe a noisy status report versus your own projection: the weight is your model's variance divided by the sum of both variances."
note: concept
up: "[[control-cybernetics-moc]]"
wikinames: ["State estimation", "Kalman filter"]
tags: [kalman-filter, estimation, uncertainty, bayesian, status-reporting]
---

## Math / physics anchor

Kalman (1960) gave a recursive estimator for a linear system with Gaussian noise. In scalar form, with true state \(x\), measurement \(z\):

$$
x_k = x_{k-1} + u_k + w_k, \qquad z_k = x_k + v_k
$$

\(u_k\) is the known planned change, \(w_k\) process noise with variance \(Q\), \(v_k\) measurement noise with variance \(R\).

**Predict:**

$$
\hat{x}_k^- = \hat{x}_{k-1} + u_k, \qquad P_k^- = P_{k-1} + Q
$$

**Correct:**

$$
K_k = \frac{P_k^-}{P_k^- + R}, \qquad \hat{x}_k = \hat{x}_k^- + K_k\,(z_k - \hat{x}_k^-), \qquad P_k = (1 - K_k)\,P_k^-
$$

\(K\) is between 0 and 1. If your model is very uncertain (\(P^- \gg R\)), \(K \to 1\) and you take the report. If the report is very noisy (\(R \gg P^-\)), \(K \to 0\) and you keep your projection. The residual \(z - \hat{x}^-\) is the surprise. Under the linear-Gaussian assumptions this is the minimum mean-square-error estimate; without Gaussianity it is still the best linear estimator.

**Worked number (illustrative).** A migration project. Your model (plan plus burn rate) says 60% complete, with standard deviation 10 points, so \(P^- = 100\). The team lead's status report says 75%, and past reports have scattered about 15 points around the eventual truth, so \(R = 225\).

- \(K = 100 / 325 \approx 0.31\).
- \(\hat{x} = 60 + 0.31 \times 15 \approx 64.6\%\).
- \(P = (1 - 0.31) \times 100 \approx 69.2\), standard deviation about 8.3 points.

Next week the plan adds 5 points and you allow \(Q = 25\) for drift: \(\hat{x}^- \approx 69.6\%\), \(P^- \approx 94.2\). The report says 72%. Then \(K \approx 0.30\), \(\hat{x} \approx 70.3\%\), \(P \approx 66.4\) (standard deviation about 8.1). Two reports with different stories moved your estimate a measured amount each time, and your uncertainty shrank and then settled.

## Organizational translation

- **The trust ratio.** \(K\) is a number you can actually reason about: how much of the gap between plan and report do you accept? A new team lead with no track record has large \(R\); a sensor-backed metric (deploy counts from the pipeline) has small \(R\).
- **Process noise is honest humility.** Setting \(Q = 0\) means your model never drifts, so \(P\) shrinks toward zero and \(K\) toward zero: you stop listening. That is the executive who has decided how the project is going.
- **Watch the residuals.** If surprises are consistently the same sign, the model is biased, not unlucky. Re-plan instead of re-weighting.
- **Fusion.** Two independent reports on the same state, each with its own \(R\), can be applied as two sequential corrections. Independence matters: two leads repeating the same rumor are one measurement.

## Where local businesses bleed money from this

- **Job-cost estimates.** A contractor's estimator is "always about 15% low" (illustrative). That is bias, not noise, and no gain fixes it. Fix: compare estimate vs actual on the last 20 jobs and correct the mean before weighting anything.
- **Owner ignores the crew lead or believes every word.** Either extreme is \(K\) fixed at 0 or 1. Fix: keep a simple log of predicted vs reported vs actual completion dates and let the hit rate set how much each report moves the schedule.

## Where the analogy breaks

The filter needs a model of the dynamics, known noise variances, and noise that does not respond to being measured. People shade reports when they know they are weighed (see [[goodharts-law]] and [[campbells-law]]), so \(R\) is not fixed and the noise is not zero-mean. My reading: the filter's discipline (predict first, quantify both uncertainties, move by a ratio) is the transferable part; the optimality claim is not.

## Links

- In this set: [[kalman-observability]], [[good-regulator-theorem]], [[feed-forward-control]], [[control-cybernetics-moc]]
- Elsewhere in the notes: [[metrics-observability-goodhart]], [[tampering-doubles-variance]], [[regression-to-the-mean]], [[common-vs-special-cause]], [[principal-agent-problem]]
- Not written yet: [[status-report-calibration]]

## Sources

- R. E. Kalman, "A New Approach to Linear Filtering and Prediction Problems," *Transactions of the ASME, Journal of Basic Engineering* 82 (Series D): 35-45, 1960. Citation from https://www.cs.unc.edu/~welch/kalman/kalmanPaper.html
- Karl J. Åström and Richard M. Murray, *Feedback Systems: An Introduction for Scientists and Engineers*, 2nd ed., Princeton University Press (chapter 8, Kalman filtering). Book site: https://www.cds.caltech.edu/~murray/amwiki/Second_Edition.html
