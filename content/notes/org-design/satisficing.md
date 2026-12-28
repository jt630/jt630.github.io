---
title: "An aspiration level is a stopping rule, and when search costs something the best stopping rule looks like satisficing"
date: 2026-12-26
description: "Satisficing means stopping at the first option that clears a bar; with a real search cost, setting that bar well is the optimal strategy, not a lazy one."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Satisficing", "Aspiration level", "Stopping rule"]
tags: [satisficing, herbert-simon, optimal-stopping, secretary-problem, search-cost, hiring]
---

## Math / physics anchor

Simon introduced the word in "Rational choice and the structure of the environment" (*Psychological Review*, 1956), after the 1955 QJE paper had already simplified the value of an outcome to two levels, acceptable or not. In his 1978 Nobel lecture he described the rule plainly: once an alternative meets the aspiration level, the decision maker would "terminate the search and choose that alternative." He called this mode of selection satisficing.

Two optimal-stopping results show when that rule is the right one.

**Search with a cost (reservation value).** Offers arrive one at a time, each value \(x\) drawn uniformly on \([0,1]\), each look costs \(c\), and you may stop any time. The optimal rule is: accept the first \(x \ge r\), where \(r\) satisfies "the expected gain of one more look equals its cost":

$$
c = \int_r^1 (x - r)\,dx = \frac{(1-r)^2}{2} \quad\Rightarrow\quad r = 1 - \sqrt{2c}
$$

Worked number: \(c = 0.02\) gives \(r = 0.80\). Expected looks \(= 1/(1-r) = 5\). Expected accepted value \(= (1+r)/2 = 0.90\), minus expected search cost \(5 \times 0.02 = 0.10\), nets exactly \(0.80 = r\). Quadruple the cost to \(c = 0.08\) and the bar drops to \(0.60\) with 2.5 looks. The aspiration level is a function of search cost.

**The secretary problem (no recall, ranks only, want the single best).** With \(n\) candidates seen in random order, reject the first \(\approx n/e\) and then take the first one better than everything so far. The probability of landing the best tends to \(1/e \approx 0.368\). Checked by direct computation: for \(n = 20\), reject the first 7, success probability 0.384; for \(n = 50\), reject 18, success 0.374.

My reading: the secretary rule is satisficing with the aspiration level learned from a calibration sample instead of known in advance. Both say the same thing: stop at a threshold, and set the threshold from the cost and the distribution.

## Organizational translation

- **Hiring.** "Interview until we find the perfect candidate" has no stopping rule, so it stops when someone gets tired. A written bar (must-haves plus a work sample score) is an aspiration level.
- **Vendor selection.** Corporate RFPs for small purchases often cost more in staff time than the price spread they uncover. A spend tier where "three quotes" becomes "first qualified vendor" is the reservation-value rule.
- **Adaptive aspiration.** Simon noted aspiration levels move: up when options are easy to find, down when they are scarce. A hiring bar that never moves in a tight labor market is miscalibrated, not principled.

## Where local businesses bleed money from this

- **The endless tech hire.** An HVAC shop leaves a service tech seat open for four months waiting for a unicorn. Illustrative: if a tech generates 1,500 dollars a week in gross margin, 16 weeks open is about 24,000 dollars of foregone margin, far more than the gap between a good hire and a perfect one. Fix: write the bar down before posting, and hire the first candidate who clears it.
- **Supplier dithering.** A landscaper re-shops mulch every spring. Fix: keep the incumbent unless a quote beats it by a set margin.

## Where the analogy breaks

The uniform distribution and known cost are assumptions. Real candidate quality is not drawn independently, offers can be recalled (sometimes), and you rarely know the distribution, which is why calibration samples matter. The secretary result optimizes the chance of the very best, which is usually the wrong objective: an owner wants a good tech, not the top-ranked one. Gigerenzer and colleagues also stress that Simon meant satisficing as a description of how limited minds cope, not only as a hidden optimum. Both readings are useful; the math here shows only that the two can coincide.

## Links

- In this set: [[bounded-rationality]], [[attention-economy]], [[decision-rights]]
- Elsewhere in the notes: [[cost-of-delay]], [[owner-bandwidth]], [[speed-to-lead]]
- Not written yet: [[optimal-stopping]]

## Sources

- Herbert A. Simon, "A Behavioral Model of Rational Choice," *Quarterly Journal of Economics* 69(1), 1955.
- Herbert A. Simon, "Rational choice and the structure of the environment," *Psychological Review* 63(2), 1956.
- Herbert A. Simon, "Rational Decision-making in Business Organizations," Nobel Memorial Lecture, 1978. https://www.nobelprize.org/uploads/2018/06/simon-lecture.pdf
- Florian M. Artinger, Gerd Gigerenzer, Perke Jacobs, "Satisficing: Integrating Two Traditions," *Journal of Economic Literature* 60(2), 2022. https://pure.mpg.de/pubman/item/item_3262700_19/component/file_3457640/150%20Gigerenzer_Satisficing_2022_Postprint_JH_final.pdf
