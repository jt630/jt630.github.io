---
title: "Pair every quantity measure with a quality counter-measure so that gaming one shows up as damage in the other"
date: 2026-12-26
description: "Andy Grove's rule of pairing indicators, framed as adding an observation row that makes the gaming direction visible, with three small-business pairs."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Paired metrics", "Paired indicators", "Counter-metrics"]
tags: [grove, metrics, goodhart, kpis, quality]
---

## Math / physics anchor

Andy Grove, in *High Output Management* (1983), argued that an indicator pulls attention toward whatever it measures, so a manager should pair indicators: one for the output and one for its counter-effect, so that pushing on one cannot quietly degrade the other. (Paraphrased from memory, not from a page opened for this note; the example I recall is pairing inventory levels with incidents of shortages.)

In the language of [[metrics-observability-goodhart]]: let the state of a team's work be \( x = (q, r) \), output quantity and output quality. A single metric \( y = q \) has observation row \( C = [1 \ \ 0] \). A gaming move, say closing tickets before they are really fixed, is a vector \( g = (+\Delta q, -\Delta r) \). With \( C = [1\ \ 0] \), \( Cg = +\Delta q \): the gaming registers as pure improvement. Add a second row for quality:

$$
C = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \qquad Cg = \begin{bmatrix} +\Delta q \\ -\Delta r \end{bmatrix}
$$

Now the move is visible as a trade, and someone has to argue that the trade was worth it.

Worked number (illustrative). A help desk closes 120 tickets a week with a 5% reopen rate: 114 stay fixed. Under a closure target it closes 150 with a 25% reopen rate: 112.5 stay fixed. Closures rose 25% while fixed tickets fell slightly, and the reopened ones re-enter the queue as rework ([[littles-law]] says that rework lengthens everyone's wait). The single metric reported a win; the pair reports a loss.

The pair works best when the two pull in opposite directions under gaming but in the same direction under real improvement. A genuinely better process raises both closures and first-time fix rate; only a faked one splits them.

## Organizational translation

| Quantity | Quality counter-measure | What the pair catches |
|---|---|---|
| tickets closed | reopen rate within 14 days | premature closure |
| deploys per week | change failure rate | skipping tests |
| quotes sent | quote win rate (and margin on won jobs) | spray-and-pray quoting |
| calls answered | first-call resolution | hurried calls, transfers |
| recruiter hires | 90-day retention | filling seats with poor fits |
| cost per ticket | customer re-contact rate | pushing work to untracked channels |

Two rules for picking the counter-measure: the people being measured should not control how it is recorded ([[campbells-law]]), and it should arrive soon enough to matter. A quality signal that lags a year behind a quarterly bonus is no counterweight ([[feedback-delay-oscillation]]).

## Where local businesses bleed money from this

- **Contractor, quotes sent + win rate.** An estimator pushed to send more quotes goes from 40 a month at a 30% win rate to 70 at 15% (illustrative). Wins drop from 12 to 10.5 while estimating hours nearly double. *Fix:* report quotes sent, win rate and average won-job margin on one line every month ([[quote-to-cash]], [[speed-to-lead]]).
- **HVAC or plumbing office, calls answered + first-call resolution.** A CSR told to answer every call fast takes 260 calls at 55% resolution instead of 200 at 80% (illustrative): 143 resolved against 160, and the rest call back, which inflates the "calls answered" number further. *Fix:* log whether each call ended with a booked job or an answered question, not just whether it was picked up ([[missed-call-capture]]).

## Where the analogy breaks

Two rows do not make a system observable; they close one gaming direction. Clever gaming finds a move that improves both recorded numbers while degrading something third (for example, customers who stop calling at all). Pairs also invite haggling over exchange rates between the two numbers. My reading: a pair is a tripwire, not a scoring formula, and should prompt a look at the work, not an automatic bonus calculation.

## Links

- In this set: [[goodharts-law]], [[campbells-law]], [[principal-agent-problem]], [[control-charts]]
- Elsewhere in the notes: [[metrics-observability-goodhart]], [[littles-law]], [[feedback-delay-oscillation]], [[quote-to-cash]], [[speed-to-lead]], [[missed-call-capture]]
- Not written yet: [[metric-tree-for-trades]], [[independent-measurement-channels]]

## Sources

- Andrew S. Grove, *High Output Management*, Random House, 1983 (paraphrased, not quoted).
- Bengt Holmström and Paul Milgrom, "Multitask Principal-Agent Analyses", *Journal of Law, Economics, & Organization* 7 (special issue), 24-52, 1991, https://gwern.net/doc/economics/1991-holmstrom.pdf
