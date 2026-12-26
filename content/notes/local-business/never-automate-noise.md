---
title: "Automation cannot add information to a noisy process, so stabilize the inputs before you speed them up"
date: 2026-12-26
description: "Putting software or AI on top of an unstable, error-prone workflow produces the same errors faster; fix the information flow first, then automate."
note: concept
up: "[[diagnostic-patterns-moc]]"
wikinames: ["Never automate noise", "Golden rule of automation", "Stabilize before automating"]
tags: [local-business, automation, noise, control-charts, deming]
---

## The pattern

The golden rule of this practice: fix the information flow first (clean inputs, clear ownership, simple feedback loops), then add automation or AI to amplify it. A shop whose job tickets are half-filled, whose part codes are guessed, and whose handoffs have no owner will get faster wrong invoices, faster wrong reorders and confident AI summaries of garbage. Automation is a gain stage; it amplifies signal and noise alike.

## Math / physics anchor

**Data processing inequality.** For any chain \(X \to Y \to Z\) (job reality, ticket, automated output), \(I(X;Z) \le I(X;Y)\). Whatever processing turns the ticket into an invoice, it cannot know more about the job than the ticket did ([[data-processing-inequality]]). An AI model is part of that processing.

**Noise compounds.** If each of 6 fields on a ticket is wrong 3% of the time independently, the share of tickets with at least one error is \(1 - 0.97^6 \approx 16.7\%\) (illustrative). Automation that consumes all six fields inherits that 16.7%, and removes the human who used to catch some of it.

**Stable before optimized.** Shewhart and Deming split variation into common cause (the system's normal noise) and special cause (something specific happened) ([[common-vs-special-cause]]). Reacting to common-cause noise as if it were special makes things worse ([[tampering-doubles-variance]]). A process that is not in statistical control has no single behaviour to automate.

**The gate: an individuals chart.** Limits are \(\bar{x} \pm 3\,\overline{MR}/1.128\), with \(\overline{MR}\) the mean moving range of successive points ([[control-charts]]).

**Worked number (illustrative):** weekly invoice corrections over 12 weeks: 14, 11, 16, 12, 13, 31, 12, 15, 10, 14, 13, 12. Mean 14.4, mean moving range 5.82, upper limit 29.9. Week 6 (31) is outside: a special cause (a new tech, a price change, a broken sync). Find and remove it first. Recomputed without it, the mean is 12.9 and the limits are 4.9 to 20.9. Now the process is stable but noisy: about 13 corrections a week is what the system produces. Automating invoice creation now would lock in roughly 13 errors a week at higher speed. Reduce the common cause (better ticket form, price book) and then automate.

## Symptoms you can see in a half-day visit

- Staff describe the same task three different ways.
- Exceptions outnumber the standard case ("it depends on the customer").
- A previous software rollout "didn't work" and everyone went back to paper or spreadsheets.
- Data fields are free text where they should be choices (part names typed by hand).
- No one owns a handoff: tickets go "to the office", not to a person.

## How to measure it

1. **Error or rework count per week** for the process you want to automate (corrections, re-dos, callbacks), 10 to 20 weeks back if records allow.
2. **Input completeness:** of the last 30 records, the share with every required field correct.
3. **Variation in method:** ask three people to walk through the task; count how many steps differ.

Dollars at stake ≈ errors per week × cost per error × 52, and the same figure multiplied by the expected volume increase after automation if you automate first.

## Fix, in order

1. **Process:** write the one standard way, with an owner for each handoff and a short feedback loop (the office tells the tech the same day when a ticket was incomplete). Run the control chart until it is stable.
2. **Tooling:** constrain inputs at the source: dropdowns instead of free text, a price book, required photos, in the field-service app they already pay for. Sync systems instead of re-typing.
3. **AI last:** now a model or automation amplifies a clean signal. Keep the chart running after go-live; a jump in errors is a special cause to investigate, not a reason to add another tool.

## Traps

- **The Taylorist fix:** specifying a rigid, perfect procedure from the office and enforcing it. People route around it (shadow spreadsheets, [[shadow-it]]), which adds a new noise source.
- **Tampering:** changing the process every time one bad week appears, which is reacting to common cause ([[funnel-experiment]]).
- **"AI will clean the data":** a model can catch format errors and obvious outliers. It cannot recover a part number nobody wrote down. That is the data processing inequality again.
- **Waiting for perfection:** stable is the gate, not zero errors. A stable process with known noise can be automated with a human check on the noisy step.

## Links

- In this set: [[quote-to-cash]], [[tribal-knowledge-capture]], [[missed-call-capture]], [[bottleneck-audit]], [[diagnostic-patterns-moc]]
- Elsewhere in the notes: [[data-processing-inequality]], [[common-vs-special-cause]], [[control-charts]], [[tampering-doubles-variance]], [[funnel-experiment]], [[red-bead-experiment]], [[shadow-it]], [[metrics-observability-goodhart]], [[team-channel-capacity]]
- Not written yet: [[job-ticket-design]]

## Sources

- NIST/SEMATECH e-Handbook of Statistical Methods, section 6.3.2.2, "Individuals Control Charts" (limits \(\bar{x} \pm 3\,\overline{MR}/1.128\)): https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm
- Deming, W. E., Out of the Crisis, MIT Center for Advanced Engineering Study, 1986. Excerpts on common versus special causes and most trouble being due to the system: https://ou.edu/faculty/M/Jorge.L.Mendoza-1/DEMIN.htm
- Shewhart, W. A., Economic Control of Quality of Manufactured Product, Van Nostrand, 1931.
- Cover, T. M. and Thomas, J. A., Elements of Information Theory, 2nd ed., Wiley, 2006.
