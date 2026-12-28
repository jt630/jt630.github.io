---
title: "When the owner is the only server for quotes, approvals and scheduling, every busy week turns into a wait that grows like rho over one minus rho"
date: 2026-12-26
description: "A small business where every decision routes through the owner is a single-server queue run near full utilization, and the fix is moving decision rights, not working longer hours."
note: concept
up: "[[diagnostic-patterns-moc]]"
wikinames: ["Owner bandwidth", "Owner as bottleneck", "Single-server owner"]
tags: [local-business, queueing, decision-rights, kingman, diagnostics]
---

## The pattern

In most shops under 15 people the owner writes every quote, approves every purchase over a small amount, decides the schedule, hires, and answers the phone when the office is swamped. That is a single server fed by many independent streams. It works when the owner has slack. It fails nonlinearly: a few extra jobs in a busy month do not add a few days of delay, they multiply it.

## Math / physics anchor

Kingman's approximation for a single-server queue with general arrivals and service (G/G/1):

$$
W_q \approx \frac{\rho}{1-\rho} \cdot \frac{c_a^2 + c_s^2}{2} \cdot t_s
$$

where \(\rho = \lambda t_s\) is utilization, \(t_s\) the mean service time, and \(c_a, c_s\) the coefficients of variation of arrivals and service times. The factor \(\rho/(1-\rho)\) is 1 at 50%, 4 at 80%, 9 at 90%, 19 at 95% ([[kingman-formula]]).

**Worked number (illustrative):** the owner can write 8 quotes a week (\(t_s\) = 1/8 week), arrivals are random (\(c_a^2 = 1\)) and quote effort varies a lot (\(c_s^2 = 1.5\)).

- 7 requests a week: \(\rho = 0.875\), \(W_q \approx 1.09\) weeks, about 5.5 working days before the owner even starts.
- Spring rush, 7.6 a week: \(\rho = 0.95\), \(W_q \approx 3.0\) weeks.
- Hand routine quotes to a lead tech with a price book so the owner sees 4.8 a week: \(\rho = 0.6\), \(W_q \approx 0.23\) weeks, a little over one working day.

Combined with [[speed-to-lead]], a week of quote wait is not a delay; it is lost jobs.

The cybernetic reading: the owner is the whole of management in Beer's [[viable-system-model]], and the variety of decisions arriving exceeds what one person can absorb ([[requisite-variety]]). The two moves are attenuate (fewer decisions reach the owner) and amplify (others can decide) ([[attenuators-and-amplifiers]]).

## Symptoms you can see in a half-day visit

- Staff stop work to wait for the owner's answer; you hear "I'll have to ask" several times.
- The owner's phone buzzes constantly during your interview, and they answer it.
- Quotes and approvals pile up on weekends, when the owner "catches up".
- Nobody else can commit a price, a date or a purchase above a trivial amount.
- The owner cannot take a week off without the business slowing.

## How to measure it

1. **Owner time log** for one week, in 30-minute blocks, tagged: quoting, approvals, scheduling, field work, phone, hiring, other. Count hours only the owner could legitimately do.
2. **Decision queue:** count items waiting on the owner on the day of your visit (quotes, POs, schedule changes, questions) and their ages.
3. **Owner utilization** ≈ hours of owner-only work demanded ÷ hours the owner has for it.

Dollars at stake ≈ jobs lost to quote delay (from the speed-to-lead curve) × margin + owner hours freed × the value of what they would do instead (selling, estimating large jobs, or rest).

## Fix, in order

1. **Process:** write a decision-rights table ([[decision-rights]]): rows are recurring decisions, columns are who decides, who is consulted, the limit (dollars, job type) and the escalation rule. Example rows: quotes under a set amount from the price book (lead tech decides), purchases under a limit (office manager), schedule swaps (dispatcher), refunds (owner). Batch the true owner-only decisions into two fixed daily windows.
2. **Tooling:** a price book in the field-service app they already pay for so others can quote standard work; a shared schedule anyone authorized can edit; a simple approval queue (even a shared list) so the owner sees the backlog and its age.
3. **AI last:** a model can draft a quote from the price book and job notes for a human to approve, or summarize the day's decision queue. It does not hold decision rights; the table does.

## Traps

- **Delegating without limits:** "use your judgement" without a dollar or job-type limit leads to one bad call and the owner taking everything back.
- **The Taylorist fix:** concentrating more planning in the owner (or a new office manager who must approve everything) builds a second single server. Push decisions to where the information is.
- **Hiring before redesigning:** an assistant who must still ask the owner adds a hop, not capacity.
- **Ignoring service-time variance:** the \(c_s^2\) term matters. Splitting quotes into standard (fast, predictable) and custom (slow) streams cuts the wait even at the same load.

## Links

- In this set: [[speed-to-lead]], [[quote-to-cash]], [[tribal-knowledge-capture]], [[bottleneck-audit]], [[diagnostic-patterns-moc]]
- Elsewhere in the notes: [[kingman-formula]], [[team-channel-capacity]], [[decision-rights]], [[attenuators-and-amplifiers]], [[viable-system-model]], [[requisite-variety]], [[wip-limits]], [[bounded-rationality]]
- Not written yet: [[price-book]]

## Sources

- Kingman, J. F. C., "The single server queue in heavy traffic," Mathematical Proceedings of the Cambridge Philosophical Society 57(4), 1961.
- Beer, S., Brain of the Firm, Allen Lane, 1972.
- Ashby, W. R., An Introduction to Cybernetics, Chapman & Hall, 1956.
