---
title: "Local-business diagnostic patterns: where small service shops lose money in their information flows, and the order to fix it"
date: 2026-12-26
description: "A map of reusable patterns for diagnosing bottlenecks at small local businesses, each anchored in a queueing, decay or information-theory result and ending in a process-first fix."
note: moc
wikinames: ["Diagnostic patterns", "Local-business patterns"]
tags: [local-business, moc, diagnostics, consulting]
---

This set applies [[taylor-shannon-moc|Taylor × Shannon]] to trade shops, dental and medical offices, contractors and specialty retail. Each note names one recurring leak, the math that explains its shape, what you can see in a half-day visit, the two or three numbers that size it in dollars, and fixes in a fixed order: process, then tooling they already pay for, then AI last. AI is one component in a clean system, never the pitch.

## Reading order

1. [[never-automate-noise]]: automation cannot add information to a noisy process (data processing inequality, Deming), so a control chart is the gate before automating anything. Read this first; it is the rule every other note obeys.
2. [[speed-to-lead]]: an inquiry's value decays fastest in its first minutes, so time to first contact is a revenue line, sized with \(P(t) = P_0 e^{-t/\tau}\).
3. [[missed-call-capture]]: a small shop's phone is a loss system with no waiting room; Erlang B shows why a second answerer beats more effort from the first.
4. [[owner-bandwidth]]: the owner as the single server for quotes and approvals; Kingman's \(\rho/(1-\rho)\) explains why a busy month multiplies delay, and a decision-rights table is the fix.
5. [[quote-to-cash]]: lead, quote, job, invoice, payment as a chain of stocks; re-keyed tickets leak billable work and slow invoicing ties up cash (DSO).
6. [[tribal-knowledge-capture]]: an expert's value is a probability distribution over failures; record it, turn it into ordered checklists, and have the expert review them before they retire.
7. [[bottleneck-audit]]: the half-day protocol that uses all of the above, with interview questions, four flows to map, five numbers and a ranking rule.

## How the patterns connect

- Speed-to-lead, missed calls and owner bandwidth are the same queueing problem at three points: the front door, the phone, and the decision-maker.
- Quote-to-cash and never-automate-noise are the same information problem: every manual handoff is a noisy channel, and software downstream cannot recover what was lost upstream.
- Tribal knowledge is the regulator problem: the business needs a model of its own work that does not live in one head ([[good-regulator-theorem]], [[requisite-variety]]).

## Sibling themes

- [[flow-queues-moc]]: Little's law, Kingman, WIP limits, theory of constraints, cost of delay.
- [[control-cybernetics-moc]]: good regulator, viable system model, attenuators and amplifiers.
- [[signal-measurement-moc]]: common versus special cause, control charts, data processing inequality, soldiering.
- [[org-design-moc]]: decision rights, cognitive load, shadow IT.
- [[isomorphisms-moc]]: effort, flow, resistance and capacitance across domains.
- Background: [[cross-domain-translation-table]], [[team-channel-capacity]].

## Open questions

- What is the real decay constant for trade-service leads (urgent repair versus planned install)? The published studies are online B2B and B2C leads. Two or three client datasets would give a first local estimate.
- How common are retrial callers at trade shops, and how much does that bend the Erlang B estimate?
- Does a decision-rights table hold after six months, or does authority drift back to the owner? What feedback loop keeps it in place?
- Which pattern recurs most across Treasure Valley shops? Track every audit's top three to find out.
- Not written yet: [[price-book]], [[job-ticket-design]], [[after-hours-triage]], [[succession-readiness]], [[lead-source-attribution]], [[audit-one-page-template]].
