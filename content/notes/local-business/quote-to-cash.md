---
title: "Quote-to-cash is a pipeline of stocks and handoffs, and every re-keyed paper ticket is a noisy channel that leaks billable work"
date: 2026-12-26
description: "Work at a service business flows from lead to quote to job to invoice to payment; the money sits in the stocks between steps and leaks at each manual handoff."
note: concept
up: "[[diagnostic-patterns-moc]]"
wikinames: ["Quote to cash", "Quote-to-cash pipeline"]
tags: [local-business, cash-flow, stocks-and-flows, invoicing, diagnostics]
---

## The pattern

Every job moves through five stocks: leads waiting, quotes out, jobs scheduled, jobs done but not invoiced, invoices unpaid. Cash arrives only at the end. Small shops usually look at the first stock (are we busy?) and the last (is the bank balance okay?), and miss the middle, where finished work waits days to be billed and paper tickets lose line items on the way into the accounting system.

## Math / physics anchor

**Stocks and flows.** Each stage is a tank: \(\frac{dS_i}{dt} = \text{inflow}_i - \text{outflow}_i\). By [[littles-law]], the average time a job spends in a stage is \(W_i = S_i / \lambda\). Total lead time is the sum of the stage times, so a three-day invoicing lag counts as much as a three-day quoting lag.

**Days sales outstanding** measures the last tank:

$$
\text{DSO} = \frac{\text{accounts receivable}}{\text{revenue over the period}} \times \text{days in period}
$$

**Worked number (illustrative):** receivables $180,000, quarterly revenue $540,000, 90 days: DSO = 30 days. Daily revenue is $6,000, so cutting DSO to 18 days frees 12 × $6,000 = $72,000 of cash once. At a 10% cost of capital (a credit line, say) that is $7,200 a year in carrying cost, plus the line they no longer need to draw.

**Re-keying as a noisy channel.** A tech writes a ticket, the office types it into accounting. By the [[data-processing-inequality]], the invoice can contain no more information about the job than the ticket did, and typing only subtracts. Illustrative: 400 tickets a month, 3% with a missed billable line averaging $85, is $1,020 a month ($12,240 a year) of work done and never billed.

## Symptoms you can see in a half-day visit

- A stack or tray of completed tickets waiting for "invoice day".
- Techs' handwriting being deciphered at the front desk; calls to techs asking what a part was.
- Quotes built in a word processor and tracked in someone's memory; no list of open quotes with dates.
- Invoices sent by mail, or by email without a pay link.
- Collections happen when the owner notices the bank balance.

## How to measure it

1. **Stage times** for the last 30 jobs: lead date, quote sent, quote accepted, job completed, invoice sent, payment received. Median each gap.
2. **DSO** from the accounting system's receivables and revenue for the last full quarter, plus an aging report (DSO averages hide a few very old invoices).
3. **Ticket-to-invoice fidelity:** pull 20 paper tickets and their invoices; count missing or wrong lines.

Dollars at stake per year ≈ (DSO now − DSO target) × daily revenue × cost of capital + monthly re-key leak × 12 + lost quotes from slow quoting (see [[speed-to-lead]]).

## Fix, in order

1. **Process:** set a rule that a job is invoiced the day it is completed, by a named person. Keep one list of open quotes with a follow-up date. Standard payment terms printed on every quote.
2. **Tooling:** capture the ticket once, at the source: the field-service app they already pay for (or a simple digital form on the tech's phone) with a price book of common parts and labor, synced to the accounting system so nobody re-types. Email or text invoices with a pay link; automatic reminders at 7, 14 and 30 days.
3. **AI last:** a model can read photos of the remaining paper tickets, draft quote follow-up messages, or flag invoices that look short against the job type. It amplifies a clean pipeline; on a messy one it bills the wrong things faster ([[never-automate-noise]]).

## Traps

- **Optimizing one stage:** shaving quote time while invoices sit a week just moves the stock downstream ([[theory-of-constraints]]).
- **The Taylorist fix:** demanding techs fill twenty mandatory fields on a phone in a crawlspace. Data quality falls, because people enter anything to close the form. Keep the field form short and let the price book do the work.
- **DSO as the only metric:** pushing DSO down by being harsh with good customers loses repeat business. Pair it with repeat-customer rate ([[paired-metrics]]).
- **Seasonality:** compare DSO to the same quarter last year, not last month.

## Links

- In this set: [[speed-to-lead]], [[owner-bandwidth]], [[never-automate-noise]], [[bottleneck-audit]], [[diagnostic-patterns-moc]]
- Elsewhere in the notes: [[stocks-and-flows]], [[littles-law]], [[data-processing-inequality]], [[theory-of-constraints]], [[cost-of-delay]], [[paired-metrics]], [[feedback-delay-oscillation]]
- Not written yet: [[price-book]], [[job-ticket-design]]

## Sources

- AccountingTools, "Days sales outstanding calculation and usage" (formula, and caveats on seasonality, payment terms and averaging): https://www.accountingtools.com/articles/days-sales-outstanding-calculation-and-usage.html
- Little, J. D. C., "A Proof for the Queuing Formula: L = λW," Operations Research 9(3), 1961.
- Cover, T. M. and Thomas, J. A., Elements of Information Theory, 2nd ed., Wiley, 2006 (data processing inequality).
- Sterman, J. D., Business Dynamics: Systems Thinking and Modeling for a Complex World, McGraw-Hill, 2000 (stocks and flows).
