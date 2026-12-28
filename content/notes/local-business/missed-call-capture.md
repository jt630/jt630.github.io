---
title: "A trade shop's phone is a loss system: a call that finds every line busy is usually a customer gone, not a customer waiting"
date: 2026-12-26
description: "When the people who answer the phone are on jobs, calls are blocked rather than queued, and Erlang's loss formula sizes how many walk away."
note: concept
up: "[[diagnostic-patterns-moc]]"
wikinames: ["Missed-call capture", "Missed calls", "Call blocking"]
tags: [local-business, phones, erlang, queueing, diagnostics]
---

## The pattern

A homeowner with no heat calls the first number on the list. If nobody picks up, most do not leave a message; they call the next company. So a small shop's phone behaves like a telephone exchange with no waiting room: calls that arrive when every answerer is busy are lost. The fix is to add servers (people, forwarding, a text-back) or shorten holding time, not to tell the owner to "answer more".

## Math / physics anchor

Erlang's loss model (M/G/c/c: Poisson arrivals, any holding-time distribution with mean \(h\), \(c\) servers, blocked calls cleared). Offered load in erlangs is \(A = \lambda h\). The probability a call finds all \(c\) servers busy is Erlang B:

$$
B(c, A) = \frac{A^c / c!}{\sum_{k=0}^{c} A^k / k!}
$$

and it is easiest to compute by recursion: \(B(0,A) = 1\), \(B(k,A) = \dfrac{A\,B(k-1,A)}{k + A\,B(k-1,A)}\).

**Worked number (illustrative):** in a peak-season busy hour an HVAC shop gets 10 calls averaging 4.8 minutes, so \(A = 10 \times 0.08\,\text{h} = 0.8\) erlang.

| Who can answer | c | Calls blocked |
|---|---|---|
| Office person alone (owner on a roof) | 1 | 44.4% |
| Office person plus owner | 2 | 15.1% |
| Load 1.0 erlang, three answerers | 3 | 6.3% |

(Computed in python3 by both the direct formula and the recursion.) Going from one answerer to two cuts blocking by about two thirds. This is why call forwarding to a second phone, or an answering service, beats any amount of effort by the one person at the desk.

## Symptoms you can see in a half-day visit

- One main number rings one desk phone, and the office person also does dispatch, billing and walk-ins.
- The owner's cell is the real business line, and it is in their pocket on a ladder.
- Voicemail greeting is generic, full, or says "leave a message" with no promise of when.
- No one can produce a count of missed calls last week. The phone system has the log; nobody looks.
- After 5 pm the line goes to voicemail, but the shop does emergency work.

## How to measure it

1. **Missed-call rate by hour of day** from the phone system or carrier call log for two to four weeks (rang, not answered, no callback within 15 minutes).
2. **Share of missed callers who are new prospects**: match missed numbers against the customer list.
3. **Callback recovery**: of missed new callers, how many were reached and booked later.

Dollars at stake per month ≈ calls × miss rate × share new × (1 − recovery rate) × booking rate if answered × average ticket. **Illustrative:** 400 × 0.25 × 0.5 × 0.8 × 0.6 × $450 = $10,800.

## Fix, in order

1. **Process:** decide who answers in each hour block, including after hours, and write a 30-second intake script (name, address, problem, urgency). Change the voicemail greeting to promise a text within minutes.
2. **Tooling:** a call-tracking line or the phone system they already pay for, set to ring a second person after three rings; a missed-call text-back that sends a short message and a link to a two-question form; an answering service for overflow and after hours. Log every missed call to the same queue as web leads ([[speed-to-lead]]).
3. **AI last:** an AI intake agent can take the after-hours call or triage texts once the intake script, the routing rules and the human callback owner already exist. It is a server added to the pool, and it needs a human to hand off to.

## Traps

- **Text-back as the whole fix:** it recovers some callers, but if nobody owns the replies it just moves the leak from the phone to the text inbox.
- **The Taylorist fix:** making the office person answer every call while also doing billing. Utilization goes up, holding times stretch, and the billing queue rots ([[kingman-formula]]). Split the roles or add a server.
- **Retrials:** Erlang B assumes blocked callers vanish. Some call back, which raises effective load at peak; the model undercounts congestion when retries are common.
- **Trusting the owner's estimate:** owners routinely believe they answer nearly every call; the log decides.

## Links

- In this set: [[speed-to-lead]], [[owner-bandwidth]], [[bottleneck-audit]], [[never-automate-noise]], [[diagnostic-patterns-moc]]
- Elsewhere in the notes: [[team-channel-capacity]], [[kingman-formula]], [[littles-law]], [[requisite-variety]]
- Not written yet: [[after-hours-triage]]

## Sources

- Erlang B formula and lost-call assumption: Wikiversity, "Teletraffic engineering/Blocking": https://en.wikiversity.org/wiki/Teletraffic_engineering/Blocking ; Wolfram Language reference, ErlangB (M/M/c/c loss probability, \(a = \lambda/\mu\)): https://reference.wolfram.com/language/ref/ErlangB.html?view=all . Original: A. K. Erlang, 1917.
- Quo (a business phone-system vendor, formerly OpenPhone), "Nearly half of business calls go unanswered," 15 December 2026: https://www.quo.com/blog/business-call-answer-rate/ . Vendor's own study of 38.9 million inbound calls to small businesses on its platform, August to October 2026: of calls that rang through to a person, 53% were answered live and 47% were not. The post also states that only 15% of callers leave a voicemail; I could not tell from the page whether that figure comes from the same dataset. Bias: the sample is the vendor's own customers, and the post sells call-routing and AI-answering products.
- Service Direct (a pay-per-call advertising company), "2019 Home Service Call Performance Report," 7 August 2019: https://blog.servicedirect.com/home-service-call-performance-report . Vendor's own review of 1,000 recorded calls to 94 home-service businesses from its ad campaigns: owners estimated a 97% answer rate, measured was 66%; third-party answering services answered 99%. Bias: calls only from its own ad campaigns, gathered for commercial purposes, as the report itself says.
