---
title: "Working memory holds about four chunks, so a person or team can only own as much as fits after the noise is subtracted"
date: 2026-12-26
description: "Cognitive load has a hard ceiling; cutting extraneous load (bad tools, unclear process) frees capacity for the real work and for learning."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Cognitive load", "Working memory limit", "Four chunks"]
tags: [cognitive-load, sweller, working-memory, miller, cowan, team-size]
---

## Math / physics anchor

John Sweller's "Cognitive load during problem solving: Effects on learning" (*Cognitive Science*, 1988) argued that some ways of solving problems consume so much working memory that little is left for learning. The three-way split usually quoted was formalized later (Sweller, van Merriënboer and Paas, 1998):

- **Intrinsic load** \(L_i\): the complexity of the material itself (element interactivity).
- **Extraneous load** \(L_e\): load caused by how the task is presented or organized, which does not help.
- **Germane load** \(L_g\): effort that builds lasting schemas (learning).

The constraint, in my notation, is a budget against working-memory capacity \(W\):

$$
L_i + L_e + L_g \le W
$$

How big is \(W\)? George Miller's "The magical number seven, plus or minus two" (1956) is the famous figure, though Miller was careful that it described span limits across several tasks, not one universal constant. Nelson Cowan (2001) reviewed later evidence and argued that once rehearsal and chunking are controlled for, the core capacity is about **4 chunks** (roughly 3 to 5). Chunking is the escape hatch: a 10-digit phone number is about 3 chunks (area code, prefix, line), not 10.

Worked number (illustrative, normalized \(W = 100\)): a service coordinator's work has \(L_i = 50\). Six unconnected tools and an unwritten process add \(L_e = 40\), leaving 10 for learning or handling anything new. Consolidate to one job record and a checklist, cutting \(L_e\) to 15, and 35 units are free. Nothing about the job got easier; the noise around it did.

## Organizational translation

- **Team Topologies uses cognitive load as the sizing rule**: a team should own only as much domain and tooling as it can hold, and platform and enabling teams exist to take extraneous load off stream-aligned teams ([[team-topologies]]).
- **Extraneous load in IT is mostly self-inflicted**: context switching between tools, unclear ownership, inconsistent naming, approval steps that need memory of who approves what.
- **Germane load is the first casualty.** An overloaded team stops learning, which is why overload compounds: no one has room to fix the process causing it.
- **Interruptions dump the buffer.** A four-chunk buffer emptied by a ping costs a reload every time ([[attention-economy]]).

## Where local businesses bleed money from this

- **The dispatcher's head as the schedule.** An HVAC dispatcher tracks open jobs, tech locations and parts status from memory and sticky notes. Beyond about four live items, things drop: a callback promised for 2 pm is forgotten. Illustrative: one missed callback a week on a 400-dollar job is about 20,000 dollars a year. Fix: a shared board where every open job has an owner and a next action, so memory holds only the current call.
- **New-hire overload.** A dental assistant's first week includes the clinical work, the practice software and 30 undocumented office habits. Fix: a one-page "first week" checklist that removes the habits from working memory. See [[tribal-knowledge-capture]].

## Where the analogy breaks

\(L_i + L_e + L_g \le W\) is a heuristic, not a measured inequality. Load types are not cleanly separable in practice, and later work in cognitive load theory has debated whether germane load is a separate type at all. Working-memory limits come from lab tasks with lists and digits; jobs involve long-term memory, external aids and expertise, which changes the effective chunk size enormously. "Team cognitive load" is a metaphor stacked on an individual construct. My reading: use the four-chunk figure to argue for external memory (checklists, boards, single records), not to compute how many systems a team can own.

## Links

- In this set: [[team-topologies]], [[attention-economy]], [[bounded-rationality]], [[modularity]], [[brooks-law]]
- Elsewhere in the notes: [[team-channel-capacity]], [[wip-limits]], [[tribal-knowledge-capture]], [[owner-bandwidth]], [[missed-call-capture]]
- Not written yet: [[external-memory-systems]]

## Sources

- John Sweller, "Cognitive load during problem solving: Effects on learning," *Cognitive Science* 12(2), 1988.
- John Sweller, Jeroen J. G. van Merriënboer, Fred G. W. C. Paas, "Cognitive Architecture and Instructional Design," *Educational Psychology Review* 10(3), 1998.
- George A. Miller, "The magical number seven, plus or minus two: Some limits on our capacity for processing information," *Psychological Review* 63(2), 1956.
- Nelson Cowan, "The magical number 4 in short-term memory: A reconsideration of mental storage capacity," *Behavioral and Brain Sciences* 24(1), 2001.
- Team Topologies, "Key Concepts." https://teamtopologies.com/key-concepts
