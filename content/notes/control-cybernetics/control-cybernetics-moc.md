---
title: "Control and cybernetics: how an organization senses, models and corrects itself, and where each step fails"
date: 2026-12-26
description: "A reading path through regulation, estimation, observability, delay and leverage, from Ashby and Beer to Kalman and Meadows, aimed at diagnosing real organizations."
note: moc
wikinames: ["Control and cybernetics", "Cybernetics MOC"]
tags: [moc, control, cybernetics, beer, kalman, meadows]
---

Part of [[taylor-shannon-moc|Taylor × Shannon]]. The question running through this theme: given an organization as a feedback loop, what does it have to see, model and do to hold its outcomes steady, and which of those is broken in the case in front of you?

## Reading order

**1. Regulation needs variety and a model**

- [[requisite-variety]] (existing): only response variety can absorb disturbance variety; the starting point for everything below.
- [[attenuators-and-amplifiers]]: in bits, balancing a regulator is subtraction; cut incoming variety with menus and forms, raise response variety with delegation and runbooks.
- [[good-regulator-theorem]]: the simplest optimal regulator picks its action as a function of the system's state; the slogan "every regulator is a model" overstates the proof, and the internal model principle is the sharp engineering version.

**2. The architecture of a self-regulating organization**

- [[viable-system-model]]: five functions repeated at every scale, plus an audit channel and an alarm channel; worked diagnoses of a 40-person IT department and a 12-person landscaping company.
- [[project-cybersyn]]: Chile 1971-73, the VSM built as a network; the communication layer worked, the binding constraints were outside the loop.

**3. Seeing the state**

- [[state-estimation]]: update beliefs like a Kalman filter; the weight on a status report is your model's variance over the sum of both variances.
- [[kalman-observability]]: two rank tests decide whether a state can be seen and whether it can be steered; a growing hidden state that no dashboard shows.

**4. Acting in time**

- [[feed-forward-control]]: act on the measured cause before the effect; accuracy is capped by the model, so pair it with feedback.
- [[phase-margin]]: delay spends stability margin; a correction loop calm on weekly data overshoots by half on monthly data in the worked example.
- [[damping-ratio]] (existing) and [[feedback-delay-oscillation]] (existing): the second-order and discrete-delay views of the same failure.

**5. Where to push**

- [[leverage-points]]: Meadows's twelve places to intervene, each mapped to a loop element, from parameters (weakest) to paradigms.

## Diagnostic use

My reading: for a client engagement, walk the list in this order. Is anything sensing the state that matters (observability)? Is the signal weighted sensibly (estimation)? How old is it when acted on (phase margin)? Are known disturbances acted on early (feedforward)? Does the regulator have enough responses (variety)? Which VSM function is missing? Then pick the highest leverage point you can actually reach.

## Sibling themes

- [[flow-queues-moc]]: queues, WIP and delay as stocks and flows.
- [[signal-measurement-moc]]: separating signal from noise before you act on it.
- [[org-design-moc]]: structure, decision rights and cognitive load.
- [[isomorphisms-moc]]: the effort/flow analogies that make the control math transferable.
- [[diagnostic-patterns-moc]]: the local-business playbook these ideas feed.

## Open questions

- Can Beer's actuality/capability/potentiality indices be computed cheaply for a small trades business from the field-service software it already has?
- How should process noise \(Q\) be set for a team's status reports, and can it be estimated from a year of predicted-vs-actual dates?
- Is there a usable "delay budget" rule for organizations, analogous to a minimum phase margin, that predicts when adding a review layer will make a loop ring?
- Which unobservable-and-growing states (the non-detectable modes) show up most often in Treasure Valley trades and dental offices?
- Where does the good regulator theorem's homomorphism stop being useful: how coarse can a dispatcher's or office manager's mental model be before outcomes degrade measurably?
