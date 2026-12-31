---
title: "A half-day bottleneck audit maps four flows, collects five numbers and ranks friction by dollars at stake times ease"
date: 2026-12-26
description: "A repeatable protocol for a fixed-scope, half-day visit to a small service business that ends in a one-page roadmap of its top three information-flow fixes."
note: concept
up: "[[diagnostic-patterns-moc]]"
wikinames: ["Bottleneck audit", "Half-day audit", "Audit protocol"]
tags: [local-business, audit, protocol, queueing, requisite-variety]
---

## The pattern

Small businesses rarely lack effort; they lack visibility into where work waits and where information degrades. A half-day visit is enough to find the top three leaks if you look at flows rather than people, collect a handful of hard numbers instead of opinions, and rank fixes by money and ease. The lens has two parts: queueing (where does work wait, and who is the single server?) and Ashby (where does the variety of incoming requests exceed what the people handling them can absorb?).

## Math / physics anchor

- **Queues:** at each stage, wait \(W = L/\lambda\) ([[littles-law]]); near full utilization wait scales as \(\rho/(1-\rho)\) ([[kingman-formula]]). Find the stage with the highest utilization and the most variable work: that is the bottleneck ([[theory-of-constraints]]).
- **Variety:** \(H(\text{outcomes}) \ge H(\text{disturbances}) - H(\text{responses})\) ([[requisite-variety]]). Where one person must respond to everything, outcomes go uncontrolled.
- **Ranking:** score = annual dollars at stake × share a fix can capture × ease (1 hard, 2 moderate, 3 easy).

**Worked ranking (illustrative):**

| Friction point | Dollars at stake per year | Share captured | Ease | Score |
|---|---|---|---|---|
| Missed calls in busy hours | 129,600 | 0.5 | 3 | 194,400 |
| Invoice lag and re-keying | 19,440 | 1.0 | 2 | 38,880 |
| Owner writes every quote | 30,000 | 1.0 | 1 | 30,000 |

The point of the ease multiplier: a cheap fix that lands next week builds the trust needed for the hard one.

## Symptoms you can see in a half-day visit

The pattern notes list the symptoms per leak: [[speed-to-lead]], [[missed-call-capture]], [[quote-to-cash]], [[owner-bandwidth]], [[tribal-knowledge-capture]], [[never-automate-noise]]. During the visit, keep a tally of three things: times someone says "I'll have to ask", pieces of paper that get re-typed, and phones that ring unanswered.

## How to measure it

**The five numbers** (collect from systems where possible, not memory):

1. **Lead response time:** median and 90th percentile minutes from inquiry to first contact, last 30 leads.
2. **Missed-call rate:** share of inbound calls not answered, by hour, from the phone log.
3. **Quote turnaround:** median days from request to quote sent, and share of quotes never followed up.
4. **Job-done-to-invoice lag and DSO:** median days, plus receivables and revenue for DSO.
5. **Owner-only hours:** hours a week only the owner does, from a short time log or a careful estimate walked through hour by hour.

**Before the visit**
- Ask for read access or exports: phone call log (2 to 4 weeks), last 30 leads, last 30 jobs with dates, receivables aging, list of software they pay for.
- Read their website and reviews; note complaints about responsiveness and callbacks.
- With the owner's okay, submit a test web inquiry and call the main line at a busy hour. Record what happens and how long it takes.

**On site (about four hours)**
- 30 min, owner: tour and goals.
- 60 min, office: watch real work, then interview.
- 60 min, field: ride along or interview a tech and a lead tech.
- 60 min: pull the numbers from the systems with whoever has the logins.
- 30 min, owner: play back what you saw, test your top three, agree on next steps.

**Interview questions**
- *Owner:* What decisions only you make? What did you do last Saturday for the business? Which job types make the most margin and which the most headaches? If you vanished for two weeks, what would stop first?
- *Office:* Walk me through a new call from ring to booked job. Where do you wait on someone? What do you re-type? What do you keep in your own spreadsheet or notebook, and why?
- *Field:* How do you get the job details, and what is usually missing? How do you record parts and time? Who do you call when you are stuck? What do you do on a callback?

**Flows to map** (one sheet each, boxes for stocks, arrows for handoffs, mark who owns each arrow and how it travels: paper, text, app, memory):
leads (all sources to booked), scheduling (booked to dispatched to done), billing (done to invoiced to paid), inventory (used to reordered to restocked). Circle every handoff with no owner or a re-type.

## Fix, in order

Deliver one page within a week:

1. **Top line:** the three friction points, each with its dollars at stake per year (with the formula and inputs shown, illustrative inputs labelled) and its ease score.
2. **For each:** the process change first, then the tooling change (using what they already pay for where possible), then where AI could help later, if at all.
3. **The five numbers** today, with the target and how they will re-measure in 60 days.
4. **One thing not to automate yet,** with the reason ([[never-automate-noise]]).

## Traps

- **Interviewing only the owner:** the owner's model of the business is the one most out of date. The office knows where it leaks.
- **The Taylorist fix:** turning the audit into time-and-motion on individuals. People perform for the stopwatch and hide the workarounds you came to find ([[soldiering]]). Study the flow, not the worker.
- **Opinions over logs:** owners estimate their answer rate and response times generously. Pull the log.
- **Selling the tool in the audit:** recommend the process change even when it needs no software from you. Credibility is the product.
- **Too many findings:** three, ranked. The rest go in an appendix.

## Links

- In this set: [[speed-to-lead]], [[missed-call-capture]], [[quote-to-cash]], [[owner-bandwidth]], [[tribal-knowledge-capture]], [[never-automate-noise]], [[diagnostic-patterns-moc]]
- Elsewhere in the notes: [[littles-law]], [[kingman-formula]], [[theory-of-constraints]], [[requisite-variety]], [[team-channel-capacity]], [[cross-domain-translation-table]], [[decision-rights]], [[soldiering]]
- Not written yet: [[audit-one-page-template]], [[lead-source-attribution]]

## Sources

- Ashby, W. R., An Introduction to Cybernetics, Chapman & Hall, 1956.
- Little, J. D. C., "A Proof for the Queuing Formula: L = λW," Operations Research 9(3), 1961.
- Kingman, J. F. C., "The single server queue in heavy traffic," Mathematical Proceedings of the Cambridge Philosophical Society 57(4), 1961.
- Goldratt, E. M. and Cox, J., The Goal, North River Press, 1984.
- Service Direct, "2019 Home Service Call Performance Report" (vendor study; owners' estimated answer rate versus measured): https://blog.servicedirect.com/home-service-call-performance-report
