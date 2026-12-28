---
title: "A system copies the communication graph that built it; tight coupling plus complex interactions makes failure a property of the design"
date: 2026-12-26
note: concept
pillar: "Socio-technical topology and coupling"
tags: [conways-law, team-topologies, perrow, coupling, impedance, graph-theory]
up: "[[taylor-shannon-moc]]"
wikinames: ["Conway's law and coupling"]
---

## Math / physics anchor

- **Conway (1968):** organizations that design systems "are constrained to produce designs which are copies of the communication structures of these organizations." Conway framed it as a structure-preserving mapping (homomorphism) between the system's component graph and the organization's communication graph.
- **Channel count:** n people have n(n − 1)/2 possible pairwise channels: 10 for 5 people, 45 for 10, 190 for 20. This quadratic growth sits under Brooks's law (1975): adding people to a late software project makes it later.
- **Coupling as a graph cut:** put components in a dependency matrix (design structure matrix) and assign them to teams. Coordination load scales with the weight of dependency edges that cross team boundaries. Choosing team boundaries is a graph-partitioning problem: minimize the cut subject to a cap on each team's load.
- **Impedance at boundaries:** reflection coefficient Γ = (Z_L − Z_S)/(Z_L + Z_S); the fraction of power reflected is |Γ|². A matched boundary passes energy; a mismatched one bounces it back.
- **Perrow's grid (1984):** interactions run from linear to complex; coupling runs from loose to tight. Tight coupling means time-dependent processes, fixed sequences and little slack. Mechanical analogue: a stiff chain transmits a shock end to end, while compliance (slack) absorbs it.
- **Evidence:** MacCormack, Rusnak & Baldwin (2012) compared matched pairs of products and found loosely coupled organizations (distributed open-source teams) produced measurably more modular code than tightly coupled firms.

## Organizational translation

- **Team Topologies (Skelton & Pais, 2019):** four team types (stream-aligned, platform, enabling, complicated-subsystem) and three interaction modes (collaboration, X-as-a-Service, facilitating), with team cognitive load as the binding limit. The inverse Conway maneuver: draw the team boundaries you want the architecture to have, and let Conway's law work for you.
- **Shared database, five teams:** every schema change becomes a synchronous five-team event. That is a dense cut across team boundaries, and it shows up as meetings.
- **Monthly release train:** unrelated changes ship in one fixed sequence with little slack. In Perrow's terms that is tight coupling added on purpose. One failing change holds or rolls back the others.
- **Impedance mismatch between teams:** a team that ships weekly batches feeds a team that works in continuous flow, or one team's tickets arrive in a format the other can't act on. The mismatch reflects back as clarification loops, rework and queues. Matching means an explicit interface contract (X-as-a-Service), a buffer, or aligned batch sizes.
- **Perrow's lever:** in the complex and tightly coupled quadrant, adding safety devices adds components and interactions, so it can raise risk. The better levers are less coupling (slack, asynchronous interfaces, feature flags, bulkheads) or fewer interactions (fewer shared components).

## Where local businesses bleed money from this

- **Paper tickets retyped into QuickBooks.** HVAC techs write job notes on paper at the end of the day; office staff retype them into accounting. The two sides have different formats and different timing (an end-of-day batch against continuous invoicing), so the boundary reflects work back: the office calls techs to read handwriting, parts go unbilled, and invoices go out a week late. If 1 in 20 billable lines never makes it from paper to invoice, 5% of parts and labor revenue is gone, and the batch delay adds days to collection.
  - *Fix:* match at the source. The tech fills one digital job record on site that flows straight into the invoice, so nothing is retyped.
- **One office manager in the middle of everything.** In a small contractor, one person schedules, orders parts and invoices. Every job passes through that person in a fixed sequence with no slack, which is Perrow's tight coupling. A sick week stops scheduling, purchasing and billing at once.
  - *Fix:* add slack and loosen the coupling: cross-train a second person on each function, and let customers book and pay without going through the office.
- **Subs on a fixed sequence.** A builder schedules framing, rough-in, inspection and drywall back to back. One late inspection pushes every trade, and crews get pulled to other jobs.
  - *Fix:* buffers between trades that depend on outside events, and a shared schedule each sub can see.

Numbers here are illustrative, not measured.

## Suggested cross-links

- In this set: [[team-channel-capacity]], [[requisite-variety]], [[cross-domain-translation-table]]
- Nodes to build next: [[conways-law]], [[inverse-conway-maneuver]], [[team-topologies]], [[normal-accidents]], [[design-structure-matrix]], [[brooks-law]], [[cognitive-load]], [[modularity]]
