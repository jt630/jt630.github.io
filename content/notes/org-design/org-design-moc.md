---
title: "Org Design: Map of Content"
date: 2026-12-26
description: "Organizations as computation and communication structures: limited minds, limited attention, and team boundaries that shape what gets built and how fast decisions close."
note: moc
wikinames: ["Org design", "Organization design MOC"]
tags: [org-design, moc, bounded-rationality, conways-law, team-topologies]
---

This theme treats an organization as a network of limited processors connected by limited channels. Each note takes one constraint (computation, attention, communication paths, working memory, decision latency) and asks what structure works within it. It is the structural companion to [[taylor-shannon-moc|Taylor × Shannon]]: that theme covers the signals and loops, this one covers the boxes and wires.

## Reading order

**1. Limited minds**
- [[bounded-rationality]]: every decision maker optimizes under a computation budget; the org chart is a scheme for rationing it.
- [[satisficing]]: an aspiration level is a stopping rule, and with a real search cost the optimal rule looks like satisficing (with the 1/e secretary result as a comparison).
- [[attention-economy]]: information consumes attention, so adding unfiltered information lowers what people actually receive.
- [[cognitive-load]]: working memory holds about four chunks; cut extraneous load before asking anyone to own more.

**2. Structure as an answer to uncertainty**
- [[galbraith-information-processing]]: match processing capacity to task uncertainty by reducing the need (slack, self-contained tasks) or raising capacity (vertical systems, lateral relations), with a symptom-to-strategy table.
- [[decision-rights]]: who closes which loop; each approval hop adds delay, with a template for owner, office manager and lead tech.
- [[shadow-it]]: variety the official system cannot absorb reappears outside it; amplify, attenuate, or at least make it visible.

**3. Teams and the things they build**
- [[brooks-law]]: adding people late adds ramp-up and quadratic coordination cost faster than capacity, with a worked 5-to-8 example and its crossover.
- [[conways-law]]: a system's interfaces can only run where its builders communicate (a graph homomorphism), and the mirroring evidence.
- [[inverse-conway-maneuver]]: choose team boundaries to minimize the cut of the architecture you want, and the risks of doing it fast.
- [[modularity]]: stable subassemblies with hidden insides (Simon's watchmakers, Parnas, Baldwin and Clark) cap how far a change or interruption spreads.
- [[team-topologies]]: four team types and three interaction modes as a vocabulary for tight coupling, contracts and temporary help.

## How this connects

- Back to the hub: [[taylor-shannon-moc]], [[cross-domain-translation-table]], [[conway-coupling-normal-accidents]], [[team-channel-capacity]], [[requisite-variety]].
- Sibling themes: [[flow-queues-moc]] (queues behind every approval), [[control-cybernetics-moc]] (who regulates what), [[signal-measurement-moc]] (what the boxes can observe), [[isomorphisms-moc]] (coupling and impedance as physics), [[diagnostic-patterns-moc]] (where this shows up in a Boise shop).

## Open questions

- Can Galbraith's required-versus-available processing be measured in a small business with a week of message and ticket counts, well enough to compute a utilization?
- Is there a usable proxy for propagation cost in a non-software business (how many people a change to one form or price touches)?
- Where is the crossover in [[brooks-law]] for trades work, which is far more partitionable than software?
- Does pushing decision rights down raise error rates enough to offset the latency gain, and what review cadence keeps both in check?
- How does one inventory [[shadow-it]] in a 10-person firm without making staff defensive?
