---
title: "Information consumes the attention of its recipients, so every new report, alert or dashboard draws down a fixed bandwidth"
date: 2026-12-26
description: "Attention is the scarce input in an information-rich organization; a system that adds information without filtering it lowers the useful signal everyone receives."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Attention economy", "Poverty of attention", "Attention as bandwidth"]
tags: [attention, herbert-simon, information-overload, notifications, dashboards, shannon]
---

## Math / physics anchor

Simon, 1971, in "Designing Organizations for an Information-Rich World": "a wealth of information creates a poverty of attention." The surrounding argument (p. 40 to 41 of the Greenberger volume) is that information consumes the attention of its recipients, so the design problem is allocating attention efficiently among the sources competing for it.

The Shannon-Hartley form makes the constraint concrete:

$$
C = B \log_2\!\left(1 + \frac{S}{N}\right)
$$

with \(C\) the useful rate (bits per second), \(B\) the bandwidth, \(S/N\) the signal-to-noise power ratio. My reading of the mapping: \(B\) is a person's attention (hours per day they can actually read and think), \(S\) is the information that would change a decision, \(N\) is everything else that arrives on the same channel.

Worked number (illustrative, treating counts as power ratios, which is only an analogy): hold \(B\) fixed. At \(S/N = 10\), each unit of bandwidth carries \(\log_2 11 \approx 3.46\) bits. Add enough low-value alerts to bring \(S/N\) to 1 and it carries 1.0 bit. At \(S/N = 0.25\) it carries 0.32 bits. Bandwidth did not change; useful throughput fell by a factor of about 10. Adding information lowered the information received.

Simon's design conclusion follows (p. 42): an information-processing subsystem "will reduce the net demand on the rest of the organization's attention only if it absorbs more information" than it produces. In plain terms, it has to filter and summarize, not forward.

## Organizational translation

- **Notification sprawl.** Every tool (ticketing, CRM, monitoring, chat) defaults to "notify." The sum is \(N\). Alert fatigue in operations teams is this equation: when 95 percent of pages are noise, the real one is missed.
- **Dashboards.** A dashboard with 40 tiles spends the reader's attention on 40 things to say maybe one thing. A good one is an [[attenuators-and-amplifiers|attenuator]]: three numbers, each with a threshold that says act or ignore. See [[metrics-observability-goodhart]].
- **Meetings and CCs.** Reply-all and status meetings broadcast to everyone the information that matters to a few. Cost scales with recipients times minutes.
- **Reports nobody reads.** A report that no one acts on is pure \(N\) for the people who skim it.

## Where local businesses bleed money from this

- **The owner's phone.** A contractor owner gets every supplier email, every review alert, every QuickBooks notice and every crew text on one device. Illustrative: 80 pings a day, 6 that need the owner. The urgent customer callback sits under 20 promotional emails and goes cold. Fix: route by sender and type so the owner's channel carries only what needs the owner; everything else lands in a daily digest the office manager clears. See [[owner-bandwidth]].
- **Software that alerts on everything.** A dental practice's scheduling system flags every unconfirmed appointment equally, so the front desk ignores all flags. Fix: flag only unconfirmed high-value appointments within 48 hours.

## Where the analogy breaks

Shannon capacity is a property of a channel with Gaussian noise and a fixed bandwidth. Human attention is not fixed during a day, noise is not independent of signal (an irrelevant alert can still trigger a context switch that costs more than its reading time), and "signal" depends on the reader and moment. My reading: use the equation for direction (filtering raises useful throughput) and not for magnitude. Also, some redundancy is good: a critical alarm repeated on two channels is error correction, not noise.

## Links

- In this set: [[bounded-rationality]], [[cognitive-load]], [[galbraith-information-processing]], [[shadow-it]]
- Elsewhere in the notes: [[team-channel-capacity]], [[metrics-observability-goodhart]], [[attenuators-and-amplifiers]], [[owner-bandwidth]], [[data-processing-inequality]]
- Not written yet: [[alert-fatigue]]

## Sources

- Herbert A. Simon, "Designing Organizations for an Information-Rich World," in Martin Greenberger (ed.), *Computers, Communications, and the Public Interest*, Johns Hopkins Press, 1971 (quotes on pp. 40 and 42). PDF opened: https://www.Gwern.net/doc/design/1971-simon.pdf
- Claude E. Shannon, "A Mathematical Theory of Communication," *Bell System Technical Journal*, 1948.
