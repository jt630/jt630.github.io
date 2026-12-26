---
title: "Decision rights decide who closes which loop, and every approval hop adds delay that the loop pays for in missed windows"
date: 2026-12-26
description: "Put each decision where the information and the deadline are; every extra approver adds waiting time that compounds, so thresholds should push routine calls down."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Decision rights", "Approval hops", "Who closes the loop"]
tags: [decision-rights, control-theory, latency, raci, approvals, small-business]
---

## Math / physics anchor

A decision is the controller in a feedback loop: sense, decide, act, observe. The person who holds the right to decide is where the loop closes. Every approval hop between the sensor (whoever sees the problem) and the actuator (whoever acts) adds delay.

Model each approver's response time as exponential with mean \(m_j\) (they check messages at random moments). For \(h\) approvers in series the expected delay adds:

$$
\mathbb{E}[T] = \sum_{j=1}^{h} m_j
$$

and the chance the loop closes inside a window \(t\) drops fast. For two hops with means \(m_1, m_2\) (rates \(a = 1/m_1\), \(b = 1/m_2\)):

$$
P(T \le t) = 1 - \frac{b\,e^{-a t} - a\,e^{-b t}}{b - a}
$$

Worked number (illustrative): a tech on site has 30 minutes before leaving for the next call.

- Tech decides: \(P \approx 1\).
- Office manager approves (mean 30 minutes): \(P = 1 - e^{-1} = 0.63\).
- Owner approves (mean 2 hours, on another job site): \(P = 1 - e^{-0.25} = 0.22\).
- Office manager, then owner: \(P = 0.084\). Expected delay 2.5 hours.

In control terms a pure delay \(\tau\) adds phase lag \(\omega\tau\) without changing gain, which eats phase margin and pushes a loop toward oscillation ([[feedback-delay-oscillation]], [[phase-margin]]). In business terms the window closes and the decision gets made by default (the tech leaves, the customer calls a competitor).

## Organizational translation

**RACI** (Responsible, Accountable, Consulted, Informed) and Bain's **RAPID** (Recommend, Agree, Perform, Input, Decide) are both ways of writing down who does what in a decision. My reading: their real value is naming the single person who closes the loop. A matrix with three "A"s or a long "Agree" list is a description of delay.

- **Change advisory boards** add a weekly hop to every change, so the minimum loop time is up to a week regardless of risk. Standard pre-approved changes exist to take low-risk changes out of that loop.
- **Spend approvals** with flat thresholds route a 200-dollar purchase through the same hops as a 20,000-dollar one.
- **Escalation as default** means decisions flow up to where information is thinnest and attention scarcest ([[bounded-rationality]], [[attention-economy]]).
- **Rule of thumb from the math:** push a decision down to where the information is, and cap it with a threshold so the rare big call still gets more eyes.

## Where local businesses bleed money from this

**Template (thresholds illustrative, set them from your own margins):**

| Decision | Lead tech | Office manager | Owner |
|---|---|---|---|
| Add-on repair on an open job | Decides up to 750 dollars | Decides 750 to 2,500 dollars | Above 2,500 dollars |
| Discount or goodwill credit | Up to 50 dollars | Up to 250 dollars | Above 250 dollars |
| Parts purchase | Stock parts, any amount | Non-stock up to 1,000 dollars | Above 1,000 dollars |
| Schedule change, same week | Swaps with other tech | Decides | Informed weekly |
| Refund | None | Up to 300 dollars | Above 300 dollars |
| New vendor or tool | Suggests | Trials if under 100 dollars a month | Decides |

- **The upsell that waits for the owner.** An HVAC tech finds a failing capacitor but needs the owner's OK for anything over 500 dollars; the owner is on a roof. The tech leaves, and the customer gets it fixed elsewhere. Fix: the first row of the table.
- **Every refund through the owner.** A retail shop's clerks can't refund without the owner, so customers wait or leave angry. Fix: a clerk-level refund limit with a daily log the owner reviews.

## Where the analogy breaks

Approvers are not memoryless servers; the owner may answer instantly for a favorite customer and never for a vendor. Decisions also differ in reversibility: a slow decision on something irreversible may be worth the delay. Pushing rights down needs information to go down too (pricing, margins, policy), or the loop closes fast and wrong. Thresholds invite gaming (splitting a 1,200-dollar purchase into two). My reading: pair every delegated right with a cheap after-the-fact review, which keeps the loop fast and still observed ([[metrics-observability-goodhart]]).

## Links

- In this set: [[bounded-rationality]], [[galbraith-information-processing]], [[attention-economy]], [[shadow-it]], [[team-topologies]]
- Elsewhere in the notes: [[feedback-delay-oscillation]], [[phase-margin]], [[damping-ratio]], [[cost-of-delay]], [[owner-bandwidth]], [[speed-to-lead]], [[viable-system-model]]
- Not written yet: [[reversible-vs-irreversible-decisions]]

## Sources

- Gene F. Franklin, J. David Powell, Abbas Emami-Naeini, *Feedback Control of Dynamic Systems*, Addison-Wesley, 1st ed. 1986 (standard reference for delay as phase lag).
- Paul Rogers and Marcia Blenko, "Who Has the D? How Clear Decision Roles Enhance Organizational Performance," *Harvard Business Review*, January 2006 (RAPID).
- Herbert A. Simon, *Administrative Behavior*, Macmillan, 1947 (authority and decision premises).
