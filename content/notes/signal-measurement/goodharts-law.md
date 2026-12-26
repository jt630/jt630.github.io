---
title: "A statistical regularity used for control tends to collapse, through at least four distinct mechanisms"
date: 2026-12-26
description: "Goodhart's 1975 wording, Strathern's popular paraphrase, and Manheim and Garrabrant's four variants with the fix each one calls for."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Goodhart's law", "Four Goodhart variants"]
tags: [goodhart, metrics, incentives, proxies, optimization]
---

This note is about the mechanisms. The state-space framing (a metric as a row of the observation matrix) lives in [[metrics-observability-goodhart]]; read that first.

## Math / physics anchor

**Wording.** Charles Goodhart, in "Problems of Monetary Management: The U.K. Experience" (published by the Reserve Bank of Australia in *Papers in Monetary Economics*, 1975), wrote that "any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes." He was describing the Bank of England's money-supply targets: relationships estimated from the past stopped holding once policy leaned on them. The paper was reprinted in 1981 in a Courakis-edited volume; I could not confirm the often-cited 1984 reprint in his *Monetary Theory and Practice* from a page I opened.

The familiar sentence, "When a measure becomes a target, it ceases to be a good measure," is Marilyn Strathern's (European Review, 1997), and she credits Keith Hoskin with calling the idea Goodhart's law. So the popular form is a 1990s paraphrase about audit culture, not Goodhart's text.

**Four variants** (Manheim and Garrabrant, 2018). Let \( V \) be the goal and \( U \) the proxy you optimize.

1. **Regressional**: \( U = V + \text{noise} \). Selecting the top \( U \) also selects for high noise, so the winners' true \( V \) is lower than their \( U \) suggests. The authors' line: selecting on an imperfect proxy "necessarily also selects for noise". This is [[regression-to-the-mean]] in optimization clothing.
2. **Extremal**: the relationship between \( U \) and \( V \) was estimated over ordinary values. Pushing \( U \) far beyond that range lands in a region where the old relationship no longer holds.
3. **Causal**: \( U \) and \( V \) were correlated through a common cause or because \( V \) drove \( U \). Intervening on \( U \) directly does not move \( V \).
4. **Adversarial**: an agent with different goals than the regulator manipulates \( U \) once it is rewarded. This is the [[principal-agent-problem]] and [[campbells-law]].

Worked regressional number (illustrative): let \( U = V + N \) with \( V \) and \( N \) independent, each with variance 1. Then \( \text{sd}(U) = \sqrt{2} \), the correlation of \( U \) with \( V \) is \( 1/\sqrt{2} \approx 0.71 \), and \( E[V \mid U = u] = u/2 \). A candidate 2 sd above average on the proxy has \( u = 2\sqrt{2} \approx 2.83 \) and an expected goal score of about 1.41 sd. About 29% of the apparent edge (0.59 of 2 sd) is noise, and the share grows as the proxy gets noisier.

## Organizational translation

| Variant | Corporate IS example | Matching fix |
|---|---|---|
| Regressional | hiring the top interview scorer; promoting the best quarter | expect regression; use longer windows, several raters |
| Extremal | uptime pushed from 99.9% to 99.999% by freezing all change | cap the target inside the range where the proxy was validated |
| Causal | more story points per sprint to "increase delivery" | measure the outcome (shipped, used) not the correlate |
| Adversarial | MTTR target: tickets closed early and reopened as new | [[paired-metrics]], audits, separate learning metrics from pay |

My reading: most small-business Goodhart failures are causal or adversarial, while most analytics-team failures are regressional and extremal. The fix differs, so name the variant before prescribing.

## Where local businesses bleed money from this

- **Dental office, causal.** The practice chases "appointments booked" because booked chairs correlated with revenue. Front desk fills the book with short recall visits; production per hour falls. *Fix:* track production per chair-hour alongside bookings.
- **Plumbing company, adversarial.** Techs get a bonus on five-star reviews. They ask only happy customers, and the review score stops tracking quality. *Fix:* the office texts every customer for feedback automatically, and the bonus moves to callback rate.

## Where the analogy breaks

"Law" overstates it: plenty of metrics survive being targets when they are close to the goal itself (cash collected, for instance) and hard to fake. The variants are a diagnostic vocabulary, not a theorem with conditions. Manheim and Garrabrant themselves wrote with AI optimization in mind; human gaming is slower and more social.

## Links

- In this set: [[campbells-law]], [[paired-metrics]], [[principal-agent-problem]], [[regression-to-the-mean]], [[soldiering]]
- Elsewhere in the notes: [[metrics-observability-goodhart]], [[state-estimation]], [[requisite-variety]], [[never-automate-noise]]
- Not written yet: [[lucas-critique]], [[metric-validation-range]]

## Sources

- David Manheim and Scott Garrabrant, "Categorizing Variants of Goodhart's Law", arXiv:1803.04585, 2018 (rev. 2019), https://arxiv.org/abs/1803.04585v4 and full text https://ar5iv.arxiv.org/html/1803.04585
- Marilyn Strathern, "'Improving ratings': audit in the British University system", *European Review* 5(3), 305-321, 1997, https://www.Gwern.net/doc/statistics/decision/1997-strathern.pdf
- Charles A. E. Goodhart, "Problems of Monetary Management: The U.K. Experience", *Papers in Monetary Economics* vol. 1, Reserve Bank of Australia, 1975 (wording verified through the two sources below, not the original).
- G. R. Steele, "What is Goodhart's Law?", https://lancaster.ac.uk/staff/ecagrs/What%20is%20Goodhart's%20Law.pdf
- Wikipedia, "Goodhart's law" (bibliographic details only), https://en.wikipedia.org/wiki/Goodhart%27s_law
