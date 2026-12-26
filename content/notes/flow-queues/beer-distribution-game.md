---
title: "A four-player board game reliably makes smart people create a bullwhip, which proves the structure, not the players, is at fault"
date: 2026-12-26
description: "The MIT beer distribution game: a single step in demand produces oscillation, amplification and phase lag; a 30-minute version works as a teaching tool for a small business team."
note: concept
up: "[[flow-queues-moc]]"
wikinames: ["Beer game", "Beer distribution game"]
tags: [system-dynamics, beer-game, sterman, forrester, simulation, teaching]
---

## Math / physics anchor

The game is four [[stocks-and-flows|stocks]] in series (retailer, wholesaler, distributor, factory), each fed through order and shipping delays and controlled by a human applying something like the [[supply-line]] ordering rule. Each stage's inventory obeys

$$
S_k(t+1) = S_k(t) + \text{received}_k(t) - \text{shipped}_k(t)
$$

with received goods equal to orders placed several weeks earlier. A loop with delay and too much gain oscillates ([[feedback-delay-oscillation]]); four such loops in series amplify ([[bullwhip-effect]]).

**Worked numbers from Sterman (1989).** The game starts in equilibrium: 12 cases in every inventory, 4 cases a week flowing through. Customer demand steps from 4 to 8 cases a week in week 5 and then stays at 8. Holding costs $0.50 per case per week, backlog $1.00. Across 11 teams (44 subjects), average team cost was $2,028 against a benchmark of $204, about 9.9 times. Sterman's page on the game reports three regular patterns: oscillation with a period of about 20 weeks, amplification (peak factory orders more than double peak retail orders) and phase lag (peaks arrive later further upstream). Most players afterwards describe customer demand as having swung wildly, when it changed once.

## Organizational translation

- **Origin.** Sterman's page dates the game to the MIT Sloan System Dynamics Group in the early 1960s, as part of Jay Forrester's industrial dynamics work, first called the production-distribution game; a 2013 *MIT Technology Review* article dates it to the late 1950s. It is still played at MIT Sloan orientation.
- **What it teaches.** Players cannot talk; they see only their own stock and incoming orders. Everyone behaves sensibly given what they see, and the system still fails. That is the argument against blaming individuals for system outcomes, and it parallels Deming's red bead lesson ([[red-bead-experiment]]).
- **Corporate use.** The useful debrief question is not "who caused it" but "what did you not see": the supply line, customer demand, the other stages' inventory.

## Where local businesses bleed money from this

The shop is the chain: customer call, office, tech, supply house, manufacturer. A 30-minute run before peak season makes the parts-ordering problem concrete.

**A 30-minute version (my design, illustrative):**

1. **Setup, 5 minutes.** Four players at a table, one per stage, each with a tally sheet and a pile of 12 tokens (cases). Delays: one week for an order to reach the next stage, two weeks for goods to ship down. A facilitator holds a face-down demand deck: 4 for weeks 1 to 4, 8 from week 5 on. Players are not told the pattern and may not talk.
2. **Play, about 18 minutes.** 20 rounds at under a minute each: receive goods, fill orders (or record backlog), place an order on a slip. Record inventory or backlog each round.
3. **Debrief, 7 minutes.** Ask each player to sketch what customer demand looked like. Reveal the deck. Plot the four inventories on a whiteboard and point at the waves. Then ask: when you placed your biggest order, what was already on its way to you?

Twenty rounds is shorter than Sterman's 36 weeks, so expect the first overshoot, not the full cycle; that is enough to make the point.

- **Failure mode it exposes (illustrative):** two techs and the office each reorder the same part during a heat wave because none can see the others' orders. *Fix:* one ordering sheet with on hand + on order, owned by one person.

## Where the analogy breaks

- The game fixes delays and bans communication. A real shop can call the supply house, which is a structural fix the game deliberately removes.
- Players know it is a game and the stakes are small; some chase the score, some play cautiously.
- Customer demand in the game is a single step. Real demand is seasonal and noisy, which makes the real problem harder to see, not easier.
- My reading: the lesson carries over even though the numbers do not. The quantitative results (10x cost, 20-week period) belong to Sterman's setup, not to any particular business.

## Links

- In this set: [[supply-line]], [[bullwhip-effect]], [[stocks-and-flows]], [[flow-queues-moc]]
- Elsewhere in the notes: [[feedback-delay-oscillation]], [[red-bead-experiment]], [[state-estimation]], [[tampering-doubles-variance]], [[bottleneck-audit]]
- Not written yet: [[hvac-heat-wave-game]]

## Sources

- John D. Sterman, "Modeling Managerial Behavior: Misperceptions of Feedback in a Dynamic Decision Making Experiment," *Management Science* 35(3), 1989, pp. 321-339. Working paper read: https://dspace.mit.edu/bitstream/handle/1721.1/2184/SWP-1933-18213539.pdf?sequence=1
- John D. Sterman, "Teaching Takes Off" (beer game page): https://web.mit.edu/jsterman/www/SDG/beergame.html
- "The Beer Game," *MIT Technology Review*, 22 October 2013: https://www.technologyreview.com/2013/10/22/175775/the-beer-game/
- Jay W. Forrester, *Industrial Dynamics*, MIT Press, 1961.
