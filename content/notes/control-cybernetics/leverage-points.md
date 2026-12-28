---
title: "Meadows's twelve leverage points rank interventions from tuning a parameter to changing the paradigm, and each maps to a part of a control loop"
date: 2026-12-26
description: "Parameters are the weakest place to intervene and goals and paradigms the strongest; read as control theory, the list climbs from gains and buffers through delays and loop structure to the reference signal and the modeler."
note: concept
up: "[[control-cybernetics-moc]]"
wikinames: ["Leverage points", "Places to intervene"]
tags: [meadows, leverage-points, system-dynamics, control, intervention]
---

## Math / physics anchor

Donella Meadows's 1999 essay lists twelve places to intervene, from least to most effective. The mapping to control elements is mine.

| # | Meadows | Control-theory element | Example |
|---|---|---|---|
| 12 | Constants, parameters, numbers | Parameter values (gains on fixed structure) | Raising the IT budget 3%; changing a service call fee |
| 11 | Sizes of buffers and stabilizing stocks, relative to flows | Capacitance (storage) | Spare laptops on the shelf; parts on the truck |
| 10 | Structure of material stocks and flows | Plant topology | Data center layout; one warehouse vs truck stock |
| 9 | Lengths of delays, relative to rate of change | Transport delay, phase lag | Monthly vs daily reporting; invoice lag |
| 8 | Strength of negative feedback loops | Negative loop gain | Automated alerting; callback tracking |
| 7 | Gain around driving positive loops | Positive loop gain | Referral loops; tech-debt compounding |
| 6 | Structure of information flows | Sensor placement, observation matrix C | Who sees the backlog; techs seeing job margin |
| 5 | Rules (incentives, punishments, constraints) | Constraints and control law | Change-approval rules; commission plans |
| 4 | Power to add, change, evolve or self-organize structure | Adaptive control, structure learning | Teams allowed to build their own tooling |
| 3 | Goals of the system | Reference signal (setpoint) | "Uptime" vs "business outcomes" |
| 2 | Mindset or paradigm the system arises from | The model class the designer believes in | "IT is a cost center" |
| 1 | Power to transcend paradigms | Model selection itself | Holding every model as provisional |

Meadows's own warning on 9: a system cannot respond to short-term changes when it has long-term delays. On 6, Meadows calls missing feedback one of the most common causes of malfunction.

**Worked number: why a delay (9) beats a buffer (11).** Under the textbook safety-stock model with independent daily demand, stock needed is \(z\,\sigma\sqrt{L}\), where \(\sigma\) is daily demand standard deviation and \(L\) the replenishment lead time in days. With \(z = 1.65\) (about 95% service), \(\sigma = 4\) units/day and \(L = 4\) days: \(1.65 \times 4 \times 2 = 13.2\) units. Cut lead time to 1 day and it drops to 6.6 units. Shortening the delay halves the buffer you have to buy (illustrative numbers).

## Organizational translation

- **12 vs 6 in corporate IS.** Leadership raises the incident-response headcount (a parameter). Incidents stay high because application teams never see their own incident counts (an information flow). Routing each incident back to the owning team's dashboard costs little and changes behavior; the headcount does not.
- **8: strengthening the correcting loop.** A change board that reviews failures monthly has a weak negative loop. Automated rollback on failed health checks is a strong one.
- **7: positive loops.** Tech debt compounds: workarounds create more workarounds. Lowering that gain (a fixed share of each sprint for debt) matters more than one big cleanup.
- **5 and 3.** A rule that every project needs architecture sign-off creates queues; changing the goal from "no bad designs" to "fast, reversible designs" changes which rules make sense.
- **4.** Letting teams provision their own environments within guardrails moves structure-building into the system. Shadow IT is the same power exercised without permission (see [[shadow-it]]).

## Where local businesses bleed money from this

- **Price as the only lever (12).** A plumbing shop raises its trip fee when margins slip, while the real leak is a 3-week invoice delay (9). Fix: invoice from the truck at job completion.
- **Information flow (6).** A dental office's hygienists never see the unscheduled-treatment list. Fix: print it on the daily huddle sheet so recall happens in the chair.

## Where the analogy breaks

Meadows herself wrote: "It is tentative and its order is slithery." The essay adds that every item has exceptions that move it up or down. The control mapping is cleanest for 12 to 6, which are loop parts. Points 5 to 1 involve people choosing goals and models, and no controller picks its own setpoint the way an organization does. My reading: the higher you go, the less the math helps you predict and the more it only helps you see.

## Links

- In this set: [[feed-forward-control]], [[phase-margin]], [[kalman-observability]], [[attenuators-and-amplifiers]], [[control-cybernetics-moc]]
- Elsewhere in the notes: [[feedback-delay-oscillation]], [[stocks-and-flows]], [[metrics-observability-goodhart]], [[cost-of-delay]], [[quote-to-cash]], [[theory-of-constraints]]
- Not written yet: [[shadow-it]], [[paradigm-audit]]

## Sources

- Donella Meadows, "Leverage Points: Places to Intervene in a System," The Sustainability Institute, 1999. Online at the Donella Meadows Project, https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/
