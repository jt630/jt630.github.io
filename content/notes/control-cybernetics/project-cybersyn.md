---
title: "Project Cybersyn showed that a fast information network can carry an organization through a crisis, and that no information system fixes problems outside its loop"
date: 2026-12-26
description: "Chile's 1971-73 attempt to run nationalized industry with Beer's cybernetics got the communication layer and exception reporting right, was never finished, and could not touch inflation, credit or politics."
note: concept
up: "[[control-cybernetics-moc]]"
wikinames: ["Project Cybersyn", "Cybersyn"]
tags: [cybersyn, beer, chile, cybernetics, history, viable-system-model]
---

## Math / physics anchor

Cybersyn was the [[viable-system-model]] built as hardware and software for a national economy. Its parts map onto control elements:

- **Cybernet:** the sensor and actuator network, built on telex machines rather than computers at each site. Medina reports that the state telecom company had 400 telex machines in storage, bought in the 1960s and never installed.
- **Cyberstride:** the estimator. Each nationalized enterprise was studied to pick the production indicators to track and their acceptable ranges. The software used Bayesian statistical forecasting to judge whether new data showed a linear trend, an exponential trend, a step change, or a one-off anomaly, and revised its predictions as data arrived. That is state estimation with model selection (see [[state-estimation]]).
- **The opsroom:** the System 5 display, designed, in Beer's words as Medina reports them, as a control machine of "men and artifacts in symbiotic relationship," with interfaces that did not need keyboard skills.
- **CHECO:** an economic simulator meant as a laboratory for testing long-term policy, the System 4 component.

**Worked number.** During the October 1972 truck owners' strike, about 20 telex machines ran in the industrial command center and Beer estimated about 2,000 messages a day. That is about \(2000 / 20 = 100\) messages per machine per day, roughly 8 per machine-hour over a 12-hour day. My reading: the throughput that mattered was not computation but a low-latency channel from Arica to Punta Arenas that bypassed normal ministry hierarchy, functionally an [[viable-system-model|algedonic channel]] for the whole country.

## Timeline (from Medina)

- July 1971: Fernando Flores, 28, at the state development corporation, writes to Stafford Beer.
- November 1971: Beer arrives in Chile.
- March 1972: the project (first called Cyberstride) is renamed Cybersyn; the team grows from 10 to 35 people.
- October 1972: the strike; the network routes fuel, raw materials and transport and tracks which roads are open.
- Late 1972: Allende visits the opsroom prototype in Santiago.
- September 11, 1973: the coup ends the government. Allende had asked to move the opsroom to the presidential palace; it never got there.

## What it got right

- **Exception reporting over full reporting.** Watching a few indicators per plant against ranges, and flagging only significant departures, is attenuation done properly (see [[attenuators-and-amplifiers]]). The center did not try to absorb every plant's variety.
- **The network was the valuable part.** The telex layer proved most useful in the crisis. Cheap, existing technology wired for fast lateral communication did more than the mainframe.
- **Design for the operator.** The opsroom was built for decision-makers who did not type.
- **Worker modeling, in intent.** Beer argued that workers should build the plant models: in Medina's quotation, "There is no-one better qualified to model a plant."

## What failed or was never tested

- **Never finished.** Medina's book frames it as a system that was not fully realized; most of the design was not tested in steady-state operation.
- **The binding constraints were outside the loop.** Runaway inflation, no foreign credit, falling copper prices, black-market hoarding and the threat of violence were not variables Cybersyn could sense or move. Flores concluded it could not regulate the size and scope of the country's problems. In [[kalman-observability]] terms, the states that mattered most had no column in its B matrix.
- **Legitimacy.** Opposition critics called it government surveillance. Beer's stated aim of devolving power and the critics' reading of central control came from the same diagram; which one you got depended on who held the levers.
- **Worker participation as achieved** is not documented in the sources I read.

## Organizational translation

My reading: an ERP or "single pane of glass" project repeats Cybersyn's lesson. The dashboard (opsroom) gets the attention; the exception logic (Cyberstride) and the communication paths (Cybernet) deliver most of the value; and none of it fixes a pricing, funding or political problem the system cannot see.

## Where local businesses bleed money from this

- **Buying the dashboard first.** A multi-location dental group buys a BI tool before agreeing which five numbers per office matter and what range is normal. Fix: define indicators and ranges on paper first.
- **Group text as Cybernet.** Crews coordinating in one shared channel during a storm are the cheap, effective layer. Fix: formalize that channel before buying software.

## Where the analogy breaks

Cybersyn is history, not an experiment with a control group. Its short life and violent end mean we cannot separate design flaws from circumstances.

## Links

- In this set: [[viable-system-model]], [[attenuators-and-amplifiers]], [[state-estimation]], [[kalman-observability]], [[control-cybernetics-moc]]
- Elsewhere in the notes: [[requisite-variety]], [[metrics-observability-goodhart]], [[shadow-it]], [[never-automate-noise]]
- Not written yet: [[exception-reporting-design]]

## Sources

- Eden Medina, *Cybernetic Revolutionaries: Technology and Politics in Allende's Chile*, MIT Press, 2011. Book page: https://sts-program.mit.edu/book/cybernetic-revolutionaries-technology-and-politics-in-allendes-chile/
- Eden Medina, "Project Cybersyn: Chile's Radical Experiment in Cybernetic Socialism," The MIT Press Reader, 2023 (adapted from the book), https://thereader.mitpress.mit.edu/project-cybersyn-chiles-radical-experiment-in-cybernetic-socialism
- Stafford Beer, *Brain of the Firm*, 2nd ed., Wiley, 1981 (Beer's own account of the Chile work).
