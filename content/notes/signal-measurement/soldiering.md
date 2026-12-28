---
title: "Systematic soldiering was an information asymmetry: the workers held the job's real rate, and time study was an attempt to read it without their consent"
date: 2026-12-26
description: "Taylor's account of deliberate slow work, read as a channel problem where the high-entropy knowledge sits with the worker."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Soldiering", "Systematic soldiering", "Natural soldiering"]
tags: [taylor, scientific-management, information-asymmetry, tacit-knowledge, incentives]
---

## Math / physics anchor

Frederick W. Taylor, in *The Principles of Scientific Management* (1911), defines soldiering as "deliberately working slowly so as to avoid doing a full day's work." He separates "natural soldiering" (the ordinary tendency to take it easy) from "systematic soldiering," which comes from workers' reasoning about their relations with employers, and which he says is done "with the deliberate object of keeping their employers ignorant of how fast work can be done." His reason they could get away with it: foremen knew their own knowledge "falls far short of the combined knowledge and dexterity of all the workmen under them."

A Shannon reading. Let \( R \) be the true achievable rate for a job, and \( M \) what management observes. Under piece rates, workers knew that a demonstrated high rate led to a rate cut, so they had every reason to make \( M \) independent of \( R \): output held at a conventional level regardless of capability. In the limit,

$$
I(R; M) \approx 0
$$

The worker side has high entropy (detailed knowledge of methods, tool tricks, real times); the observed output carries almost none of it. My reading: systematic soldiering is a deliberately jammed channel, the [[principal-agent-problem]] in its 1900s form, and a pure example of the adversarial variant of [[goodharts-law]]: the observed output was a statistic used for control, so the people producing it controlled it.

Taylor's answer was to open a second channel that management controlled: the stopwatch time study, plus the stated duty for management to take on "the burden of gathering together all of the traditional knowledge" workers held and reduce it to rules. In channel terms, he tried to raise \( I(R;M) \) by measuring \( R \) directly instead of through output.

## Organizational translation

- **Estimates padded against future targets.** Teams that learn their velocity becomes next quarter's commitment keep velocity flat. Same mechanism, no stopwatch.
- **Hidden workarounds.** Experienced staff keep the fast way to do a task to themselves, because sharing it raises the quota or makes them replaceable.
- **Process mining and keystroke monitoring** are the modern stopwatch: they read the output channel directly. Like time study, they capture motions, not judgment, and they invite the same countermeasures.

Why extraction by stopwatch did not settle it: the measurement was made on the worker, by the party that set the rate, so the incentive to jam the channel stayed in place. Robert F. Hoxie investigated scientific management for the U.S. Commission on Industrial Relations in 1914 to 1915 and published *Scientific Management and Labor* (1915); a secondary summary reports that he credited it with real efficiency gains but found little evidence that it protected workers. I could not open the report itself, so I make no claim here about its specific findings on time study. My reading: knowledge transfer works when the holder gains from transferring it, which is the design premise behind [[tribal-knowledge-capture]].

## Where local businesses bleed money from this

- **Retiring master tech, the friendly version.** The best service tech knows which units fail at which joint and how long a job really takes. None of it is written down. The owner gets this knowledge only if the tech has a reason to hand it over: paid hours for recorded walkthroughs, a title, a stake in training the next hire. *Fix:* pay for the knowledge capture as a job, not as an extra ([[tribal-knowledge-capture]]).
- **Flat-rate book hours set from the top.** A plumbing owner sets book times for tasks without asking the crew; crews learn that finishing early earns a tighter book next year, so jobs expand to fill the time (illustrative). *Fix:* set book hours with the crew and commit in writing not to cut them for 12 months after a demonstrated improvement.

## Where the analogy breaks

Mutual information treats the worker's knowledge as a fixed signal to be transmitted. Much of it is tacit and only exists in the doing, so even a willing worker cannot fully encode it. And soldiering was often a rational defense against real rate cuts, not a defect of character: the channel was jammed because the receiver had a record of punishing the sender. Taylor's own framing put the blame on the worker side; Deming's later view ([[red-bead-experiment]]) puts most of it on the system.

## Links

- In this set: [[principal-agent-problem]], [[goodharts-law]], [[campbells-law]], [[data-processing-inequality]], [[red-bead-experiment]]
- Elsewhere in the notes: [[taylor-shannon-moc]], [[tampering-doubles-variance]], [[team-channel-capacity]], [[tribal-knowledge-capture]], [[bounded-rationality]]
- Not written yet: [[tacit-knowledge]], [[ratchet-effect]]

## Sources

- Frederick Winslow Taylor, *The Principles of Scientific Management*, Harper & Brothers, 1911; Project Gutenberg edition, https://www.gutenberg.org/cache/epub/6435/pg6435.html
- Wikipedia, "Robert F. Hoxie" (used only for his role and the book's title and general conclusion), https://en.wikipedia.org/wiki/Robert_F._Hoxie
