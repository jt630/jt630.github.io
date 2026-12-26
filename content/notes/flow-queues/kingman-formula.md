---
title: "Waiting time explodes as a single server nears full utilization, and variability sets how early it explodes"
date: 2026-12-26
description: "Kingman's heavy-traffic approximation shows that queue time grows like ρ/(1−ρ) times variability, so a fully booked estimator or approver is a trap."
note: concept
up: "[[flow-queues-moc]]"
wikinames: ["Kingman's formula", "VUT equation", "Utilization hockey stick"]
tags: [queueing, kingman, utilization, variability, bottleneck]
---

## Math / physics anchor

For a single server with general arrival and service distributions (a G/G/1 queue), the form usually quoted is

$$
W_q \approx \frac{\rho}{1-\rho}\cdot\frac{c_a^2 + c_s^2}{2}\cdot t_s
$$

- \(W_q\): mean time waiting before service starts.
- \(\rho = \lambda t_s\): utilization, the fraction of time the server is busy.
- \(t_s\): mean service time.
- \(c_a, c_s\): coefficients of variation (standard deviation over mean) of inter-arrival times and service times.

The three factors are often called utilization, variability and time (the "VUT" reading). It descends from Kingman (1961, *Proceedings of the Cambridge Philosophical Society*), which gave the heavy-traffic limit for the single-server queue; it is accurate as \(\rho \to 1\) and rougher at low load.

**Special cases.** With Poisson arrivals and exponential service (M/M/1), \(c_a = c_s = 1\) and the formula gives \(W_q = \frac{\rho}{1-\rho} t_s\), which is exact. With Poisson arrivals and any service distribution (M/G/1) it reproduces the exact Pollaczek-Khinchine mean.

| Utilization | Factor rho/(1-rho) |
|---|---|
| 50% | 1 |
| 80% | 4 |
| 90% | 9 |
| 95% | 19 |

This is the **utilization hockey stick**: flat at low load, vertical near 100%. Going from 80% to 95% busy multiplies queue time by 19/4 = 4.75 with nothing else changed. At \(\rho = 1\) the mean queue is unbounded: any randomness at all and the backlog drifts upward forever.

**Worked number (illustrative).** An approver reviews requests that take half a day each, arrivals and service roughly random (M/M/1). At 80% utilization the mean wait is \(4 \times 0.5 = 2\) days; at 95% it is \(19 \times 0.5 = 9.5\) days, for the same half-day of actual review.

## Organizational translation

- **Busy is not productive.** A manager who sees an architect, security reviewer or purchasing approver at 100% utilization sees efficiency. The queue in front of them sees weeks. The right target for a shared approval step is often 70 to 80%, which looks like slack and is in fact the price of short lead times.
- **Variability is a lever.** Halving \(c_s^2 + c_a^2\) halves the wait at any load. Standard change templates, pre-filled forms and fixed intake windows reduce \(c_s\); batching requests into one weekly dump raises \(c_a\) and hurts.
- **Second server versus faster server.** Adding a second qualified approver both halves per-server utilization and pools variability; for the same total capacity, a pooled queue beats two separate queues.

## Where local businesses bleed money from this

- **The owner as single estimator (illustrative).** The owner has about 10 quoting hours a week and a quote takes 2 hours, so the effective service time is one working day. Arrivals are random (\(c_a^2 = 1\)) and quotes vary a lot (\(c_s = 1.5\), so \(c_s^2 = 2.25\)); the variability factor is 1.625. Mean wait before the owner even starts a quote: 6.5 days at 80% busy, 14.6 at 90%, 30.9 at 95%. A busy spring takes the shop from "a week" to "a month" with the same owner working just as hard.
  - *Fix:* move routine quotes to a price book or a trained second estimator so the owner's queue runs near 70%. See [[owner-bandwidth]].
- **Scheduling at 100% (illustrative).** A dental office books every hygienist slot. Any overrun, late patient or emergency has nowhere to go, so the afternoon runs 40 minutes late and the last patients are rebooked.
  - *Fix:* leave one or two flex slots a day; that is buying capacity at the steep end of the curve.

## Where the analogy breaks

- Kingman is an approximation for one server and a stable mean load. People are not stationary servers: they speed up under pressure, cut corners (which raises rework), and take interruptions (a server with vacations).
- Customers in local markets often do not wait: they hang up or book a competitor. Then the cost of high utilization shows up as lost demand, not as a longer queue, and the formula understates the damage.
- The coefficients are rarely measured. A rough estimate (are jobs similar or wildly different?) is enough to see which side of the curve you are on.

## Links

- In this set: [[littles-law]], [[wip-limits]], [[theory-of-constraints]], [[cost-of-delay]], [[flow-queues-moc]]
- Elsewhere in the notes: [[team-channel-capacity]], [[owner-bandwidth]], [[missed-call-capture]], [[decision-rights]], [[requisite-variety]]
- Not written yet: [[server-vacations]], [[queue-pooling]]

## Sources

- J. F. C. Kingman, "The single server queue in heavy traffic," *Mathematical Proceedings of the Cambridge Philosophical Society* 57(4), 1961, pp. 902-904. Record (abstract page only, full text not read): https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/single-server-queue-in-heavy-traffic/81C55BC00A68FE6D5385638AA0B0AF37
- Wikipedia, "Kingman's formula" (used only to confirm variable names and the U·V·T reading): https://en.wikipedia.org/wiki/Kingman%27s_formula
- Wallace J. Hopp and Mark L. Spearman, *Factory Physics*, Irwin, 1996 (the VUT name and its use in manufacturing).
