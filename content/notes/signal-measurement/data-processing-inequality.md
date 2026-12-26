---
title: "No summary, handoff or re-keying step can add information about the original event; each one can only keep or lose it"
date: 2026-12-26
description: "The data processing inequality for a Markov chain, a worked cascade of noisy handoffs, and what it means for reports, escalations and paper forms."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Data processing inequality", "DPI", "Handoff information loss"]
tags: [information-theory, shannon, handoffs, reporting, mutual-information]
---

## Math / physics anchor

If \( X \to Y \to Z \) is a Markov chain (\( Z \) depends on \( X \) only through \( Y \)), then

$$
I(X;Z) \le I(X;Y)
$$

where \( I \) is mutual information. Equality needs \( Z \) to be a sufficient statistic of \( Y \) for \( X \). A special case: for any function \( g \), \( I(X; g(Y)) \le I(X;Y) \). Processing, however clever, cannot recover what an earlier stage dropped (Cover and Thomas, *Elements of Information Theory*).

**Worked cascade.** Model each handoff as a binary symmetric channel: a yes/no fact (urgent or not, warranty or not) is flipped with probability \( p \). Two handoffs in series flip it if exactly one flips:

$$
p_2 = 2p(1-p), \qquad p_n = \frac{1 - (1-2p)^n}{2}
$$

Capacity of a BSC is \( C = 1 - H(p) \) bits per use, with \( H(p) = -p\log_2 p - (1-p)\log_2(1-p) \). Computed with python3:

| Per-hop error \( p \) | 1 hop: \( C \) | 2 hops: \( p_2 \), \( C \) | 3 hops: \( p_3 \), \( C \) |
|---|---|---|---|
| 0.05 | 0.714 | 0.095, 0.547 | 0.1355, 0.428 |
| 0.10 | 0.531 | 0.18, 0.320 | 0.244, 0.198 |

A 10% error per handoff leaves well under half the information after three hops, and \( p_n \to 1/2 \) (pure noise) as hops pile up. The loss is geometric in \( (1-2p) \), not linear.

## Organizational translation

- **Executive summaries.** A status report is \( g(Y) \) of the team's knowledge \( Y \), which is itself a noisy image of the system \( X \). The summary cannot tell the executive more about \( X \) than the team knew, and RAG colors (three symbols, at most \( \log_2 3 \approx 1.58 \) bits) cap it hard.
- **Escalation chains.** L1 to L2 to L3 support, each re-describing the problem in the ticket. Every rewrite is a channel. The fix is to carry the original evidence (logs, screenshots, the customer's words) forward unchanged, so later stages read \( Y \) rather than a summary of a summary.
- **Approval chains**: the approver sees the requester's framing, never the situation.
- **Dashboards** built on aggregated tables cannot answer questions the aggregation discarded; keep access to the raw events ([[metrics-observability-goodhart]]).

My reading: the DPI is the information-theory form of "go and see". Direct observation of \( X \) is the only way to beat the chain, which is why [[state-estimation]] and periodic inspection matter.

## Where local businesses bleed money from this

- **HVAC paper tickets re-keyed into QuickBooks.** Tech writes the job on paper (hop 1), office reads handwriting (hop 2), types into invoicing (hop 3). If each hop drops or garbles a billable line 5% of the time (illustrative), about 14% of lines come out wrong after three hops by the formula above, and a dropped line is lost revenue. *Fix:* one capture point: the tech enters parts and labor on a phone at the job, and the invoice is generated from that record ([[quote-to-cash]]).
- **Dental phone message to dentist.** Patient tells the receptionist, receptionist writes a sticky note, assistant relays it. The clinical detail that mattered is the first thing to go. *Fix:* the patient's own words go into the chart message verbatim, with a structured "reason" field beside it.

## Where the analogy breaks

Handoffs in a business are not memoryless BSCs: the second person can ask the first a clarifying question, which is feedback and is not covered by the simple Markov chain (it breaks the \( X \to Y \to Z \) structure). Errors are also correlated (the same bad handwriting fools everyone). And a good summary can raise the decision value of information for a busy reader even while lowering its mutual information with the original, because the reader's own channel is the bottleneck ([[team-channel-capacity]]).

## Links

- In this set: [[soldiering]], [[campbells-law]], [[control-charts]]
- Elsewhere in the notes: [[team-channel-capacity]], [[cross-domain-translation-table]], [[metrics-observability-goodhart]], [[state-estimation]], [[attenuators-and-amplifiers]], [[quote-to-cash]], [[tribal-knowledge-capture]]
- Not written yet: [[single-point-of-capture]]

## Sources

- Thomas M. Cover and Joy A. Thomas, *Elements of Information Theory*, 2nd ed., Wiley, 2006.
- Claude E. Shannon, "A Mathematical Theory of Communication", *Bell System Technical Journal*, 1948.
