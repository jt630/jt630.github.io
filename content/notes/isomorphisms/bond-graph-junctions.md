---
title: "Two junctions, common effort and common flow, encode every Kirchhoff law in every domain"
date: 2026-12-26
description: "A 0-junction shares effort and sums flows, a 1-junction shares flow and sums efforts, and with causality strokes the graph writes its own state equation."
note: concept
up: "[[isomorphisms-moc]]"
wikinames: ["Bond graph junctions", "0-junction", "1-junction", "Causality strokes"]
tags: [bond-graphs, isomorphisms, state-space, linear-algebra]
---

## Math / physics anchor

**Universal skeleton.** Paynter's two junctions (he says the idea came to him the morning of the 24 April 1959 Case lecture) are power-conserving multi-ports with no parameters:

$$
\textbf{0-junction:}\; e_1 = e_2 = \dots = e_n,\quad \sum_i s_i f_i = 0; \qquad
\textbf{1-junction:}\; f_1 = f_2 = \dots = f_n,\quad \sum_i s_i e_i = 0,
$$

with \(s_i = \pm1\) from the half-arrow direction. Either pair of rules gives \(\sum_i s_i e_i f_i = 0\): junctions route power, they never create, store or burn it.

| Domain | 0-junction (common effort) | 1-junction (common flow) |
|---|---|---|
| Electrical | node: shared voltage, KCL | series loop: shared current, KVL |
| Mech. translational | spring and damper in series: shared force, velocities add | parts bolted together: shared velocity, forces sum (Newton) |
| Mech. rotational | shafts in series through a compliant coupling: shared torque | rigidly coupled inertias: shared ω, torques sum |
| Hydraulic | tee or manifold: shared pressure, flows sum (continuity) | pipe segments in series: shared Q, pressure drops add |
| Thermal (pseudo) | node at one temperature: heat flows sum | (rare: series resistances share heat flow) |

**Causality.** Each bond gets a stroke at the end that receives effort. Sources fix theirs (Se pushes effort, Sf pushes flow). At a 0-junction exactly one bond supplies the common effort; at a 1-junction exactly one bond supplies the common flow. Storage elements prefer **integral causality**: C takes flow and returns effort \(e = q/C\); I takes effort and returns flow \(f = p/I\). If the graph forces a storage element into **derivative causality** (for example two masses on the same 1-junction, where one mass's velocity is dictated by the other), its energy variable is algebraically tied to another state and does not count as a state. The fix is to merge the elements (\(m_1 + m_2\)) or accept a differential-algebraic model.

**From graph to \(\dot x = Ax + Bu\).** The states are the \(p\)'s of I-elements and the \(q\)'s of C-elements in integral causality. Example: force source \(F(t)\), mass \(m\), spring \(k\), damper \(c\), all on one 1-junction (shared velocity \(v = p/m\)). Efforts sum at the junction: \(\dot p = F - c\,p/m - k\,q\); the spring's displacement integrates the shared flow: \(\dot q = p/m\). So

$$
\frac{d}{dt}\begin{bmatrix} p \\ q \end{bmatrix} =
\begin{bmatrix} -c/m & -k \\ 1/m & 0 \end{bmatrix}
\begin{bmatrix} p \\ q \end{bmatrix} +
\begin{bmatrix} 1 \\ 0 \end{bmatrix} F .
$$

With \(m = 400\) kg, \(k = 20\) kN/m, \(c = 1.5\) kN·s/m, numpy gives eigenvalues \(-1.875 \pm 6.818i\) s⁻¹, matching \(-\zeta\omega_n \pm i\omega_n\sqrt{1-\zeta^2}\) with \(\omega_n = 7.07\) rad/s, \(\zeta = 0.265\). Replace \(F, m, c, k\) by \(V, L, R, 1/C\) and the identical matrix describes a series RLC with states flux linkage and charge (see [[second-order-system-across-domains]]). Note the energy-variable choice makes \(A\) have the port-Hamiltonian shape: skew-symmetric interconnection minus a dissipation term, scaled by the storage Hessian.

## Organizational translation

My reading: the junctions are the cleanest import in this set because they are about conservation, not constitutive laws. A 0-junction is a shared queue or inbox: everyone sees the same backlog pressure, and arrivals split among servers so flows sum (see [[littles-law]], which really does conserve items). A 1-junction is a serial pipeline: one work item flows through intake, quote, schedule and invoice in turn, and the delays add. Seeing which junction you are at tells you whether to add up flows or add up delays.

## Where local businesses bleed money from this

- **Two inboxes posing as one 0-junction.** Illustrative: a dental office has phone requests in one book and web requests in another; nobody sees the total demand, so hygienists idle on Tuesday while Thursday overflows. Fix: one shared schedule view, a true common-effort node.
- **A long 1-junction.** A remodel contractor's quote passes through five serial steps, each "only a day." Delays add: one week before the client sees a price. Fix: collapse steps or run site-measure and material pricing in parallel.

## Where the analogy breaks

Junctions conserve power exactly. Organizational nodes conserve items (a queue conserves tickets) but not "effort": pressure on a shared inbox is not literally equal for everyone, and people at a node can drop or duplicate work. Causality has a useful echo (who sets the pace, who adapts) but no theorem behind it in organizations.

## Links

- In this set: [[effort-and-flow]], [[transformers-and-gyrators]], [[second-order-system-across-domains]], [[mobility-vs-impedance-analogy]], [[organization-as-bond-graph]]
- Elsewhere in the notes: [[littles-law]], [[stocks-and-flows]], [[state-estimation]], [[metrics-observability-goodhart]], [[damping-ratio]], [[conway-coupling-normal-accidents]]
- Not written yet: [[port-hamiltonian-systems]], [[differential-algebraic-models]]

## Sources

- Henry M. Paynter, "The Gestation and Birth of Bond Graphs" (2000), hosted by R. Longoria, UT Austin: https://sites.utexas.edu/longoria/wp-content/uploads/sites/6014/2020/10/Birth_of_-Bond_Graphs.pdf
- Henry M. Paynter, *Analysis and Design of Engineering Systems*, MIT Press, 1961.
- Dean Karnopp, Donald L. Margolis, Ronald C. Rosenberg, *System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems*, 5th ed., Wiley, 2012.

## Atomic thesis

The 0-junction (shared effort, flows sum) and 1-junction (shared flow, efforts sum) are Kirchhoff's two laws stated once for every energy domain. Add causality strokes and the graph tells you which \(p\)'s and \(q\)'s are independent states and writes \(\dot x = Ax + Bu\) by inspection. Knowing which junction you stand at tells you whether to add flows or add drops.
