---
title: "If a state never moves any measured output it cannot be seen, and if no lever reaches it it cannot be steered: two rank tests decide both"
date: 2026-12-26
description: "Kalman's observability and controllability conditions are rank checks on two matrices; a 2-state example shows a growing hidden state that no dashboard reveals and no budget lever moves."
note: concept
up: "[[control-cybernetics-moc]]"
wikinames: ["Observability and controllability", "Controllability"]
tags: [observability, controllability, kalman, state-space, linear-algebra, dashboards]
---

The general idea that a dashboard is an observation matrix is in [[metrics-observability-goodhart]]. This note works the linear algebra on a concrete two-state case.

## Math / physics anchor

Discrete-time linear system with \(n\) states:

$$
x_{t+1} = A x_t + B u_t, \qquad y_t = C x_t
$$

**Observability.** The initial state can be reconstructed from outputs \(y_0, \dots, y_{n-1}\) if and only if

$$
\mathcal{O} = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix}, \qquad \operatorname{rank} \mathcal{O} = n
$$

**Controllability.** Any state can be reached from any other by some input sequence if and only if

$$
\mathcal{C} = \begin{bmatrix} B & AB & \cdots & A^{n-1}B \end{bmatrix}, \qquad \operatorname{rank} \mathcal{C} = n
$$

Kalman introduced both and showed they are duals: \((A, C)\) is observable exactly when \((A^\top, C^\top)\) is controllable.

**Worked 2-state example (illustrative coefficients).** \(x_1\) is visible ticket backlog, \(x_2\) is hidden technical debt. Each period 10% of the backlog gets "fixed" by workarounds that add debt, and debt compounds at 5% per period. The dashboard shows only backlog.

$$
A = \begin{bmatrix} 0.9 & 0 \\ 0.1 & 1.05 \end{bmatrix}, \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix}, \quad \mathcal{O} = \begin{bmatrix} 1 & 0 \\ 0.9 & 0 \end{bmatrix}
$$

\(\operatorname{rank} \mathcal{O} = 1 < 2\). The unobservable direction is \((0, 1)\), an eigenvector of \(A\) with eigenvalue 1.05: a growing mode the output never shows. After 8 periods it is \(1.05^8 \approx 1.48\) times larger, and the backlog chart looks identical.

Now suppose debt does slow the team (each unit of debt adds 0.2 to next period's backlog):

$$
A' = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 1.05 \end{bmatrix}, \quad \mathcal{O}' = \begin{bmatrix} 1 & 0 \\ 0.9 & 0.2 \end{bmatrix}, \quad \operatorname{rank} = 2
$$

Debt is now observable, but only indirectly, through a small coefficient. Rank says "possible"; the 0.2 says "noisy" (see [[state-estimation]]).

**Controllability in the same spirit.** Take uncoupled dynamics \(A_d = \operatorname{diag}(0.9, 1.05)\) and one lever, overtime hours that cut backlog, \(B = [1, 0]^\top\):

$$
\mathcal{C} = \begin{bmatrix} 1 & 0.9 \\ 0 & 0 \end{bmatrix}, \quad \operatorname{rank} = 1
$$

No amount of overtime touches debt. Add a second lever, refactoring time that reduces debt (column \([0, -1]^\top\)), and the rank becomes 2.

## Organizational translation

- **Dashboards that cannot see a state.** If no row of C loads on a state, and the dynamics never leak it into a measured one, it is invisible: key-person risk, documentation decay, vendor lock-in. The fix is a new row (a measurement aimed at that state), not a nicer chart of the old rows.
- **Levers that cannot move a state.** Budget and headcount (B) often load only on throughput. Culture, architecture coupling and trust may have no column at all on a quarterly horizon. Setting a target on an uncontrollable state produces activity, not change.
- **The worst case is unobservable and unstable.** Control texts call a system "detectable" if every unobservable mode decays on its own. The example above is not detectable: the hidden mode grows. That is the one to hunt for.

## Where local businesses bleed money from this

- **Equipment wear.** A landscaping company tracks jobs completed but not mower hours. Wear grows until a breakdown mid-season (illustrative). Fix: add one row, hour-meter readings logged weekly.
- **Unbilled change orders.** A contractor sees revenue per job but not scope added on site, so margin erosion is unobservable. Fix: a change-order line in the field app that must be closed before the job is.

## Where the analogy breaks

Rank is binary; real observability is graded by noise. Organizations are not linear or time-invariant, and their "states" are not given in advance. My reading: the value is the habit of asking, for each state you care about, "which measurement loads on it?" and "which lever loads on it?" before arguing about targets.

## Links

- In this set: [[state-estimation]], [[good-regulator-theorem]], [[leverage-points]], [[feed-forward-control]], [[control-cybernetics-moc]]
- Elsewhere in the notes: [[metrics-observability-goodhart]], [[cross-domain-translation-table]], [[paired-metrics]], [[goodharts-law]], [[tribal-knowledge-capture]]
- Not written yet: [[detectability-audit]]

## Sources

- R. E. Kalman, "On the General Theory of Control Systems," *Proceedings of the First IFAC Congress*, Moscow, 1960, vol. 1, pp. 481-493 (citation details as listed in the reference list at https://rd.springer.com/chapter/10.1007/978-3-642-11063-4_2).
- R. E. Kalman, "A New Approach to Linear Filtering and Prediction Problems," *Journal of Basic Engineering* 82: 35-45, 1960, https://www.cs.unc.edu/~welch/kalman/kalmanPaper.html
- Karl J. Åström and Richard M. Murray, *Feedback Systems*, 2nd ed., Princeton University Press (chapters 7 and 8 on reachability and observability), https://www.cds.caltech.edu/~murray/amwiki/Second_Edition.html
