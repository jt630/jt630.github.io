---
title: "Conway's law is a graph homomorphism: a system's interfaces can only run where its builders already communicate"
date: 2026-12-26
description: "Map each module to the team that builds it; every interface between modules must land on a communication path between teams, so the org chart bounds the architecture."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Conway's law", "Mirroring hypothesis", "Homomorphism of design"]
tags: [conways-law, mirroring, graph-theory, architecture, modularity, evidence]
---

The short version, with Perrow's coupling and impedance at team boundaries, is in [[conway-coupling-normal-accidents]]. This note goes into the formal claim and the evidence.

## Math / physics anchor

Melvin Conway, "How Do Committees Invent?" (*Datamation*, April 1968). Organizations that design systems "are constrained to produce designs which are copies of the communication structures of these organizations." Conway names the mapping himself: "This kind of a structure-preserving relationship between two sets of things is called a homomorphism." Fred Brooks later named the thesis Conway's law in *The Mythical Man-Month*.

Formally (my notation): let the system be a graph \(G_S = (V_S, E_S)\), modules as vertices and interfaces as edges. Let the organization be \(G_O = (V_O, E_O)\), teams as vertices and working communication paths as edges. Assign each module to the team that builds it, \(f : V_S \to V_O\). Conway's claim is that

$$
(u, v) \in E_S,\; f(u) \neq f(v) \;\Longrightarrow\; (f(u), f(v)) \in E_O
$$

so \(f\) is a graph homomorphism (edges inside one team map to that team). Equivalently, the quotient graph \(G_S / f\), where you collapse each team's modules into one node, must be a subgraph of \(G_O\).

Worked number: four teams can have at most \(\binom{4}{2} = 6\) direct links. If they talk only through one coordinating team (a star), \(E_O\) has 3 edges, so the system can have at most 3 inter-team interfaces, all passing through the hub team's modules. The hub team's code becomes the integration layer whether or not anyone designed it that way.

Conway's causal argument: the organization is chosen before the design is, and choosing it already rules out designs that would need communication paths it lacks. He added that a rigid organization "will stamp out an image of itself in every design it produces," and that "Ways must be found to reward design managers for keeping their organizations lean and flexible."

## The evidence: mirroring

MacCormack, Rusnak and Baldwin ("Exploring the Duality between Product and Organizational Architectures," HBS working paper 08-039, 2008; *Research Policy* 41(8), 2012) tested this on software. They matched products of similar size and function, one built by a tightly coupled commercial team, one by a loosely coupled open-source community, and measured modularity with **propagation cost**. Build the file-level dependency matrix \(M\), sum its powers

$$
V = \sum_{n=0}^{N} M^{n} \quad(\text{entries set to 1 if nonzero})
$$

and take the density of \(V\): the average share of files a change to one file can reach, directly or indirectly.

Small check: four files in a chain \(a \to b \to c \to d\) have propagation cost \(10/16 = 62.5\%\); two independent pairs \(a \to b\), \(c \to d\) have \(6/16 = 37.5\%\).

Result: in every pair the loosely coupled organization's product was more modular, with differences they report as up to a factor of eight in the potential for a change to propagate. Their own caveats: only five pairs; matched on size, not tested for function; software only; and the data cannot tell whether design follows the organization or designers deliberately choose both.

## Organizational translation

- **The shared database.** Teams that cannot coordinate end up communicating through the one place they all touch: shared tables. That is the homomorphism finding a path.
- **Vendor boundaries.** An outsourced module's interface tends to mirror the contract, because the contract is the communication channel.
- **Reorgs change architecture with a lag.** Collapse two teams and their interface erodes; split one and a seam appears. See [[inverse-conway-maneuver]].

## Where local businesses bleed money from this

- **Office and field as separate systems.** A plumbing company's field crew and office talk only through the end-of-day paperwork, so the software they buy ends up as two systems linked by a daily export, mirroring exactly that. Illustrative: two hours a day of reconciling. Fix: create the communication path first (the tech closes the job in the same record the office invoices from), then pick software that matches it.

## Where the analogy breaks

A homomorphism is exact; organizations are not. Informal channels (the hallway, a friendship) carry interfaces the org chart hides, and a strong architecture can survive a bad org chart for years. Causality runs both ways: legacy systems shape which teams exist. My reading: Conway's law is best used as a constraint check (does every needed interface have a communication path behind it?) rather than a prediction.

## Links

- In this set: [[inverse-conway-maneuver]], [[team-topologies]], [[modularity]], [[brooks-law]], [[cognitive-load]]
- Elsewhere in the notes: [[conway-coupling-normal-accidents]], [[team-channel-capacity]], [[organization-as-bond-graph]], [[quote-to-cash]]
- Not written yet: [[design-structure-matrix]]

## Sources

- Melvin E. Conway, "How Do Committees Invent?", *Datamation*, April 1968. http://www.melconway.com/Home/Committees_Paper.html
- Adrian Colyer, "How do committees invent?", The Morning Paper, 2019. https://blog.acolyer.org/2019/12/13/how-do-committees-invent/
- Alan MacCormack, John Rusnak, Carliss Baldwin, "Exploring the Duality between Product and Organizational Architectures: A Test of the 'Mirroring' Hypothesis," HBS Working Paper 08-039 (2008); *Research Policy* 41(8), 2012, pp. 1309 to 1324. https://ideas.repec.org/p/hbs/wpaper/08-039.html ; https://dash.harvard.edu/bitstream/handle/1/34403525/maccormack,baldwin,rusnak_exploring-the-duality.pdf
- Frederick P. Brooks Jr., *The Mythical Man-Month*, Addison-Wesley, 1975.
