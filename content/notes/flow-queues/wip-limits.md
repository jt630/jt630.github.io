---
title: "Capping work in progress caps lead time, because Little's law turns a stock limit into a time limit"
date: 2026-12-26
description: "A WIP limit is Little's law used as a control policy: fix the number of open jobs and, at steady throughput, the time each job spends inside is fixed too."
note: concept
up: "[[flow-queues-moc]]"
wikinames: ["WIP limits", "Kanban", "CONWIP"]
tags: [queueing, wip, kanban, conwip, pull-systems, lead-time]
---

## Math / physics anchor

Rearrange [[littles-law]]:

$$
W = \frac{L}{\lambda}
$$

If you hold \(L\) (work in progress) at or below a cap \(L_{\max}\) and throughput \(\lambda\) does not fall, mean lead time is at most \(L_{\max}/\lambda\). A WIP limit does not make anyone faster; it stops the system from storing work it cannot process yet.

**Tank anchor.** For a tank with through-flow \(Q\), residence time is \(\tau = V/Q\). Put an overflow weir at height \(h\) and you cap \(V\), so you cap \(\tau\). The excess has to go somewhere: in a pull system it waits outside the system, unstarted, where it costs nothing and can still be re-prioritised.

**Worked number (illustrative).** A team finishes 5 items a week with 25 items open: mean lead time 5 weeks. Cap open items at 10 and, if throughput holds at 5, lead time falls to 2 weeks.

**How low can the cap go?** Hopp and Spearman's *Factory Physics* defines a critical WIP \(w_0 = r_b T_0\), where \(r_b\) is the bottleneck rate and \(T_0\) the raw processing time with no waiting. Below \(w_0\) the bottleneck starves and throughput drops; above it, extra WIP adds only waiting. With a bottleneck of 4 jobs a day and 2 days of raw processing, \(w_0 = 8\) jobs.

## Organizational translation

- **Kanban.** In the Toyota Production System (Ohno), a card authorises production; no card, no start. The number of cards per station is the WIP limit. Software teams borrowed the idea as column limits on a board (David Anderson's *Kanban*, 2010).
- **CONWIP.** Spearman, Woodruff and Hopp (1990, *International Journal of Production Research*) proposed a single loop of cards for a whole line: a new job enters only when a finished one leaves, so total WIP is constant while it can pile up wherever the line needs it. My reading: for a small business, CONWIP is the more natural fit, because one person can enforce one number ("no more than 12 open jobs") without per-station rules.
- **Projects and portfolios.** Starting a new initiative before finishing old ones raises \(L\), and since throughput is fixed by people, it raises \(W\) for everything. Multitasking also adds switching cost, so throughput often falls as WIP rises, which makes it worse than Little's law alone predicts.
- **Signal.** A hit WIP limit is information: it says where the [[theory-of-constraints|bottleneck]] is. Teams that raise the limit whenever it is hit throw that signal away.

## Where local businesses bleed money from this

- **Contractor with jobs open everywhere (illustrative).** A remodeler has 14 jobs started and finishes about 2 a week, so the average job is open 7 weeks. Crews bounce between sites, materials sit at each one, and every customer sees slow progress.
  - *Fix:* cap active jobs at 6 to 8 and finish before starting; customers wait longer to start but much less to finish, and draws come in sooner.
- **Dental lab cases (illustrative).** An office sends crowns to a lab and lets cases accumulate without tracking how many are out. When too many are out, the lab's queue grows, every case is late, and patients are rescheduled.
  - *Fix:* a simple "cases out" count with a cap agreed with the lab, and a weekly check.

## Where the analogy breaks

- A tank's excess spills; a customer's request does not vanish. The work held back must be visible in an upstream list, or the WIP limit just hides demand.
- If arrivals are lost rather than queued (callers who hang up), limiting WIP converts waiting into lost sales, which may be the wrong trade.
- Throughput is not fixed: if the cap falls below the critical WIP, the bottleneck starves. Set the cap from the bottleneck rate, then lower it slowly.
- People resist a cap that makes them look idle. My reading: the cap only survives if the owner measures lead time, not busyness.

## Links

- In this set: [[littles-law]], [[kingman-formula]], [[theory-of-constraints]], [[cost-of-delay]], [[flow-queues-moc]]
- Elsewhere in the notes: [[cognitive-load]], [[owner-bandwidth]], [[quote-to-cash]], [[generalized-capacitance]]
- Not written yet: [[critical-wip]], [[context-switching-cost]]

## Sources

- Mark L. Spearman, David L. Woodruff and Wallace J. Hopp, "CONWIP: a pull alternative to kanban," *International Journal of Production Research* 28(5), 1990, pp. 879-894. Records: https://scilit.com/publications/bf03c9ce19771ea7a63399796357fda5 and https://projectproduction.org/journal/conwip-a-pull-alternative-to-kanban/
- Wallace J. Hopp and Mark L. Spearman, *Factory Physics*, Irwin, 1996.
- Taiichi Ohno, *Toyota Production System: Beyond Large-Scale Production*, Productivity Press, 1988 (English edition).
- David J. Anderson, *Kanban: Successful Evolutionary Change for Your Technology Business*, Blue Hole Press, 2010.
