---
title: "Organization design is matching information-processing capacity to task uncertainty: either reduce the need to process or raise the capacity to process"
date: 2026-12-26
description: "Galbraith's view: uncertainty forces exceptions up the hierarchy until it overloads, and there are only a few structural ways out, each with a known cost."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Galbraith", "Information processing view", "Galbraith's four strategies"]
tags: [galbraith, org-design, uncertainty, slack, lateral-relations, information-systems]
---

## Math / physics anchor

Jay Galbraith, "Organization Design: An Information Processing View" (*Interfaces*, 1974), building on *Designing Complex Organizations* (1973). The abstract says the cognitive-limits theory of Herbert Simon "was the guiding influence." The core proposition: "the greater the uncertainty of the task, the greater the amount of information that has to be processed" among decision makers during execution. And: "The basic effect of uncertainty is to limit the ability of the organization to preplan."

A mechanistic organization handles coordination with rules, then hierarchy (exceptions go up), then targets. When uncertainty rises, exceptions multiply and the hierarchy saturates.

My reading, as a channel inequality: let \(R\) be the required information-processing rate (exceptions per day needing a cross-unit decision) and \(C\) the capacity to process them. Stability needs

$$
R < C \quad\text{(utilization } \rho = R/C < 1\text{)}
$$

and queueing theory ([[kingman-formula]]) says waits blow up as \(\rho \to 1\). Galbraith's strategies are the only two levers: lower \(R\) or raise \(C\).

Worked number (illustrative): a service manager has 6 hours a day for exceptions at 15 minutes each, so \(C = 360/15 = 24\) per day. A busy season pushes \(R\) to 40. Then \(\rho = 1.67\) and the backlog grows by 16 a day. Cut handling time to 8 minutes with a better system and \(C = 45\), \(\rho = 0.89\): stable but long waits. Let techs settle half of exceptions directly and \(R = 20\), \(\rho = 0.83\) against the original 24.

## Organizational translation

The four strategies (with a fifth, environmental management, that he mentions but does not develop):

**Reduce the need for information processing**
1. **Create slack resources.** Looser targets: longer lead times, bigger budgets, inventory buffers. Cost: the slack itself (money, customer delay, capital in stock).
2. **Create self-contained tasks.** Regroup around outputs (product, region, client), each with its own resources. Cost, in his words, "the loss of resource specialization," plus lost scale.

**Increase the capacity to process**
3. **Invest in vertical information systems.** Better upward channels, formal languages, computers. Cost: "the cost of the information processing resources."
4. **Create lateral relations.** Direct contact, liaisons, task forces, integrating roles, up to matrix structures. Cost: "the greater the use of lateral relations the greater the managerial intensity."

**5. Environmental management.** Act on the environment: long-term contracts, coalitions, strategic choices that lower uncertainty at the source.

My reading: an organization that picks none of these still adapts, by default, through slack it did not choose (missed dates, overruns).

## Decision table: symptom to strategy

My reading: the symptom-to-strategy mapping below is mine, built on Galbraith's categories.

| Symptom you see | Likely overload | First strategy to try | What it costs |
|---|---|---|---|
| Manager is the queue for every exception | Hierarchy saturated | Lateral relations: let leads settle cross-crew issues | Lead time spent coordinating |
| Dates slip in busy season only | Uncertainty spikes | Slack: quote longer lead times in season | Some lost impatient customers |
| Same info retyped and chased | Low channel capacity | Vertical information system: one job record | Software, setup, discipline |
| Two crews fight over one shared resource | Interdependence | Self-contained tasks: give each crew its own | Duplicate equipment, less specialization |
| A key supplier is erratic | External variance | Environmental management: contract or second source | Price premium |

## Where local businesses bleed money from this

- **The overloaded office manager.** A remodeling contractor routes every change order, supplier delay and schedule clash through one person. Illustrative: at \(\rho > 1\) jobs wait days for answers and subs walk. Fix: give each lead carpenter authority to settle schedule clashes up to a set cost (lateral relations plus [[decision-rights]]).
- **Zero slack in parts.** An HVAC shop orders parts per job to save cash, so every unusual unit triggers a scramble. Fix: stock the 20 most common parts (slack, chosen deliberately).

## Where the analogy breaks

Galbraith himself treats information almost like a fluid; Crowston, Malone and Lin note his concepts stay "very aggregate." Exceptions are not interchangeable packets, and a few hard decisions can dominate many easy ones. \(R\) and \(C\) are rarely measurable beyond a rough count. The strategies also interact: a vertical system that floods managers with data can lower effective capacity ([[attention-economy]]).

## Links

- In this set: [[bounded-rationality]], [[attention-economy]], [[decision-rights]], [[team-topologies]], [[modularity]]
- Elsewhere in the notes: [[requisite-variety]], [[team-channel-capacity]], [[kingman-formula]], [[attenuators-and-amplifiers]], [[owner-bandwidth]]
- Not written yet: [[lateral-relations]]

## Sources

- Jay R. Galbraith, "Organization Design: An Information Processing View," *Interfaces* 4(3), 1974, pp. 28 to 36. Abstract: https://ideas.repec.org/a/inm/orinte/v4y1974i3p28-36.html ; full text read at https://scispace.com/pdf/organization-design-an-information-processing-view-51nb72huev.pdf
- Jay R. Galbraith, *Designing Complex Organizations*, Addison-Wesley, 1973.
- Kevin Crowston, Thomas W. Malone, Felix Lin, "Cognitive Science and Organizational Design: A Case Study of Computer Conferencing" (ACM conference paper; year not checked). https://crowston.syr.edu/sites/default/files/p43-crowston.pdf
