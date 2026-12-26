---
title: "A metric is a projection of the system's state, not the state; steer hard on it and the projection stops tracking the state"
date: 2026-12-26
note: concept
pillar: "Statistical signal vs. noise"
tags: [goodhart, observability, controllability, kalman, metrics, incentives]
up: "[[taylor-shannon-moc]]"
wikinames: ["Metrics and observability"]
---

## Math / physics anchor

- **State-space model:** xₜ₊₁ = A·xₜ + B·uₜ, yₜ = C·xₜ. x is the full state, u the levers, y what you measure.
- **Observability (Kalman, 1960):** the state can be reconstructed from the output history iff rank [C; CA; CA²; …; CAⁿ⁻¹] = n. Any state direction in the null space of that matrix leaves no trace in y, ever.
- **Controllability:** every state is reachable from the inputs iff rank [B, AB, A²B, …, Aⁿ⁻¹B] = n.
- **Goodhart's law (1975):** "Any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes." Marilyn Strathern's 1997 paraphrase is the familiar one: "When a measure becomes a target, it ceases to be a good measure."
- **Multitask incentives (Holmström & Milgrom, 1991):** when some tasks are measurable and others are not, strong incentives on the measured ones pull effort away from the unmeasured ones.
- **My framing:** in state-space terms, Goodhart says C is not fixed. Once y is rewarded, the people inside the system change how their actions map to y, so the old regularity between y and the true state breaks. Treat this as a useful way to think, not an established theorem.

## Organizational translation

- **A dashboard is a C matrix.** Tickets closed, story points, uptime % and cost per user are each one row. States that never show up in any row include tech debt, key-person dependency, documentation rot and customer trust. If those drive future performance, the dashboard is not observable for the modes that matter.
- **Levers are a B matrix.** Budget, headcount, priority calls and policy are your inputs. Some states, such as architectural coupling or a team's working norms, can't be moved by those inputs on a quarterly horizon. Setting a quarterly target on them asks for an uncontrollable state.
- **Goodhart in corporate IS:**
  - Mean-time-to-resolve target: incidents get closed early and reopened as new tickets.
  - Velocity target: story-point estimates inflate.
  - Uptime target: the definition quietly excludes "planned maintenance."
  - Cost-per-ticket target: work shifts into channels that aren't ticketed.
- **Defenses that follow from the math:**
  - Pair metrics so gaming one moves its partner the wrong way (closure rate with reopen rate, velocity with escaped defects).
  - Add independent measurement channels so more state directions become visible.
  - Inspect directly on a schedule to re-estimate the hidden states the dashboard can't see.
  - Separate metrics used for learning from metrics tied to reward.

## Where local businesses bleed money from this

- **The owner sees only the bank balance.** Many small contractors read one number: cash in the account. Many job types (service calls, installs, maintenance agreements) feed that one output, so the per-job margin is unobservable. A job type that loses money can run for years because nothing in y separates it from the profitable ones.
  - *Fix:* add rows to C. Tag every job with its type, hours and parts in the field software, so margin by job type becomes visible each month.
- **Commission on ticket size.** Pay techs on revenue per ticket and tickets grow: more parts replaced, fewer cheap fixes. Customer trust is an unmeasured state, so the damage shows up months later as weak reviews and maintenance agreements that don't renew.
  - *Fix:* pair the metric (revenue per ticket with callback rate and agreement renewals), and ride along on a few jobs each quarter to check what the numbers can't see.
- **Dental production targets.** A daily production goal pushes overbooking and short hygiene visits. The goal is met while no-shows and patient churn rise outside the dashboard.
  - *Fix:* report production next to cancellation rate and recall completion, and keep the reward off any single one of them.

Numbers here are illustrative, not measured.

## Suggested cross-links

- In this set: [[tampering-doubles-variance]], [[requisite-variety]], [[feedback-delay-oscillation]], [[cross-domain-translation-table]]
- Nodes to build next: [[goodharts-law]], [[campbells-law]], [[kalman-observability]], [[principal-agent-problem]], [[paired-metrics]], [[state-estimation]]
