---
title: "A master tech's value is a probability distribution over failures; capture it before they retire or it leaves with them"
date: 2026-12-26
description: "Expertise at a trade shop is mostly knowing which causes are likely and what to check first, and that can be recorded, turned into checklists and reviewed while the expert is still around."
note: concept
up: "[[diagnostic-patterns-moc]]"
wikinames: ["Tribal knowledge capture", "Tribal knowledge", "Tacit knowledge capture"]
tags: [local-business, knowledge, entropy, checklists, succession]
---

## The pattern

In many trade shops and offices the process lives in one head: the 30-year tech who knows which furnace model always fails at the inducer, or the office manager who knows which insurer needs which code. When that person leaves, the shop loses its model of its own work. Capture is cheap while the person is still there and willing; after they leave it is archaeology.

## Math / physics anchor

**Entropy of a diagnosis.** If a no-heat call has six possible causes with probabilities \(p_i\), the uncertainty is

$$
H = -\sum_i p_i \log_2 p_i \ \text{bits}
$$

and no sequence of yes/no checks can average fewer than \(H\) questions.

**Worked number (illustrative):** the expert's priors are \(0.5, 0.2, 0.1, 0.1, 0.05, 0.05\), so \(H \approx 2.06\) bits; a novice who treats all six as equally likely faces \(\log_2 6 \approx 2.58\) bits. Checking one cause at a time, the expert's order (most likely first) needs 2.15 checks on average; a random order needs 3.5. The expert's edge is the distribution itself, and the distribution is exactly what a good checklist encodes: the order of checks.

**Good regulator.** Conant and Ashby's theorem says every good regulator of a system must be a model of that system ([[good-regulator-theorem]]). The senior tech is the shop's model of its equipment base. Losing them drops the shop's response variety below the variety of failures it sees ([[requisite-variety]]).

**SECI.** Nonaka and Takeuchi (1995) describe knowledge moving between tacit and explicit forms: socialization (tacit to tacit, ride-alongs), externalization (tacit to explicit, talking it through), combination (explicit to explicit, assembling checklists), internalization (explicit back to tacit, a new hire practising). Capture is the externalization step, done on purpose.

## Symptoms you can see in a half-day visit

- "Ask Dave" is the answer to more than one question during your visit.
- Callbacks (repeat visits for the same problem) cluster on newer techs.
- Training is ride-alongs only; nothing written exists for the ten most common job types.
- The owner or a key person is within five years of retiring and there is no successor file.
- Job notes in the field-service app are one line ("fixed").

## How to measure it

1. **Callback rate by tech** over six months from the job history (repeat visit to same address and system within 30 days).
2. **Concentration:** for the last 50 escalations or phone-a-friend calls, who answered. If one person answers most of them, that is the single point of failure.
3. **Time to competence** for the last two hires: weeks until they ran a standard call alone.

Dollars at stake per year ≈ excess callbacks × cost per callback (labor + truck + parts) + (weeks of slower ramp × weekly margin of a productive tech). Illustrative: 8 excess callbacks a month × $180 = $1,440 a month before counting lost customers.

## Fix, in order

1. **Process:** pick the ten job types that cause most callbacks or escalations. Book one hour a week with the expert. Record them walking through a real job, or narrating one from photos, with the question "what do you check first, and why?"
2. **Tooling:** transcribe the recording (any transcription tool or the phone's own), and turn it into a short checklist per job type in the format Gawande describes: a few killer items, pause points, fits on one page. Store it where techs already look, the field-service app they already pay for, attached to the job type. The expert reviews and corrects every checklist; a new hire tests it on a real job.
3. **AI last:** a model is good at turning a messy transcript into a draft checklist and at search over the finished library. It is bad at deciding what matters; the expert's review is the quality gate.

## Traps

- **Taylor's stopwatch:** treating capture as extraction ("write down everything you know so we can replace you") triggers exactly the defensive withholding Taylor called systematic [[soldiering]]. Frame it as legacy and teaching, credit the expert by name, and pay for the hours.
- **The binder nobody opens:** a 200-page manual has high entropy and low use. One page per job type, ordered checks.
- **Capturing procedure, missing judgement:** record the "why" and the exceptions, which is where the probability mass the novice lacks lives.
- **No owner for updates:** checklists rot as equipment changes; assign a reviewer and a yearly date.

## Links

- In this set: [[owner-bandwidth]], [[never-automate-noise]], [[bottleneck-audit]], [[diagnostic-patterns-moc]]
- Elsewhere in the notes: [[good-regulator-theorem]], [[requisite-variety]], [[soldiering]], [[cognitive-load]], [[state-estimation]], [[cross-domain-translation-table]]
- Not written yet: [[succession-readiness]], [[job-ticket-design]]

## Sources

- Conant, R. C. and Ashby, W. R., "Every good regulator of a system must be a model of that system," International Journal of Systems Science 1(2), 1970, pp. 89-97.
- Shannon, C. E., "A Mathematical Theory of Communication," Bell System Technical Journal 27, 1948.
- Nonaka, I. and Takeuchi, H., The Knowledge-Creating Company, Oxford University Press, 1995.
- Gawande, A., The Checklist Manifesto, Metropolitan Books, 2009.
- Taylor, F. W., The Principles of Scientific Management, 1911, chapter 1 (definitions of natural and systematic soldiering): https://www.marxists.org/reference/subject/economics/taylor/principles/ch01.htm
