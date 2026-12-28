---
title: "Adding people late adds ramp-up drag and quadratic coordination overhead faster than it adds capacity"
date: 2026-12-26
description: "Brooks's law holds when remaining work is small relative to ramp-up time and the work is hard to split; early, on partitionable work, adding people can still help."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Brooks's law", "Mythical man-month"]
tags: [brooks, software, staffing, coordination, communication-channels, project-management]
---

## Math / physics anchor

Fred Brooks, *The Mythical Man-Month* (1975): "Adding manpower to a late software project makes it later." His three mechanisms:

1. **Ramp-up.** New people produce nothing at first and consume veterans' time while they learn.
2. **Communication overhead.** With \(n\) people, the number of possible pairwise channels is

$$
\binom{n}{2} = \frac{n(n-1)}{2}
$$

Five people have 10 channels, eight have 28, ten have 45. Going from 5 to 8 people is a 60 percent headcount increase and a 180 percent increase in channels.

3. **Indivisible work.** Some tasks are sequential. Brooks's line: bearing a child takes nine months no matter how many women are assigned.

**Worked example (all parameters illustrative).** A team of 5 has \(W\) person-weeks of work left. Assume each person loses 3 percent of their time per other teammate to coordination, so productive fraction is \(1 - 0.03(n-1)\). New hires produce nothing for 4 weeks and each costs a veteran 25 percent of their time during that ramp.

- 5 people: capacity \(5 \times 0.88 = 4.4\) person-weeks per week.
- 8 people after ramp: \(8 \times 0.79 = 6.32\).
- During ramp: \(5 \times 0.79 - 3 \times 0.25 = 3.2\), lower than the original 4.4.

| Work left (person-weeks) | Finish with 5 (weeks) | Finish with 8 (weeks) |
|---|---|---|
| 12 | 2.73 | 3.75 |
| 20 | 4.55 | 5.14 |
| 30 | 6.82 | 6.72 |
| 60 | 13.64 | 11.47 |

The crossover sits near \(W \approx 28.6\) person-weeks, about 6.5 weeks of schedule left for the original team. Below that, the law holds: adding three people makes the project later. Above it, adding them helps, though by far less than the 60 percent headcount suggests (60 person-weeks finishes 16 percent sooner, not 37 percent).

## Organizational translation

- **The rescue squad.** A late ERP rollout gets five consultants in the last month. They need access, context and walkthroughs from the two people who already know the system, who now do less of the actual work.
- **Coordination as a tax that scales with team size.** Standups, status, merge conflicts and handoffs grow with the channel count. Teams split into small units with narrow interfaces ([[modularity]], [[team-topologies]]) to cap this.
- **"Late" is the operative word.** Staffing early, before the work is committed to a design, avoids most of the ramp penalty.

## Where local businesses bleed money from this

- **Peak-season hiring at the last minute.** An HVAC shop hires two techs in the first heat wave. Illustrative: each needs two weeks of ride-alongs, which pulls the best tech off billable calls during the most profitable weeks. Fix: hire and train in the shoulder season, and use temporary help only for tasks that need no training (phones, parts runs).
- **Adding a second office person to a broken process.** A dental front desk is behind on insurance claims, so the owner adds a second biller. Now two people share one undocumented process and spend time asking each other. Fix: document the claim workflow and split work by payer before hiring. See [[tribal-knowledge-capture]].

## Where the analogy breaks

The channel count is a ceiling, not the actual load: a team with a clear structure uses far fewer than \(n(n-1)/2\) channels. The 3 percent per channel and the 4-week ramp are made up here; real values vary by an order of magnitude with codebase quality and onboarding. Brooks wrote about software built by a single team; highly partitionable work (painting houses, answering phones, entering data) scales almost linearly with people. My reading: treat it as a warning about ramp-up and coordination cost near deadlines, not a constant of nature.

## Links

- In this set: [[conways-law]], [[team-topologies]], [[cognitive-load]], [[modularity]]
- Elsewhere in the notes: [[team-channel-capacity]], [[conway-coupling-normal-accidents]], [[littles-law]], [[supply-line]], [[tribal-knowledge-capture]]
- Not written yet: [[onboarding-ramp-curve]]

## Sources

- Frederick P. Brooks Jr., *The Mythical Man-Month: Essays on Software Engineering*, Addison-Wesley, 1975; anniversary edition 1995.
