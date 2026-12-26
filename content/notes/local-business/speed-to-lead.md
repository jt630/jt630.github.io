---
title: "A lead is a decaying asset: its value falls fastest in the first minutes, so response time is a revenue line"
date: 2026-12-26
description: "The chance of reaching and qualifying an inquiry drops steeply with every minute of delay, so the first thing to measure at a service business is how long a new lead waits."
note: concept
up: "[[diagnostic-patterns-moc]]"
wikinames: ["Speed to lead", "Lead decay", "Lead response time"]
tags: [local-business, leads, queueing, decay, diagnostics]
---

## The pattern

An inquiry (web form, call, text) is worth most at the moment it arrives, because the buyer is still shopping and will book whoever reaches them first. Every minute it sits in a queue it loses value, and most of the loss happens early. At a small trade shop the queue is usually invisible: form leads land in an inbox that the owner checks at night.

## Math / physics anchor

Model the probability of contacting and qualifying a lead after delay \(t\) as exponential decay with time constant \(\tau\):

$$
P(t) = P_0\, e^{-t/\tau}
$$

The expected revenue lost to delay, per period, is

$$
\text{Lost} = N \cdot V \cdot \left(1 - \frac{P(t)}{P_0}\right)
$$

where \(N\) is leads per period and \(V\) is the expected value of a lead answered instantly (average job value times the instant close rate \(P_0\)).

**Worked number (illustrative):** 60 leads a month, average job $900, \(P_0 = 0.40\), so \(V\) is $360. Take \(\tau = 2\) hours. At a 3-hour average response, \(P/P_0 = e^{-1.5} \approx 0.223\) and the loss is about $16,780 a month. At 30 minutes, \(P/P_0 \approx 0.779\) and the loss is about $4,780. Closing that gap is worth about $12,000 a month on these assumptions.

The published numbers do not fit one \(\tau\). The Lead Response Management figure (21 times better qualification odds at 5 minutes than at 30) implies \(\tau \approx 8\) minutes; the HBR figure (over 60 times better within an hour than at 24 hours or more) implies \(\tau \approx 6\) hours. My reading: the population is a mixture, some buyers who are gone in minutes and some who wait days, so the real curve is a fast exponential stacked on a slow one. Use a single \(\tau\) only for rough sizing.

The delay itself is a queue: by [[littles-law]], average wait = leads waiting / leads handled per hour, and by [[kingman-formula]] it explodes when the person handling leads is also running jobs.

## Symptoms you can see in a half-day visit

- Web-form notifications go to one person's personal email, read in batches.
- Nobody can say, from a system, when the last form arrived and when it was answered.
- The CRM or field-service app has a "lead" status that is set days after the first contact.
- Lead sources are paid for (ads, listing sites) but nobody tracks time to first touch.
- The owner says "we call everyone back the same day", and the timestamps say otherwise.

## How to measure it

1. **Time to first meaningful contact**, per lead, for the last 30 to 60 leads: form timestamp versus first outbound call or text in the phone log. Report median and 90th percentile, not mean.
2. **Contact and booking rate by response bucket** (under 5 min, 5 to 60 min, 1 to 24 h, over 24 h). With small samples this will be noisy; it is a sanity check, not a fit.
3. **Lead volume and average job value** from the accounting system.

Dollars at stake ≈ \(N \cdot V \cdot (P_{\text{fast}} - P_{\text{now}})/P_0\), using the bucket rates you measured where you have them.

## Fix, in order

1. **Process:** name one owner of new leads per shift, with a written response standard (for example, first touch within 10 minutes during business hours). Route every source to one shared queue.
2. **Tooling:** forward form submissions to a shared inbox or the field-service app they already pay for, with a phone alert. Add an instant auto-reply that sets an expectation ("we'll call within 15 minutes") and asks two qualifying questions.
3. **AI last:** once the queue and owner exist, a model can draft the first text or summarize the inquiry for the person calling back. It cannot fix a queue nobody owns.

## Traps

- **Speed without qualification:** a fast canned reply that says nothing useful just restarts the clock.
- **The Taylorist fix:** a per-person response-time quota with a leaderboard. People game the timestamp (a "touch" that is a blank text), which is [[goodharts-law]] in action. Pair the speed metric with a booking-rate metric ([[paired-metrics]]).
- **Transferring B2B numbers blindly:** the studies below are online B2B and B2C leads, not homeowners with a burst pipe. My reading: urgent trade calls decay faster, planned remodels slower.

## Links

- In this set: [[missed-call-capture]], [[owner-bandwidth]], [[quote-to-cash]], [[bottleneck-audit]], [[diagnostic-patterns-moc]]
- Elsewhere in the notes: [[littles-law]], [[kingman-formula]], [[team-channel-capacity]], [[cost-of-delay]], [[paired-metrics]], [[goodharts-law]]
- Not written yet: [[lead-source-attribution]]

## Sources

- Oldroyd, J. B., McElheran, K., and Elkington, D., "The Short Life of Online Sales Leads," Harvard Business Review 89(3), March 2011, p. 28. Citation details from the BYU repository record: https://scholarsarchive.byu.edu/facpub/9711 and the HBR store listing: https://store.hbr.org/product/the-short-life-of-online-sales-leads/F1103B . The article page itself would not open from my environment. Its findings as quoted, in the authors' sentences, by Sue Barrett, SmartCompany, 1 July 2011: https://www.smartcompany.com.au/marketing/20110704-are-you-letting-online-leads-go-cold/ . In an audit of 2,241 US companies sent a web test lead, 37% responded within an hour, 16% in one to 24 hours, 24% took longer than 24 hours and 23% never responded; average response time among those responding within 30 days was 42 hours. In a separate analysis of 1.25 million leads at 29 B2C and 13 B2B US companies, firms that tried to contact a lead within an hour were nearly seven times as likely to qualify it as firms that waited longer, and more than 60 times as likely as firms waiting 24 hours or more.
- Elkington, D. and Oldroyd, J., "Lead Response Management" study deck (InsideSales.com, presented 2007): https://pt.slideshare.net/slideshow/insidesales-mit/1809952 . About 15,000 leads and over 100,000 call attempts at six companies; odds of contact 100 times and of qualification 21 times greater at 5 minutes than at 30. This is a vendor study by a seller of lead-response software, and the deck gives no method detail, so treat it as directional.
- Geoffrey James, "Inbound Marketing: How to Make It More Effective," Inc., 2012 (secondary summary of the same study): https://www.inc.com/geoffrey-james/inbound-marketing-how-to-make-it-more-effective.html
