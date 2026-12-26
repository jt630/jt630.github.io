---
title: "Every decision maker optimizes under a computation budget, so the organization that wins is the one that spends that budget on the right questions"
date: 2026-12-26
description: "People and teams cannot search every option or compute every consequence; organizations exist largely to ration and route that limited computation."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Bounded rationality", "Computation budget", "Cognitive limits"]
tags: [bounded-rationality, herbert-simon, decision-making, search-cost, org-design]
---

## Math / physics anchor

Classical choice theory writes a decision as

$$
a^* = \arg\max_{a \in A} \; \mathbb{E}[U(a)]
$$

which silently assumes three things: the set of alternatives \(A\) is given, the consequences of each \(a\) are known or have known probabilities, and computing the max is free. Herbert Simon's point, from *Administrative Behavior* (1947) through "A Behavioral Model of Rational Choice" (1955), is that none of the three holds for a real person. Alternatives must be searched for, consequences must be estimated, and both cost time.

A cleaner way to write the real problem is to add a budget. Let each evaluated option cost \(c\) (minutes, dollars, attention). The decision maker maximizes

$$
\max_{k} \; \mathbb{E}\Big[\max_{i \le k} U(a_i)\Big] - c\,k
$$

so the number of options examined, \(k\), becomes a choice variable. The answer is never "all of them" once \(c > 0\).

Worked number: sequencing 10 service calls in a day has \(10! = 3{,}628{,}800\) orderings; 20 calls has about \(2.4 \times 10^{18}\). No dispatcher evaluates these. They use rules (nearest next, emergencies first), which is bounded rationality made explicit. In his 1978 Nobel lecture Simon put the limit as "the limits of man's abilities to comprehend and compute," and argued that real decisions get made "with reasonable amounts of calculation, and using very incomplete information."

## Organizational translation

My reading: an org chart is a computation-allocation scheme. Each box is given a slice of the decision space small enough to compute, plus premises (policies, budgets, goals) handed down so it does not have to compute those too. Simon's own framing in *Administrative Behavior* was that the organization supplies decision premises to its members.

- **Standard operating procedures** are cached answers. They save computation on frequent cases and fail on rare ones.
- **Approval thresholds** route expensive computations (large spend, unusual risk) to people with more context and route cheap ones away from them. See [[decision-rights]].
- **Dashboards and reports** are pre-computed summaries. They trade detail for affordable reading time. See [[attention-economy]].
- **Specialization** shrinks each person's search space. [[galbraith-information-processing]] builds a whole design theory on this.

The failure mode is not "people are irrational." It is a budget spent on the wrong questions: a VP who reads every expense report and never looks at the churn curve.

## Where local businesses bleed money from this

- **Owner as the only optimizer.** A plumbing owner personally prices every job because "nobody else knows the numbers." Illustrative: 15 quotes a week at 20 minutes each is 5 hours of the scarcest computation in the company spent on mostly routine jobs. Fix: a price book for the 30 most common jobs; the owner only prices the exceptions. See [[owner-bandwidth]].
- **Over-search on small purchases.** A dental office manager spends an afternoon comparing glove suppliers to save 40 dollars a quarter. Fix: a spend threshold below which the first acceptable vendor wins. See [[satisficing]].

## Where the analogy breaks

The budget model treats computation as a single scalar cost. Human limits are lumpier: fatigue, interruption, emotion, and working memory ([[cognitive-load]]) do not add linearly. People also do not know their own \(c\), so they cannot solve the budgeted problem either; the budgeted model is itself an idealization one level up. My reading: treat it as a design lens (where is computation being spent?) rather than a predictive model of any one person.

## Links

- In this set: [[satisficing]], [[attention-economy]], [[galbraith-information-processing]], [[cognitive-load]], [[decision-rights]], [[modularity]]
- Elsewhere in the notes: [[team-channel-capacity]], [[requisite-variety]], [[owner-bandwidth]], [[taylor-shannon-moc]]
- Not written yet: [[heuristics-as-cached-computation]]

## Sources

- Herbert A. Simon, *Administrative Behavior*, Macmillan, 1947.
- Herbert A. Simon, "A Behavioral Model of Rational Choice," *Quarterly Journal of Economics* 69(1), 1955.
- Herbert A. Simon, "Rational Decision-making in Business Organizations," Nobel Memorial Lecture, 8 December 1978. https://www.nobelprize.org/uploads/2018/06/simon-lecture.pdf
