---
title: "A team's decision throughput has a hard ceiling; loading past it buys errors and waiting, not output"
date: 2026-12-26
note: concept
pillar: "Information processing and bounded rationality"
tags: [channel-capacity, queueing, galbraith, simon, bounded-rationality]
up: "[[taylor-shannon-moc]]"
wikinames: ["Team channel capacity"]
---

## Math / physics anchor

- **Shannon–Hartley:** C = B·log₂(1 + S/N) bits per second. The noisy-channel coding theorem says any rate R < C can be sent with arbitrarily low error. For R > C, the error rate is bounded away from zero whatever coding you use.
- **Hick–Hyman law:** decision time T = a + b·H, where H is the entropy of the choice (log₂(n + 1) for n equally likely options in Hick's form). Human choice costs time per bit.
- **Kingman's approximation (G/G/1 queue):** Wq ≈ (ρ/(1 − ρ)) · ((cₐ² + cₛ²)/2) · τₛ, with utilization ρ = λ/μ. The ρ/(1 − ρ) factor is 4 at 80% utilization, 9 at 90%, 19 at 95%.
- **Little's law:** L = λW. Items in the system = arrival rate × time in system.
- **Data processing inequality:** for a chain X → Y → Z, I(X;Z) ≤ I(X;Y). A relay can lose information but never add it.

## Organizational translation

- **Galbraith (1973, 1974):** uncertainty is the gap between the information a task requires and the information the organization has. Design either lowers the processing needed (slack resources, self-contained tasks) or raises capacity (vertical information systems, lateral relations). "Work harder" is not on the list, because capacity is structural.
- **Simon:** bounded rationality and satisficing. "A wealth of information creates a poverty of attention" (1971). Attention is the scarce input, so it is the B in the capacity formula.
- **Approval boards are single servers.** A change advisory board with 60 open changes that approves 15 a week has an average lead time of 4 weeks (Little's law). Run it at 90% utilization and waiting dominates the lead time; the review itself is a rounding error.
- **Low-content reporting lowers capacity.** S/N is the fraction of a message that could change a decision. A status report full of "on track" lines adds noise to the same channel the real risks travel on, so it lowers C. It is not neutral.
- **Escalation chains leak.** Each hop is a summarizer. By the data processing inequality, the executive at the top of a four-layer chain can know no more about the frontline than the first summary contained, and usually knows less.
- **When demand R exceeds C,** pick a Galbraith move explicitly: cut R (pre-approved standard changes, self-contained product teams) or raise C (parallel reviewers, lateral channels between teams, better information systems).

## Where local businesses bleed money from this

- **The owner is the only estimator.** A six-truck plumbing shop where the owner writes every quote is a single-server queue. With 30 quotes waiting and 10 written a week, Little's law gives a 3-week average wait. Homeowners book whoever quotes first, so most of that queue is revenue walking away. At 90% utilization the ρ/(1 − ρ) factor is 9, so a busy week makes it much worse, not slightly worse.
  - *Fix:* cut R with a price book for the 20 most common jobs so techs quote on site (Galbraith's self-contained task), and keep the owner for the unusual jobs.
- **The phone has a capacity of one.** When the person who answers calls is on a roof, the line is a server that is busy. Calls arrive at random, so they see the line busy about as often as it is busy (Poisson arrivals see time averages). If the owner is on jobs 60% of the working day, roughly 60% of calls go to voicemail, and a new customer with a leak calls the next company on the list.
  - *Fix:* add a server, not effort: a missed-call text-back with a short intake form, or a shared office line during job hours.

Numbers here are illustrative, not measured.

## Suggested cross-links

- In this set: [[requisite-variety]], [[feedback-delay-oscillation]], [[conway-coupling-normal-accidents]], [[cross-domain-translation-table]]
- Nodes to build next: [[littles-law]], [[kingman-formula]], [[bounded-rationality]], [[satisficing]], [[attention-economy]], [[data-processing-inequality]], [[wip-limits]]
