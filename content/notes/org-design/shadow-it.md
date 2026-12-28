---
title: "Shadow IT is the variety the central system could not absorb, reappearing in spreadsheets and personal apps outside the regulator's view"
date: 2026-12-26
description: "When official systems cannot handle the range of real work, people build their own; the choice is to amplify sanctioned self-service or attenuate the demand, and banning alone does neither."
note: concept
up: "[[org-design-moc]]"
wikinames: ["Shadow IT", "Business-managed IT", "Unmet variety"]
tags: [shadow-it, requisite-variety, governance, low-code, spreadsheets, ashby]
---

## Math / physics anchor

Ashby's law of requisite variety, in its entropy form (see [[requisite-variety]]):

$$
H(O) \ge H(D) - H(R)
$$

Outcome variety \(H(O)\) cannot be pushed below disturbance variety \(H(D)\) minus regulator variety \(H(R)\). My reading, extending the law: in an organization, the "disturbances" are the distinct situations the work throws up, and the regulator is the set of official systems and procedures. Any variety the regulator does not absorb does not vanish. People still have to handle it, so they build their own regulators: a spreadsheet, a personal Dropbox, a free form builder, a group text. That is shadow IT.

Worked number (illustrative): an office faces 40 distinct recurring workflow needs; the official system handles 25. That leaves 15 needs handled somewhere else. In bits, \(\log_2 40 \approx 5.32\) against \(\log_2 25 \approx 4.64\); the gap is \(\log_2(40/25) \approx 0.68\) bits, meaning the official system alone cannot narrow outcomes below about 1.6 distinguishable states per situation. The count is the more useful number for a small business: 15 places where work happens off the books.

## Organizational translation

Kopper, Fürstenau and colleagues (2018) define shadow IT as software, hardware or IT service processes "used or created by business units (BUs) without alignment with or awareness of the IT organization," and separate it from **business-managed IT**, which is "overtly created/procured or managed by business entities," either aligned with IT or under split responsibility. Their point: the same spreadsheet is a risk when hidden and a legitimate tool when visible and registered. They argue that banning these systems is generally unreasonable because the underlying needs are valid, and recommend awareness, monitoring, categorizing by criticality, moving critical pieces (data, security, infrastructure) to IT, and giving business units controlled platforms with guardrails.

Response options, in [[attenuators-and-amplifiers|Ashby-Beer terms]]:

**Amplify the regulator** (raise \(H(R)\))
- Sanctioned low-code or form tools with logging, so local builders work inside guardrails.
- Self-service reports and templates so a need does not require a ticket.
- A fast lane: requests under a size limit get built in days, not quarters.

**Attenuate the disturbance** (lower \(H(D)\))
- Standardize the work so fewer distinct cases exist (one intake form instead of five).
- Drop needs that are not worth serving, explicitly, so people know the answer is "no" rather than "later."

**Make the covert overt** (improve observability)
- An amnesty inventory: list every spreadsheet and app the work depends on, without blame.

A ban without amplification lowers visibility, not variety: the work moves further out of sight. See [[metrics-observability-goodhart]].

## Where local businesses bleed money from this

- **The tech's personal phone.** HVAC techs text photos of nameplates and quotes to customers from personal phones because the field app cannot. When a tech quits, the customer history leaves too. Illustrative: a departing tech with 200 regular customers' threads. Fix: a shared business texting number on every phone (amplify), with the field app as the system of record.
- **The office manager's master spreadsheet.** A dental office tracks unscheduled treatment in a personal spreadsheet because the practice software's report is unusable. Fix: keep the spreadsheet but move it to a shared, backed-up location with a named owner (make it overt), then check whether the practice software can replace it.

## Where the analogy breaks

Ashby's law assumes a well-defined disturbance set and regulator; real needs are fuzzy, overlapping and change monthly, so the bit counts above are illustrative only. Not all shadow IT is unmet variety: some is preference, habit or avoidance of oversight, and some covers real security or compliance risk that no amount of amplification justifies. I did not open quantitative prevalence studies this session, so this note makes no claim about how common shadow IT is.

## Links

- In this set: [[team-topologies]], [[decision-rights]], [[attention-economy]], [[galbraith-information-processing]]
- Elsewhere in the notes: [[requisite-variety]], [[attenuators-and-amplifiers]], [[good-regulator-theorem]], [[viable-system-model]], [[metrics-observability-goodhart]], [[tribal-knowledge-capture]]
- Not written yet: [[spreadsheet-inventory]]

## Sources

- W. Ross Ashby, *An Introduction to Cybernetics*, Chapman & Hall, 1956.
- Andreas Kopper, Daniel Fürstenau, Stephan Zimmermann, Stephan Klotz, Christopher Rentrop, Hannes Rothe, Susanne Strahringer, Markus Westner, "Shadow IT and Business-Managed IT: A Conceptual Framework and Empirical Illustration," *International Journal of IT/Business Alignment and Governance* 9(2), 2018, pp. 53 to 71. https://tu-dresden.de/bu/wirtschaft/isih/ressourcen/dateien/paper/IJITBAG-Kopper-Fuerstenau-et-al-2018-Shadow-IT-and-Business-Managed.pdf
- Steffi Haag and Andreas Eckhardt, "Shadow IT," *Business & Information Systems Engineering* 59(6), 2017, pp. 469 to 473 (landing page only; full text not read). https://ideas.repec.org/a/spr/binfse/v59y2017i6d10.1007_s12599-017-0497-x.html
