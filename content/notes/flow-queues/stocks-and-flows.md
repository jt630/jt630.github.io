---
title: "Every backlog, balance and skill pool is an integral, so it lags its flows and cannot be changed by decree"
date: 2026-12-26
description: "A stock is the accumulated difference between inflow and outflow; stocks are the capacitors of an organization and explain why it responds slowly."
note: concept
up: "[[flow-queues-moc]]"
wikinames: ["Stocks and flows", "Bathtub dynamics"]
tags: [system-dynamics, stocks, flows, forrester, meadows, capacitance]
---

## Math / physics anchor

$$
S(t) = S(0) + \int_0^t \big(\text{inflow}(s) - \text{outflow}(s)\big)\,ds, \qquad \frac{dS}{dt} = \text{inflow} - \text{outflow}
$$

Forrester's *Industrial Dynamics* (1961) built whole firms from two primitives: levels (stocks) and rates (flows). Meadows' *Thinking in Systems* (2008) puts it as a bathtub: the water level changes only through the tap and the drain, and it changes gradually even when you turn the tap hard.

**Capacitor anchor.** A capacitor's charge is the integral of current, \(q = \int i\,dt\), and its voltage is \(v = q/C\). Stocks play this role in an organization: backlog, cash, trained staff, inventory, customer trust. They store the effect of past flows and smooth out short pulses. See [[generalized-capacitance]].

**First-order drain.** If outflow is proportional to the stock, \(\text{outflow} = S/\tau\), then \(dS/dt = I - S/\tau\), with equilibrium \(S^* = I\tau\) (which is [[littles-law]] again) and a time constant \(\tau\): after a step in inflow the stock covers 63% of the gap in one \(\tau\).

**Worked number (illustrative).** A shop hires a technician every four months (0.25 a month) and techs stay 32 months on average. Equilibrium headcount is \(0.25 \times 32 = 8\). Doubling the hiring rate does not give 16 techs next quarter; it moves headcount toward 16 with a 32-month time constant.

## Organizational translation

- **Backlogs are stocks, not snapshots.** A ticket backlog grows whenever arrivals exceed closures, by exactly the difference. Arguing about the backlog without looking at both rates is arguing about the water level without looking at the tap or the drain.
- **Skill pools drain silently.** Senior staff leaving is an outflow; onboarding is a slow inflow with a delay. A team can look fully staffed by headcount while its stock of people who know the payroll system has fallen to one ([[tribal-knowledge-capture]]).
- **Trust and reputation.** Meadows treats these as stocks too: they fill slowly through many small inflows and can drain fast. My reading: an IT department's credibility with the business behaves this way; one bad outage drains what months of quiet reliability filled.
- **Why reorgs disappoint.** A reorg changes flows (who talks to whom) but the stocks (relationships, know-how, the backlog) carry over, so results lag the announcement by the stocks' time constants.

## Where local businesses bleed money from this

- **Unbilled work as a stock (illustrative).** An HVAC shop completes 8 jobs a week and the office invoices 6. The unbilled stock grows by 2 jobs a week, so after 10 weeks 20 extra jobs, about $24,000 at $1,200 a job, are sitting unbilled. Nobody decided this; it is the integral of a small rate gap.
  - *Fix:* track the stock weekly (jobs complete minus jobs invoiced) and make invoicing a step of closing the job, so outflow equals inflow by construction. See [[quote-to-cash]].
- **Seasonal cash (illustrative).** A landscaper's cash stock fills in summer and drains all winter. Owners who look only at this month's revenue (a flow) are surprised every February.
  - *Fix:* forecast the cash stock week by week through the off-season, not just the revenue flow.

## Where the analogy breaks

- A capacitor stores one conserved quantity. Trust or morale are not conserved, are not measured in units, and can change through channels that are not obvious flows.
- Real drains are rarely proportional to the stock; outflows can saturate (an office that can invoice at most 6 jobs a week regardless of backlog), which makes the dynamics nonlinear.
- Stocks measured by proxy (headcount for skill) can hide the real level. The model is only as good as the choice of what counts as the stock.

## Links

- In this set: [[littles-law]], [[supply-line]], [[bullwhip-effect]], [[beer-distribution-game]], [[wip-limits]], [[flow-queues-moc]]
- Elsewhere in the notes: [[generalized-capacitance]], [[feedback-delay-oscillation]], [[leverage-points]], [[cross-domain-translation-table]], [[tribal-knowledge-capture]], [[quote-to-cash]]
- Not written yet: [[stock-measurement-proxies]]

## Sources

- Jay W. Forrester, *Industrial Dynamics*, MIT Press, 1961.
- Donella H. Meadows, *Thinking in Systems: A Primer*, Chelsea Green, 2008.
- John D. Sterman, *Business Dynamics: Systems Thinking and Modeling for a Complex World*, Irwin/McGraw-Hill, 2000.
