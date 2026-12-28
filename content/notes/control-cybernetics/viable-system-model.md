---
title: "A viable organization repeats the same five regulators at every scale, and fails at the one it is missing"
date: 2026-12-26
description: "Beer's Viable System Model is a checklist of five functions plus an audit channel and an alarm channel; diagnosing an organization means finding which one is absent, starved or doing another's job."
note: concept
up: "[[control-cybernetics-moc]]"
wikinames: ["Viable System Model", "VSM"]
tags: [viable-system-model, beer, cybernetics, recursion, algedonic, diagnosis]
---

The short summary of Systems 1 to 5 lives in [[requisite-variety]]. This note covers the three parts that make the model useful as a diagnostic: recursion, the 3-4 homeostat, and the algedonic channel.

## Math / physics anchor

**Recursion.** Every System 1 unit is itself a viable system with its own Systems 1 to 5. Beer calls this the recursive system theorem. The practical consequence is variety arithmetic: if a unit at level \(n\) must absorb disturbance variety \(V(D_n)\), its own regulators must supply it, because the level above can only see an attenuated summary. A metasystem that tries to regulate the units' detail directly needs variety equal to the sum of theirs, which it never has.

**The 3-4 homeostat.** System 3 (inside and now: budgets, schedules, resource bargains) and System 4 (outside and then: market, technology, threats) pull against each other. Beer models them as two coupled regulators, each with its own model of the organization, that must reach a balance System 5 can monitor. If System 3 always wins, the organization optimizes a business that is disappearing. If System 4 always wins, it chases futures it cannot fund.

**The algedonic channel.** Beer measured each unit with three numbers: actuality (what it does now), capability (what it could do now with existing resources) and potentiality (what it could do if constraints were removed). Productivity is \(A/C\), latency is \(C/P\), performance is \(A/P\). When an index moves outside a statistically set band and the unit does not correct it within a set time, an algedonic ("pain/pleasure") signal goes straight to System 5, skipping the filters in between.

**Worked number (illustrative).** A problem escalates through three management levels, each of which meets weekly. Average wait per level is half a week, so the expected delay is \(3 \times 3.5 = 10.5\) days before the top hears about it. An algedonic channel makes that hours.

## Organizational translation

**Diagnosis 1: a 40-person corporate IT department** (illustrative).

- S1: service desk, infrastructure, application support, a small project team. Each needs its own S2 to S5 at its scale (does infrastructure scan for vendor end-of-life? usually not).
- S2: the change calendar and the on-call rota. Often missing between project team and infrastructure, so the two fight over the same weekend maintenance window every month.
- S3: the IT manager's weekly ops meeting and budget, overloaded because it does S2's scheduling by hand.
- S3*: sporadic. Audits happen only after an outage. A monthly sampled ticket review or a quarterly access review is the cheap version.
- S4: almost always the weakest. Nobody owns "what will the business need in 18 months." Shadow IT is the symptom (see [[shadow-it]]).
- S5: the CIO, who in practice arbitrates S3 fights rather than holding identity and policy.
- Algedonic: none. A failing backup job shows up in a quarterly report.
- **Fix in order:** give S2 tooling (shared change calendar with conflict rules) so S3 is freed; give S4 a named owner and two hours a week; wire one or two hard alarms (failed backups, expired certificates) directly to the CIO.

**Diagnosis 2: a 12-person landscaping company** (illustrative).

- S1: three crews (maintenance, installs, irrigation).
- S2: the dispatcher's whiteboard. Works until the dispatcher is out.
- S3, S4 and S5: all the owner, plus estimating and sales. The 3-4 homeostat is one person, so S3 (today's crew problems) usually wins and nobody prices next season.
- S3*: the owner's drive-by job inspections, irregular.
- Algedonic: the crew lead calls the owner's cell for everything, so the channel is saturated and carries no signal.
- **Fix:** a written S2 (shared schedule, crew rules for equipment swaps), a defined algedonic list (injury, property damage, a client threatening to cancel) so the cell phone means something, and a fixed half day per month for S4.

## Where local businesses bleed money from this

- **Owner as S1 to S5 at once.** Every crew question routes through one head, so jobs wait. Fix: write S2 rules so crews coordinate laterally without the owner.
- **No S3* means slow leaks.** A dental office never audits write-offs, so a few hundred dollars a month of insurance underpayments go unappealed (illustrative). Fix: a monthly sampled audit of ten claims.

## Where the analogy breaks

My reading: the VSM is a necessary-function checklist, not a quantitative model. Beer's indices are measurable, but "System 4 is weak" is a judgment. People also hold several systems at once, so the boxes describe functions, not org-chart roles. Treating the diagram as a reorg template misses Beer's point.

## Links

- In this set: [[attenuators-and-amplifiers]], [[good-regulator-theorem]], [[project-cybersyn]], [[state-estimation]], [[control-cybernetics-moc]]
- Elsewhere in the notes: [[requisite-variety]], [[conway-coupling-normal-accidents]], [[team-channel-capacity]], [[owner-bandwidth]], [[decision-rights]]
- Not written yet: [[shadow-it]], [[algedonic-alarm-design]]

## Sources

- Stafford Beer, *Brain of the Firm*, Allen Lane, 1972.
- Stafford Beer, *The Heart of Enterprise*, Wiley, 1979.
- Stafford Beer, *Diagnosing the System for Organizations*, Wiley, 1985.
- Wikipedia, "Viable system model" (used to cross-check S1 to S5, recursion and the algedonic trigger), https://en.wikipedia.org/wiki/Viable_system_model
- Eden Medina, "Project Cybersyn: Chile's Radical Experiment in Cybernetic Socialism," The MIT Press Reader, 2023, https://thereader.mitpress.mit.edu/project-cybersyn-chiles-radical-experiment-in-cybernetic-socialism
