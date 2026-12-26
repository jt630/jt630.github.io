---
title: "If systems copy the org chart, draw the org chart you want the system to copy, then change the code to match it"
date: 2026-12-26
description: "The inverse Conway maneuver sets team boundaries to match the target architecture; it works only when the codebase and the teams are changed together, in small steps."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Inverse Conway maneuver", "Reverse Conway"]
tags: [conways-law, team-design, architecture, reorg, graph-partitioning, team-topologies]
---

## Math / physics anchor

[[conways-law]] says the module-to-team map \(f\) is a homomorphism: every inter-team interface needs a communication path. Read it forward and the org bounds the architecture. Read it backward and it becomes a design rule: pick the target system graph \(G_S\) first, then choose teams (the partition \(f\)) so that the edges cut between teams are few and each has a deliberate channel.

That is a graph-partitioning problem: minimize the cut

$$
\text{cut}(f) = \#\{(u,v) \in E_S : f(u) \neq f(v)\}
$$

subject to a cap on each team's load (see [[cognitive-load]]).

Worked number (illustrative): three product features, each with a screen, business logic and data store, so 9 modules. Each feature has 2 internal interfaces (screen to logic, logic to data), 6 in total, plus 2 interfaces between features' logic layers.

- **Teams by layer** (screen team, logic team, data team): all 6 within-feature interfaces cross teams; the 2 logic-to-logic ones stay inside the logic team. Cut = 6.
- **Teams by feature**: the 6 within-feature interfaces stay inside teams; the 2 cross-feature ones cross. Cut = 2.

Same system, a third of the cross-team coordination. The maneuver is choosing the second partition on purpose.

## Organizational translation

Fowler attributes the term to Jonny LeRoy and Matt Simons (Cutter IT Journal, December 2010). ThoughtWorks put it on its Technology Radar in the Trial ring in July 2014 and January 2015, describing it as reshaping teams and organizational structure to encourage the architecture you want, and advising enterprises to try it "on a project that can handle the risk." [[team-topologies]] builds a whole method on it.

Where it gets used:

- **Microservices.** Fowler's reading is that microservices are primarily "a tool to structure a development organization": small, long-lived teams each owning an independently deployable piece.
- **Platform carve-outs.** Pulling shared infrastructure into a team with a defined service interface, so other teams stop coordinating through it ad hoc.
- **Customer-journey teams.** One team owns intake through invoice for a segment, instead of separate teams per tool.

**Risks**

1. **Rigid code resists.** Fowler: with a rigid existing system, changing the organization "isn't going to be an instant fix." A rushed reorg leaves people mismatched with the code they now own, adding friction.
2. **Loss of specialization.** Feature teams duplicate skills. Galbraith's cost for self-contained tasks, "the loss of resource specialization," applies directly ([[galbraith-information-processing]]).
3. **Wrong target.** Partitioning for an architecture that turns out wrong hard-codes the mistake into the reporting lines.
4. **People are not modules.** Reorgs cost trust, relationships and tacit knowledge, which never shows in the graph.

Fowler's prescription: plan modular and team decomposition together, change in small steps, and watch the feedback.

## Where local businesses bleed money from this

- **Departments by function, jobs by customer.** A remodeler has a sales person, an estimator, a project manager and a bookkeeper, each handing the job to the next. Every handoff is a cut edge, and change orders fall between them. Fix (illustrative for a 6-person firm): make the project manager own the job from signed contract to final invoice, with the estimator and bookkeeper as services they call.
- **Front desk versus clinical.** A dental office splits scheduling and treatment planning, so treatment plans get presented and never scheduled. Fix: the person who presents the plan books the first appointment before the patient leaves.

## Where the analogy breaks

Minimizing the cut is easy on a whiteboard. Real dependency graphs are only partly known, change over time, and include informal edges. A small business has two to ten people; "team boundaries" there are often one person's role, and redrawing them can overload that person. My reading: in small firms the maneuver is less about reorgs and more about assigning end-to-end ownership of one flow to one person.

## Links

- In this set: [[conways-law]], [[team-topologies]], [[cognitive-load]], [[modularity]], [[galbraith-information-processing]]
- Elsewhere in the notes: [[conway-coupling-normal-accidents]], [[quote-to-cash]], [[organization-as-bond-graph]]
- Not written yet: [[design-structure-matrix]]

## Sources

- Thoughtworks Technology Radar, "Inverse Conway Maneuver," 2014 and 2015. https://www.thoughtworks.com/radar/techniques/inverse-conway-maneuver
- Martin Fowler, "Conway's Law," 2022. https://www.martinfowler.com/bliki/ConwaysLaw.html
- Melvin E. Conway, "How Do Committees Invent?", *Datamation*, 1968. http://www.melconway.com/Home/Committees_Paper.html
- Matthew Skelton and Manuel Pais, *Team Topologies*, IT Revolution, 2019.
