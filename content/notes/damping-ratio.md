---
title: "Damping ratio decides whether a system rings, settles or crawls"
date: 2026-12-26
description: "Any loop with inertia, a restoring force and friction reduces to one number, ζ. Below 1 it overshoots and rings, at 1 it settles fastest without overshoot, above 1 it creeps."
note: concept
wikinames: ["Damping ratio", "Damping", "Zeta"]
tags: ["systems", "control", "cross-domain"]
---

## Math anchor

A mass on a spring with a dashpot, driven by a force:

$$
m\ddot{x} + c\dot{x} + kx = F(t)
$$

Divide by \(m\) and the three parameters collapse into two:

$$
\ddot{x} + 2\zeta\omega_n\dot{x} + \omega_n^2 x = \omega_n^2\,u(t),
\qquad
\omega_n = \sqrt{k/m},
\qquad
\zeta = \frac{c}{2\sqrt{km}}
$$

The poles are \(s = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}\). For
\(\zeta < 1\) they are complex and the response rings at
\(\omega_d = \omega_n\sqrt{1-\zeta^2}\). For a unit step:

$$
M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}},
\qquad
t_p = \frac{\pi}{\omega_d},
\qquad
t_s \approx \frac{4}{\zeta\omega_n}\ (2\%)
$$

\(\omega_n\) sets the time scale. \(\zeta\) alone sets the shape.

In bond-graph terms this is one 1-junction (shared flow) holding an
inertia \(I\), a compliance \(C\) and a resistance \(R\), with
\(\zeta = \tfrac{R}{2}\sqrt{C/I}\).

{{< oscillator zeta="0.3" wn="2" >}}

Slide ζ through 1 and watch the overshoot vanish. Push it to 2 and the
settling time grows again: too much friction is as slow as too little.

## Twins across mediums

| Medium | Inertia (I) | Compliance (C) | Resistance (R) | ζ |
|---|---|---|---|---|
| Mechanical, translation | mass \(m\) | \(1/k\) | damping \(c\) | \(c / 2\sqrt{km}\) |
| Mechanical, rotation | inertia \(J\) | \(1/\kappa\) | viscous drag \(b\) | \(b / 2\sqrt{\kappa J}\) |
| Electrical, series RLC | \(L\) | \(C\) | \(R\) | \(\tfrac{R}{2}\sqrt{C/L}\) |
| Hydraulic | inertance \(\rho\ell/A\) | tank \(A/\rho g\) | pipe friction | \(\tfrac{R}{2}\sqrt{C/I}\) |
| Acoustic (Helmholtz) | air slug in the neck | cavity \(V/\rho c^2\) | viscous and radiation loss | \(\tfrac{R}{2}\sqrt{C/I}\) |

## Where the analogy breaks

- **Thermal systems have no inertia.** Heat flow has no momentum term, so
  a chain of thermal masses and resistances is a stack of first-order
  lags. Its poles are real: it can be slow, but it cannot ring on its own.
  Oscillation in a thermostat loop comes from the controller and its delay,
  not from the plant.
- **Dry friction is not a dashpot.** Coulomb friction is a constant force
  opposing motion, not \(c\dot{x}\). The decay becomes linear rather than
  exponential, and the mass stops short of the target (stiction).
- **Large swings go nonlinear.** A pendulum's restoring torque is
  \(\sin\theta\), not \(\theta\). ζ is a small-signal number.

## Organizational translation

Any team steering a quantity toward a target, such as inventory, headcount
or a budget line, has all three elements:

- **Restoring force (k):** how hard people correct in proportion to the gap.
- **Inertia (m):** commitments already in flight, such as open requisitions,
  purchase orders and started work, which keep moving after the gap closes.
- **Friction (c):** per-change cost: approvals, review steps, handoffs.

Low ζ looks like hire, freeze, hire again, or order, overstock, cut. High ζ
looks like a fix that takes three quarters to land while the gap stays
open. Control engineers often aim near ζ ≈ 0.7, which overshoots about 5%
and settles quickly.

The model leaves out pure delay. Reports, budget cycles and lead times add
dead time, and dead time adds phase lag that can make a loop ring even when
ζ says it shouldn't. That is the subject of [[feedback-delay-oscillation|Feedback delay]].

## Links

- [[feedback-delay-oscillation|Feedback delay]]: dead time eats phase margin, so a damped loop can still ring
- [[phase-margin|Phase margin]]: how much delay a loop tolerates before it rings
- [[tampering-doubles-variance|Tampering]]: correcting on noise is a low-ζ habit
- [[cross-domain-translation-table|Cross-domain translation table]]
- [[Taylor × Shannon]]
