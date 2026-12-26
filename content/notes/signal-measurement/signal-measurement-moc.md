---
title: "Signal and measurement: a number only steers an organization if you know its noise and who is pushing on it"
date: 2026-12-26
description: "Map of the notes on telling signal from noise, and on what happens to a measure once people are paid on it."
note: moc
wikinames: ["Signal and measurement", "Signal-measurement MOC"]
tags: [moc, measurement, variation, incentives, information-theory]
---

# Signal and measurement

Every management decision runs on a measurement, and every measurement has two failure modes. The first is statistical: the number moves for reasons nobody controls, and someone reads a story into it. The second is behavioral: once the number is rewarded, the people who produce it start producing the number instead of the thing. This set covers both, then closes with the information-theory limit that sits under all reporting chains.

It is a pillar of [[taylor-shannon-moc|Taylor × Shannon]]. In channel terms: the first half is about noise on the observation, the second half about a channel whose transmitter has an interest in what the receiver concludes.

## Reading order

### Part 1: noise you did not cause

1. [[common-vs-special-cause]]: variation comes in two kinds, and the expensive mistakes are reacting to the system's noise as if it were an event, or ignoring a real event as noise.
2. [[control-charts]]: the XmR chart turns that distinction into arithmetic: limits at mean ± 2.66 × average moving range, worked on twelve weeks of ticket counts.
3. [[red-bead-experiment]]: ranking workers on output that the system generates is ranking noise; a binomial with mean 10 and sd 2.83 does the "performance review".
4. [[funnel-experiment]]: all four of Deming's adjustment rules; rule 2 doubles variance, rules 3 and 4 make it grow without bound. Read with [[tampering-doubles-variance]].
5. [[regression-to-the-mean]]: extremes partly undo themselves, so whatever you did after an extreme looks like it worked (or backfired).

### Part 2: measures people are paid on

6. [[goodharts-law]]: a regularity used for control collapses; four mechanisms (regressional, extremal, causal, adversarial). Read with [[metrics-observability-goodhart]].
7. [[campbells-law]]: the sociologist's version, with the extra claim that the pressure corrupts the process, not only the indicator.
8. [[paired-metrics]]: Grove's defense: put a quality counter-measure next to every quantity measure so gaming one shows up in the other.
9. [[principal-agent-problem]]: why the measured task eats the unmeasured one, and why a fixed wage can be the right contract for a home contractor.
10. [[soldiering]]: Taylor's original agency problem: the worker held the knowledge, and the stopwatch was an attempt to steal the channel.

### Part 3: the ceiling on every report

11. [[data-processing-inequality]]: no summary, escalation or re-keying step can add information about the original event; each stage can only lose it.

## How the parts connect

My reading: Part 1 says a manager who reacts to every wiggle injects noise. Part 2 says a manager who rewards one number gets that number and loses the rest. Part 3 says the number reaching the manager is already a degraded copy. The practical consequence for a small business is the same in all three: measure fewer things, closer to the work, chart them over time, and pair each one with its counterweight.

## Sibling themes

- [[flow-queues-moc]]: queues and delay; control charts on lead time belong in both.
- [[control-cybernetics-moc]]: observers, regulators and feedback; [[state-estimation]] is the formal version of "what can this number tell me".
- [[org-design-moc]]: who decides, and how much information each node can absorb.
- [[isomorphisms-moc]]: the physics analogies these notes lean on.
- [[diagnostic-patterns-moc]]: where these ideas become audit checklists, especially [[never-automate-noise]] and [[bottleneck-audit]].

## Open questions

- What is the smallest data history a small business needs before an XmR chart is trustworthy? Wheeler's guidance is roughly 20 to 30 points; most shops have 12 months of anything at best.
- Can a [[paired-metrics|paired metric]] scheme be specified so that the pair itself is hard to game, or does Goodhart just move up one level?
- How do you chart count data that is small and skewed (callbacks, complaints) without false alarms? c-charts, or XmR on rates?
- Is there a usable "channel capacity" estimate for a dispatch board or a job-ticket form, so the [[data-processing-inequality]] can be priced?
- Where does [[soldiering]] show up in 2026 knowledge work, and is it rational self-protection more often than Taylor allowed?
