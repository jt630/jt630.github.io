---
title: "Variety engineering balances a regulator by subtracting bits from what comes in and adding bits to what goes out"
date: 2026-12-26
description: "Beer's attenuators cut the variety of demands reaching a regulator and amplifiers raise the variety of its responses; in log units the arithmetic is subtraction, so you can size each side before you build anything."
note: concept
up: "[[control-cybernetics-moc]]"
wikinames: ["Attenuators and amplifiers", "Variety engineering"]
tags: [variety, beer, ashby, attenuation, amplification, service-design]
---

## Math / physics anchor

Variety \(V\) is the number of distinguishable states. In bits, \(v = \log_2 V\). Ashby's law (see [[requisite-variety]]) in log form:

$$
v(O) \ge v(D) - v(R)
$$

\(D\) is the disturbance (demand) variety reaching the regulator, \(R\) the regulator's response variety, \(O\) the variety left in outcomes. Beer's design move is to stop treating \(v(D)\) and \(v(R)\) as given:

- An **attenuator** is a filter with a many-to-one map on incoming states: \(v(D') = v(D) - a\), \(a\) bits removed.
- An **amplifier** is a one-to-many map on outgoing responses: \(v(R') = v(R) + b\), \(b\) bits added.

Balance requires \(v(D) - a \le v(R) + b\). Because these are logs, doubling the response options adds exactly 1 bit, and a menu that collapses 300 request types into 24 removes \(\log_2(300/24) \approx 3.64\) bits.

## Catalog

**Attenuators (cut incoming variety):**

- Intake forms with required fields and picklists.
- Menus and standard products: three maintenance tiers instead of bespoke quotes.
- SLAs and published hours: they remove "now" as a demand state.
- Service catalogs and "we don't do that" lists.
- Batching and appointment windows.
- Minimum job sizes and service-area boundaries.

**Amplifiers (raise response variety):**

- Delegation with written limits (a tech can approve up to a set dollar amount).
- Self-service: online booking, password resets, a FAQ that answers the top questions.
- Runbooks and decision trees, so a junior person can produce a senior person's responses.
- Training and cross-training.
- Templates, price books, APIs and integrations.

Both work in both directions of a recursion: a [[viable-system-model|VSM]] metasystem attenuates what it hears from below (reports, exceptions only) and amplifies what it sends down (policy that units apply themselves).

## Worked example (illustrative numbers)

A 12-person landscaping company's office fields about 300 distinguishable request types a season (\(v(D) = \log_2 300 \approx 8.23\) bits). The owner plus one office person can reliably produce about 12 distinct responses without a callback (\(v(R) \approx 3.58\) bits). Residual: \(8.23 - 3.58 = 4.64\) bits, about \(2^{4.64} \approx 25\) outcome classes that go unregulated (wrong quote, missed follow-up, "we'll call you back").

- **Attenuate:** a 24-item service menu on the website and phone script (\(\log_2 24 \approx 4.58\) bits). Out-of-menu requests go to a weekly custom-quote slot.
- **Amplify:** a price book and a decision tree that let the office person and the crew leads produce 24 standard responses (\(4.58\) bits).
- Residual on the menu path: \(4.58 - 4.58 = 0\) bits. The custom slot handles the rest with the owner's full attention.

## Organizational translation

- **Corporate service desk.** Hundreds of request types meet a 40-item catalog. Catalog alone is pure attenuation: unmet variety reappears as email to a favorite engineer or as [[shadow-it]]. Pair it with amplifiers: self-service for the top ten, delegated admin rights for business-unit power users.
- **Change management.** Standard changes (pre-approved templates) are an amplifier for the team and an attenuator for the board, which now sees only nonstandard changes.

## Where local businesses bleed money from this

- **The "call for a quote" website.** Every visitor becomes a unique phone call. Fix: publish three priced packages and a form for everything else.
- **Techs who must call the office for every add-on.** A plumber on site cannot price a water heater flush, so the upsell dies. Fix: a laminated price card and authority up to a set amount.

## Where the analogy breaks

Bits count distinguishable states, not their frequency or cost. A rare but expensive request type is one state in this arithmetic and may deserve more regulator attention than fifty cheap ones. Over-attenuation also has a cost Ashby's law does not show: customers you filtered out go elsewhere. My reading: use entropy (frequency-weighted) when you have data, and raw counts as a first sizing.

## Links

- In this set: [[viable-system-model]], [[good-regulator-theorem]], [[leverage-points]], [[control-cybernetics-moc]]
- Elsewhere in the notes: [[requisite-variety]], [[team-channel-capacity]], [[missed-call-capture]], [[owner-bandwidth]], [[cognitive-load]], [[decision-rights]]
- Not written yet: [[shadow-it]], [[service-menu-design]]

## Sources

- Stafford Beer, *The Heart of Enterprise*, Wiley, 1979.
- Stafford Beer, *Brain of the Firm*, Allen Lane, 1972.
- W. Ross Ashby, *An Introduction to Cybernetics*, Chapman & Hall, 1956.
