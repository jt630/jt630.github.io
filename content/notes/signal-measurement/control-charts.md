---
title: "An individuals chart draws the line between noise and signal from the data's own point-to-point variation"
date: 2026-12-26
description: "How to build an XmR (individuals and moving range) chart by hand, why the constants are 2.66 and 3.268, and a worked example on weekly ticket counts."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Control charts", "XmR chart", "Individuals chart", "Process behavior chart"]
tags: [shewhart, wheeler, xmr, control-charts, spc]
---

## Math / physics anchor

For one value per period (a week's tickets, a month's revenue) use the **XmR chart** (individuals and moving range). With values \( x_1, \dots, x_n \):

- Moving ranges: \( mR_i = \lvert x_i - x_{i-1} \rvert \) for \( i = 2,\dots,n \). Average them to get \( \overline{mR} \).
- Estimate the short-term sigma as \( \hat\sigma = \overline{mR} / d_2 \), where \( d_2 = 1.128 \) is the expected range of two independent standard normal draws (\( 2/\sqrt{\pi} \approx 1.128 \)).
- Natural process limits:

$$
\bar{x} \pm 3\hat\sigma = \bar{x} \pm \frac{3}{d_2}\,\overline{mR} = \bar{x} \pm 2.66\,\overline{mR}
$$

- Upper range limit for the mR chart: \( URL = D_4\,\overline{mR} = 3.268\,\overline{mR} \), where \( D_4 = 1 + 3 d_3/d_2 \) with \( d_3 = 0.853 \) for \( n = 2 \). There is no lower range limit.

Why the moving range and not the overall standard deviation: the global sd absorbs any shifts and trends, so it inflates the limits and hides the very signals you want. The moving range only sees neighbor-to-neighbor noise.

Detection rules (the Western Electric handbook, 1956, in brief): (1) one point beyond 3 sigma; (2) two of three successive points beyond 2 sigma on the same side; (3) four of five beyond 1 sigma on the same side; (4) eight successive points on one side of the center line. Each added rule raises sensitivity and the false-alarm rate; most small-business charts need only rules 1 and 4.

### Worked example (illustrative data)

A service desk logs these weekly ticket counts: 42, 38, 45, 40, 47, 39, 44, 41, 36, 43, then 62 in week 11 and 40 in week 12.

Baseline on weeks 1 to 10 (computed with python3):
- \( \bar{x} = 41.5 \), moving ranges 4, 7, 5, 7, 8, 5, 3, 5, 7, so \( \overline{mR} = 5.67 \).
- Limits: \( 41.5 \pm 2.66 \times 5.67 \) gives **26.4 to 56.6**. \( \hat\sigma = 5.02 \).
- URL \( = 3.268 \times 5.67 = 18.5 \).

Week 11 at 62 is above 56.6, and its moving range of 19 exceeds 18.5. Two independent signals: something happened that week (a release, an outage, a password-expiry wave). Week 12 at 40 says it was an event, not a new level.

Now the trap: compute the limits on all 12 weeks instead. The spike inflates \( \overline{mR} \) to 8.36 and the limits widen to **20.8 to 65.3**, so week 11 sits inside its own limits. Limits should come from a period you believe was stable, and be revised only when you can name a change.

## Organizational translation

- **Dashboards with red/green against a target** confuse the voice of the customer (target) with the voice of the process (limits). A stable process with limits 26 to 57 will "miss" a target of 40 about half the time forever. Only a system change moves the limits.
- **Weekly status reports** become: is any point outside the limits, is there a run of eight? If not, there is nothing to explain, and the meeting gets its time back.
- **Incident and change volumes**, lead times from [[littles-law]] and queue lengths from [[kingman-formula]] are all chartable this way.

## Where local businesses bleed money from this

- **Retail shop, weekly sales.** An owner reacts to each week against last week. The difference of two stable weeks has sd \( \sqrt{2}\,\hat\sigma \), so with a short-term sigma of $2,000 a week (illustrative) a $2,800 swing is about one sd of pure noise. *Fix:* one XmR chart on a whiteboard, updated Monday, act only on rule 1 or 4.
- **Plumbing company, average ticket.** A new price sheet goes in, and the next three weeks look higher. *Fix:* keep the old limits; if the next eight weeks all sit above the old center line, the change worked; if not, it was noise.

## Where the analogy breaks

XmR assumes points are roughly independent. Strongly autocorrelated data (daily inventory levels, running balances) produce narrow limits and false alarms; chart the changes or a weekly sample instead. Counts below about 5 per period are lumpy; use rates over longer periods. With fewer than about 15 to 20 baseline points the limits themselves are noisy, so treat early signals as provisional.

## Links

- In this set: [[common-vs-special-cause]], [[red-bead-experiment]], [[funnel-experiment]], [[regression-to-the-mean]]
- Elsewhere in the notes: [[tampering-doubles-variance]], [[littles-law]], [[kingman-formula]], [[state-estimation]], [[team-channel-capacity]]
- Not written yet: [[attribute-charts-for-small-counts]], [[seasonal-baselines]]

## Sources

- Donald J. Wheeler, *Understanding Variation: The Key to Managing Chaos*, SPC Press, 1993.
- Walter A. Shewhart, *Economic Control of Quality of Manufactured Product*, Van Nostrand, 1931.
- Western Electric Company, *Statistical Quality Control Handbook*, 1956.
- NIST/SEMATECH e-Handbook of Statistical Methods, individuals control charts, https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm
- SPC for Excel, "Ten Things to Know When Using the Individuals Control Charts", https://www.spcforexcel.com/knowledge/variable-control-charts/ten-things-to-know-when-using-individuals-control-charts/
