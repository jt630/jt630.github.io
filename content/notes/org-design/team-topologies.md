---
title: "Four team types and three interaction modes are a vocabulary for choosing where coupling is tight, where it is a contract, and where it is temporary"
date: 2026-12-26
description: "Team Topologies gives a small set of team shapes and ways teams interact, which map cleanly onto coupling strength and impedance matching between teams."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Team Topologies", "Team types", "Interaction modes"]
tags: [team-topologies, skelton-pais, coupling, impedance, platform, org-design]
---

## Math / physics anchor

Matthew Skelton and Manuel Pais, *Team Topologies* (2019). The authors' key-concepts page defines:

**Four team types**
- **Stream-aligned:** "aligned to a flow of work from (usually) a segment of the business domain."
- **Enabling:** "helps a Stream-aligned team to overcome obstacles. Also detects missing capabilities."
- **Complicated subsystem:** for areas "where significant mathematics/calculation/technical expertise is needed."
- **Platform:** provides "a compelling internal product to accelerate delivery by Stream-aligned teams."

**Three interaction modes**
- **Collaboration:** "working together for a defined period of time to discover new things."
- **X-as-a-Service:** "one team provides and one team consumes something 'as a Service'."
- **Facilitating** (the site calls it facilitation): "one team helps and mentors another team."

My reading, as coupling and impedance:

| Mode | Coupling | Circuit picture | Cost |
|---|---|---|---|
| Collaboration | Tight, high bandwidth | Two stages wired directly, sharing state | Both teams' cognitive load rises; meant to be temporary |
| X-as-a-Service | Loose, through a contract | Matched impedance at a defined port: power transfers without reflection | Provider must keep the interface stable and documented |
| Facilitating | Temporary, decaying | A pulse that leaves the receiver changed, then disconnects | Enabling team time, and a planned exit |

Worked number (illustrative): 6 stream-aligned teams each need something from 4 specialist groups (security, data, deployment, monitoring). Direct coordination has up to \(6 \times 4 = 24\) channels. Put the four specialties behind one platform with a self-service interface and the channels drop to \(6 + 4 = 10\): each stream team talks to the platform, each specialty contributes to it. This is the same move as a bus in a wiring harness, trading a mesh for a hub with a standard connector.

## Organizational translation

- **Default to stream-aligned.** Most teams should own a flow end to end. The other three types exist to reduce stream-aligned teams' load, not to be destinations in a ticket queue.
- **Interaction mode as an explicit, time-boxed choice.** Two teams collaborating forever is a merger in denial; a platform no one can use without meetings is collaboration pretending to be a service.
- **Mode mismatch is the common failure.** A provider team that thinks it offers X-as-a-Service while consumers still need hand-holding produces reflections: tickets, escalations, workarounds ([[shadow-it]]).
- **[[cognitive-load]] is the sizing constraint.** The key-concepts page puts it as "overloaded teams make poor decisions and move slowly."

## Where local businesses bleed money from this

Small firms have one team, but the same shapes appear as roles.

- **The owner as a permanent collaboration partner.** Every crew lead needs the owner for pricing, parts and customer issues, so the owner is wired directly into every job. Fix: turn pricing and parts ordering into a service (price book, standing supplier accounts) the leads use without calling. See [[owner-bandwidth]].
- **The outside IT person as a mystery subsystem.** A dental practice's IT contractor is the only one who understands the imaging server and gets called for everything. Fix: treat the contractor as an enabling team with an exit: a one-page runbook for the five most common calls, written during the next visit.

## Where the analogy breaks

Impedance matching in circuits is a precise condition (source and load impedances conjugate). "Matched" between teams has no number; it is a judgment about whether requests flow without rework. The four types are a taxonomy, not a law, and real teams straddle them. The book's evidence base is practitioner experience rather than controlled studies. My reading: its value is the shared vocabulary, which turns "these teams don't work well together" into "these teams are in the wrong mode."

## Links

- In this set: [[inverse-conway-maneuver]], [[conways-law]], [[cognitive-load]], [[modularity]], [[galbraith-information-processing]], [[shadow-it]]
- Elsewhere in the notes: [[conway-coupling-normal-accidents]], [[effort-and-flow]], [[transformers-and-gyrators]], [[generalized-resistance]], [[owner-bandwidth]]
- Not written yet: [[platform-as-product]]

## Sources

- Matthew Skelton and Manuel Pais, *Team Topologies: Organizing Business and Technology Teams for Fast Flow*, IT Revolution, 2019.
- Team Topologies, "Key Concepts." https://teamtopologies.com/key-concepts
