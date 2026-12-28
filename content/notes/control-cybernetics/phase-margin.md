---
title: "Phase margin is the lag a loop can still absorb before it oscillates, and every week of reporting delay spends some of it"
date: 2026-12-26
description: "A pure delay adds phase lag equal to frequency times delay without changing gain, so a correction loop that was well damped with weekly data rings with monthly data and goes unstable past a computable delay."
note: concept
up: "[[control-cybernetics-moc]]"
wikinames: ["Phase margin", "Stability margin"]
tags: [phase-margin, nyquist, bode, delay, stability, control]
---

## Math / physics anchor

Take the open-loop transfer function \(L(s)\) (controller times plant, around the loop once). On a Bode plot, the **gain crossover** \(\omega_c\) is where \(\lvert L(j\omega_c)\rvert = 1\). The **phase margin** is

$$
\mathrm{PM} = 180^\circ + \angle L(j\omega_c)
$$

It is how much extra lag at crossover would put the loop exactly on the Nyquist critical point \(-1\), where it oscillates without decay. Bigger PM means more damping.

**Rule of thumb.** For a loop whose closed-loop behavior is close to a standard second-order system, \(\zeta \approx \mathrm{PM}/100\) with PM in degrees, for PM below about 60°. Checked against the exact second-order relation: \(\zeta = 0.3\) gives PM \(\approx 33^\circ\), \(\zeta = 0.5\) gives \(52^\circ\), \(\zeta = 0.6\) gives \(59^\circ\). It is an approximation, not a law. See [[damping-ratio]] for what \(\zeta\) does to overshoot.

**Delay eats phase, not gain.** A pure delay \(T\) has transfer function \(e^{-sT}\). At frequency \(\omega\), its magnitude is 1 and its phase is \(-\omega T\) radians. Gain crossover does not move; phase margin drops by \(\omega_c T\).

**Worked number (illustrative).** A manager corrects a backlog gap by closing 25% of the observed gap per week: an integrator loop \(L(s) = K e^{-sT}/s\) with \(K = 0.25\) per week. Crossover is \(\omega_c = 0.25\) rad/week, and without delay PM is 90°.

- Weekly data (\(T = 1\) week): lag \(0.25\) rad \(= 14.3^\circ\), PM \(\approx 75.7^\circ\). Simulated step response: no overshoot.
- Two-week lag: PM \(\approx 61.4^\circ\). Simulated overshoot about 4%.
- Monthly review plus reporting lag, effective \(T \approx 4\) weeks: lag \(1\) rad \(= 57.3^\circ\), PM \(\approx 32.7^\circ\). The rule of thumb says \(\zeta \approx 0.33\) and about 34% overshoot. A direct simulation of this delayed loop gives 50% overshoot, peaking at week 8.
- Instability at \(\omega_c T = \pi/2\): \(T = \pi/(2 \times 0.25) \approx 6.3\) weeks.

The rule of thumb understated the ringing here because a delay loop is not second-order. The direction is the useful part: same people, same gain, four times the delay, and a calm loop becomes one that overshoots by half.

## Organizational translation

- **Monthly reviews on a weekly process.** Weekly ticket inflow managed from a monthly report puts most of the margin into delay. Leaders then see oscillation (hire, freeze, hire) and blame the team. Two fixes, matching the math: shorten \(T\) (weekly data, leading indicators) or lower \(K\) (correct a smaller fraction per review). The second costs response speed.
- **Cloud spend.** Bills arrive a month after usage. Aggressive cuts based on last month's bill overshoot; teams then over-provision to be safe.
- **Delay budget.** My reading: treat phase margin as a budget. Each handoff, batch report and approval step spends some. Decide how much you can afford before adding a monthly steering committee to a fast loop.

## Where local businesses bleed money from this

- **Ad spend from the monthly P&L.** A contractor sees a slow month in the books, doubles ads, and the leads arrive when the schedule is already full; then cuts ads and starves the next month (illustrative). Fix: steer ads weekly from booked jobs, not from accounting.
- **Parts ordering from the monthly count.** A plumbing shop counts truck stock monthly and swings between stockouts and overstock. Fix: reorder at a minimum level triggered when a part is used.

## Where the analogy breaks

Bode and Nyquist analysis assume linear, time-invariant loops. Organizational gain is not constant (people overreact when anxious) and delays vary. Some loops saturate (you cannot hire negative people), which limits overshoot in one direction. The qualitative result, more delay forces lower gain or brings ringing, survives all of this; the exact numbers do not.

## Links

- In this set: [[feed-forward-control]], [[state-estimation]], [[leverage-points]], [[control-cybernetics-moc]]
- Elsewhere in the notes: [[damping-ratio]], [[feedback-delay-oscillation]], [[bullwhip-effect]], [[supply-line]], [[second-order-system-across-domains]], [[cost-of-delay]]
- Not written yet: [[delay-budget]]

## Sources

- Karl J. Åström and Richard M. Murray, *Feedback Systems: An Introduction for Scientists and Engineers*, 2nd ed., Princeton University Press (chapter 10, stability margins; chapter 14, fundamental limits), https://www.cds.caltech.edu/~murray/amwiki/Second_Edition.html
- Harry Nyquist, "Regeneration Theory," *Bell System Technical Journal* 11: 126-147, 1932.
- Worked numbers checked by direct simulation of \(\dot{x}(t) = K\,(1 - x(t - T))\) in Python.
