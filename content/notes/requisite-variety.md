---
title: "Only variety absorbs variety: a controller with fewer responses than its disturbances cannot hold outcomes steady"
date: 2026-12-26
note: concept
pillar: "Management cybernetics and requisite variety"
tags: [requisite-variety, ashby, beer, viable-system-model, cybernetics]
up: "[[taylor-shannon-moc]]"
wikinames: ["Requisite variety"]
---

## Math / physics anchor

- **Ashby's law of requisite variety (1956):** measuring variety in logarithmic units (bits), V(O) ≥ V(D) − V(R), where D is the set of disturbances, R the regulator's distinct responses and O the outcomes. In entropy form, H(O) ≥ H(D) − H(R). To hold the outcome to one value, the regulator needs at least as much variety as the disturbances.
- **Worked number:** 200 distinct incident types (log₂ 200 ≈ 7.6 bits) against 32 distinct runbook responses (5 bits). V(O) ≥ 2.6 bits, so at least 2^2.6 ≈ 6 distinguishable outcome classes remain. You cannot guarantee "resolved to standard" for every incident, however disciplined the team.
- **Conant–Ashby good regulator theorem (1970):** every good regulator of a system must be a model of that system. The regulator's internal states must map onto the states it controls.

## Organizational translation

- **Taylor moved variety upward.** Scientific management stripped response variety from the worker and concentrated it in the planning department. That holds when V(D) on the shop floor is low. When disturbances multiply, the planners become the bottleneck regulator with too few states.
- **Beer's Viable System Model (1972):** the environment has more variety than operations, and operations have more than management. Balance comes from two devices:
  - **Attenuators** reduce incoming variety: service catalogs, intake forms, standard products, SLAs, "we don't support that."
  - **Amplifiers** raise response variety: delegated authority, self-service, runbooks, training, APIs.
  - Its five subsystems: S1 operations, S2 coordination between operational units, S3 internal control and resource allocation (S3* audit), S4 intelligence about the environment and future, S5 policy and identity.
- **Corporate IS case:** a central IT group with a 40-item service catalog faces several hundred kinds of request. It can attenuate (force requests into the catalog) or amplify (push decision rights and tooling to the business units). Attenuation alone leaves unmet variety. My reading: shadow IT is that unmet variety reappearing outside the regulator, so banning it without adding response variety doesn't reduce it.
- **Good regulator in practice:** a steering committee that has no working model of how the systems actually behave cannot regulate them, only approve or deny. The fidelity of its dashboards and architecture maps bounds the fidelity of its control.

## Where local businesses bleed money from this

- **The retiring owner is the only regulator with enough variety.** In a family HVAC company the founder knows every odd system in town and techs phone in when a job doesn't fit the pattern. The good regulator theorem says the model has to live somewhere, and here it lives in one head. When the owner is on vacation or retires, V(R) drops and callbacks and second visits go up. Each repeat visit is a truck roll that can't be billed.
  - *Fix:* raise the techs' response variety before the owner leaves. Record the owner talking through jobs and turn the recordings into searchable checklists for the common unusual cases.
- **The front-desk script is too small for the calls.** A dental office gives reception a script for booking, cancelling and confirming. Callers also bring insurance questions, emergencies, billing disputes and new-patient questions. Everything off-script becomes "someone will call you back," which is a queue that new patients leave.
  - *Fix:* attenuate the routine variety (online booking, an insurance page that answers the top questions) and amplify the desk (written authority to waive or adjust fees up to a set amount, a decision tree for emergencies).

Numbers here are illustrative, not measured.

## Suggested cross-links

- In this set: [[team-channel-capacity]], [[metrics-observability-goodhart]], [[conway-coupling-normal-accidents]], [[cross-domain-translation-table]]
- Nodes to build next: [[viable-system-model]], [[good-regulator-theorem]], [[attenuators-and-amplifiers]], [[shadow-it]], [[decision-rights]], [[project-cybersyn]]
