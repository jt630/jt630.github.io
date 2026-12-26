---
title: "When you pay on the measurable part of a job, effort flows out of the parts you cannot measure"
date: 2026-12-26
description: "Agency costs (Jensen and Meckling) and the multitask result (Holmström and Milgrom), applied to how trades businesses pay technicians."
note: concept
up: "[[signal-measurement-moc]]"
wikinames: ["Principal-agent problem", "Agency costs", "Multitask incentives"]
tags: [agency, incentives, holmstrom-milgrom, compensation, measurement]
---

## Math / physics anchor

**Agency costs.** Jensen and Meckling (1976) define an agency relationship as one party (the principal) engaging another (the agent) to act on its behalf with some decision authority. If their interests differ and the principal cannot observe everything the agent does, the principal bears agency costs: monitoring expenditures, bonding expenditures by the agent (guarantees, bonds, reporting), and the residual loss that remains even after both.

**Multitask** (Holmström and Milgrom, 1991). Reduced to its core: an agent splits effort between task 1 (measurable, signal \( x_1 = t_1 + \varepsilon \)) and task 2 (not measured at all). Pay is linear, \( w = \alpha + \beta x_1 \). If the two efforts are substitutes in the agent's cost, say cost \( c(t_1 + t_2) \) with \( c \) increasing, the agent's payoff is

$$
\alpha + \beta t_1 - c(t_1 + t_2)
$$

Any \( \beta > 0 \) makes each hour on task 1 worth \( \beta \) more than an hour on task 2, so at the margin effort moves from task 2 to task 1, and with perfect substitutes the agent sets \( t_2 \) to the minimum. The paper's general result: the value of incentive pay on one activity falls as competing activities become harder to measure. Their home-contractor example shows that a fixed wage with no incentive component can be optimal, even with a risk-neutral contractor, because rewarding timely completion would pull effort from hard-to-measure quality such as courtesy and attention to detail.

Worked number (illustrative): a tech on 20% commission earns $80 more from a $400 add-on, and nothing for the 30 minutes it takes to diagnose properly instead of swapping parts. If one callback in ten such jobs costs the shop $250 in a free truck roll, the shop loses $25 a job in expectation on something the tech is paid not to care about.

My reading: this is [[goodharts-law]] (adversarial variant) seen from the agent's side, and the formal reason [[paired-metrics]] help. A second measured task with its own \( \beta \) brings task 2 back into the agent's optimization.

## Organizational translation

- **Developer bonuses on features shipped** pull effort from maintenance, documentation and code review, which are real tasks with no signal.
- **Account managers paid on new bookings** neglect renewals and support escalations.
- **Outsourced help desks paid per ticket** split one problem into three tickets.
- **Monitoring as a cost**: every dashboard, approval and audit the principal adds to compensate is an agency cost, and it consumes the manager's channel capacity ([[team-channel-capacity]], [[owner-bandwidth]]).

The multitask model's design advice is not only "pay differently". It also suggests job design: group tasks so that the ones in a single job are similarly measurable, or restrict the agent's competing activities directly.

## Where local businesses bleed money from this

- **Commission vs hourly HVAC and plumbing techs.** Commission on ticket value (some shops call a related scheme flat-rate pay, paying book hours per task) rewards the measured task (sell and finish the ticket) and starves the unmeasured ones: diagnosis thoroughness, clean jobsites, explaining the maintenance agreement, training the apprentice. Hourly pay removes that pull but removes the speed incentive too. *Fix:* keep the commission if it works, but pair it with callback rate and agreement renewals per tech, reviewed over six months ([[red-bead-experiment]] warns against shorter windows).
- **Dental hygienist production bonus.** Bonus on procedures billed pushes toward add-on treatments and away from patient education and charting quality. *Fix:* a team bonus on collections and patient retention, plus chart audits.

## Where the analogy breaks

The model treats effort as a quantity and people as payoff maximizers. Real techs have pride of craft, reputations and long horizons, so many do the unmeasured work anyway; pay design changes the margin, not everyone. Pay schemes also select who joins: commission attracts salespeople, hourly attracts others. And small shops often solve the problem the cheap way the model mentions: the owner watches.

## Links

- In this set: [[goodharts-law]], [[campbells-law]], [[paired-metrics]], [[soldiering]], [[red-bead-experiment]]
- Elsewhere in the notes: [[metrics-observability-goodhart]], [[team-channel-capacity]], [[owner-bandwidth]], [[decision-rights]], [[requisite-variety]]
- Not written yet: [[tech-pay-plans]], [[job-design-by-measurability]]

## Sources

- Michael C. Jensen and William H. Meckling, "Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure", *Journal of Financial Economics* 3(4), 305-360, 1976, https://papers.ssrn.com/abstract=94043
- Bengt Holmström and Paul Milgrom, "Multitask Principal-Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design", *Journal of Law, Economics, & Organization* 7 (special issue), 24-52, 1991, https://gwern.net/doc/economics/1991-holmstrom.pdf
