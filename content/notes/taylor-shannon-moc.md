---
title: "Taylor × Shannon: Map of Content"
date: 2026-12-26
note: moc
tags: [moc, scientific-management, information-theory, cybernetics, system-dynamics]
wikinames: ["Taylor × Shannon", "Taylor and Shannon"]
---

**Thesis.** Taylor (1911) treated the firm as a production process to be optimized by measurement. Shannon (1948) gave the mathematics of moving information through a finite, noisy channel. Put together, management is a control problem whose limits are set by five things: channel capacity, variety, delay, noise and topology. Each pillar below owns one of those limits.

## The bridge: Taylor's system as a communication channel

- Taylor's planning department wrote an instruction card for each job; the worker executed it. In Shannon's terms that is one encoder (planning) sending to many decoders (workers) over a narrow channel (the card), with the worker's local knowledge deliberately discarded.
- The design works when the environment is low-entropy: repeatable tasks, few disturbances. The card only has to carry a few bits.
- It breaks when the disturbances have more variety than the card can encode or the planners can process. That failure is the subject of every pillar below.

## Pillar 1: Information processing and bounded rationality (Galbraith, Simon)

Structure exists to match an organization's information-processing capacity to the uncertainty of its tasks. Decision-makers have finite attention, so they satisfice.

- [[team-channel-capacity|A team's decision throughput has a hard ceiling]]
- Key ideas: Galbraith's uncertainty gap (information required − information possessed) and his four design responses; Simon's satisficing; attention as the scarce input.

## Pillar 2: Management cybernetics and requisite variety (Beer, Ashby)

A regulator can only hold an outcome steady if it can produce as many distinct responses as the environment produces distinct disturbances.

- [[requisite-variety|Only variety absorbs variety]]
- Key ideas: Ashby's law; Conant–Ashby good regulator theorem; Beer's Viable System Model with its attenuators and amplifiers.

## Pillar 3: System dynamics and feedback delays (Forrester, Meadows)

Stocks, flows and delayed feedback generate behavior over time. Delay plus aggressive correction produces oscillation without anyone making a mistake in isolation.

- [[feedback-delay-oscillation|Delay inside a feedback loop turns correction into oscillation]]
- Key ideas: bullwhip effect; the supply line; Meadows' leverage point on delays.

## Pillar 4: Statistical signal vs. noise (Deming, Goodhart)

Most variation in a stable process is common-cause noise. Reacting to it adds variance. Steering hard on a metric degrades the metric.

- [[tampering-doubles-variance|Adjusting a stable process after each result increases its variance]]
- [[metrics-observability-goodhart|A metric is a projection of the state, not the state]]
- Key ideas: Shewhart control limits; Deming's funnel and red bead experiments; Goodhart's law; Kalman observability.

## Pillar 5: Socio-technical topology and coupling (Conway, Team Topologies, Perrow)

The communication graph of the people shapes the dependency graph of the system they build. Tight coupling plus complex interactions makes some failures inevitable.

- [[conway-coupling-normal-accidents|A system copies the communication graph that built it]]
- Key ideas: Conway's law and the inverse Conway maneuver; team types and interaction modes; Perrow's coupling × interaction grid.

## Reference node

- [[cross-domain-translation-table|Cross-domain translation table]]: physics and math concepts mapped to corporate IS realities.

## Primary sources (reading spine)

- F. W. Taylor, *The Principles of Scientific Management* (1911)
- C. E. Shannon, "A Mathematical Theory of Communication" (1948)
- H. A. Simon, *Administrative Behavior* (1947); "Designing Organizations for an Information-Rich World" (1971)
- J. R. Galbraith, *Designing Complex Organizations* (1973); "Organization Design: An Information Processing View" (1974)
- W. R. Ashby, *An Introduction to Cybernetics* (1956); Conant & Ashby, "Every Good Regulator of a System Must Be a Model of That System" (1970)
- S. Beer, *Brain of the Firm* (1972)
- J. W. Forrester, *Industrial Dynamics* (1961); D. H. Meadows, "Leverage Points" (1999), *Thinking in Systems* (2008)
- W. A. Shewhart, *Economic Control of Quality of Manufactured Product* (1931); W. E. Deming, *Out of the Crisis* (1982)
- C. Goodhart (1975); R. E. Kalman (1960)
- M. Conway, "How Do Committees Invent?" (1968); C. Perrow, *Normal Accidents* (1984); M. Skelton & M. Pais, *Team Topologies* (2019)

## Open questions (candidate next nodes)

- Rate–distortion for delegation: how much decision fidelity do you lose per bit of reporting you cut?
- Is a reorg a change of basis (same dynamics, new coordinates) or a change of the system matrix A?
- Where does an LLM sit in this frame: a cheap encoder that raises B but can lower S/N?
