# Solving c-f65a63e4576b: "At total energy zero no motion stays bounded forever"

Date: 2026-12-17. **Status: not solved as published — the published goal is false as
stated.** A concrete counterexample is given below, independently confirmed by hand
(exact fractions) and with `totum`'s own `change()` on the problem's own example. This
is a finding about the formalization, not a limitation found in my own proof attempt.

## The real physics (Lagrange–Jacobi identity)

For three bodies under mutual gravity, define the moment of inertia about the origin
`I = (1/2) * sum(m_i * |x_i|^2)`. Newton's second law gives the classical identity

```
I'' = 2T - U
```

where `T` is kinetic energy and `U` is the (negative of) potential energy as used here
(`U = m1*m2/s12^.5 + m1*m3/s13^.5 + m2*m3/s23^.5`, each term positive). At total energy
`T - U = 0` (as this problem assumes), `T = U`, so `I'' = 2U - U = U > 0` — a strictly
positive **second derivative**. That means `I` is convex and eventually grows without
bound (standard escape-to-infinity / Lagrange-Jacobi argument): bounded motion is
impossible. This is the correct theorem, and it is true.

With zero total momentum (the `throughout` conditions in the published problem fix the
center of mass), the mass-weighted pairwise distance sum `K = m1*m2*s12 + m1*m3*s13 +
m2*m3*s23` is proportional to `I` about the center of mass, so the same bootstrap
argument applies to `S = s12 + s13 + s23` indirectly through `K`, not to `S` or `K`
directly at first order.

**The crucial point: the bound is on the second derivative, not the first.** `dS/dt`
(equivalently `dK/dt`) is proportional to the system's radial momentum-like quantity,
which starts at whatever value the initial condition gives it — including zero, or
negative. Only the *second* derivative is pinned down by the energy condition. A correct
proof needs a two-stage ("eventually the first derivative becomes positive and stays
positive, therefore the quantity itself eventually exceeds any bound") argument.

## The published goal asks for something stronger, and false

The published `problem.totum.py` for `c-f65a63e4576b` states the claim via `happens()`
with `counts_down = R**2 - (s12+s13+s23)` and `by = m1*m2/R`, which requires

```
d/dt(s12+s13+s23) >= m1*m2/R      whenever s12+s13+s23 < R**2
```

to hold **pointwise, at every instant**, given only the stated hypotheses (zero energy,
zero total momentum, positive masses, `s12,s13,s23 > 0`). That is a first-derivative
bound. It does not follow from the Lagrange-Jacobi argument above, and it is false: the
problem's own published `example` is a counterexample.

### The counterexample (the problem's own published example)

`m1 = m2 = m3 = 1`, `R = 10`, positions `(0,0,0), (1,0,0), (2,0,0)`, velocities
`u1,v1,w1 = -5/6,-1/6,-1/3`; `u2,v2,w2 = 5/3,-1/6,-1/3`; `u3,v3,w3 = -5/6,1/3,2/3`.

- `s12 = 1`, `s13 = 4`, `s23 = 1`, so `S = s12+s13+s23 = 6 < R**2 = 100` — the goal's
  "not yet true" condition holds.
- Energy: `T = U = 2.5` — zero total energy, as required.
- Momentum: all three components of `m1*u1+m2*u2+m3*u3` (and `v`, `w`) are `0` — zero
  total momentum, as required, so every hypothesis in `given`/`throughout` holds.
- `dS/dt`, computed both by hand (exact `Fraction` arithmetic) and via `totum`'s own
  `change(S, rates)` on the problem's exact published rates, is **`0`**.
- The required bound is `by = m1*m2/R = 1/10`.

`0 >= 1/10` is false. The hypotheses hold, the goal is not yet true, and the required
instantaneous rate fails — a direct counterexample to the universal condition
`happens()` needs. No proof can satisfy this; it isn't a gap in effort, the pinned
`by`/`counts_down` pairing is mathematically wrong for the claim it's attached to.

## Verification

```
proofs/lagrange_jacobi_counterexample.py   # exact-fraction recomputation of S, dS/dt, T, U, momentum
```

Filed upstream as a GitHub issue on tinyhumansai/problems-of-life, with this same
counterexample, since the error is in the published problem, not fixable by submitting
a cleverer proof.

## What a correct formalization would need

The true claim is a two-stage argument: show `I`'s (or `K`'s) second derivative is a
fixed positive constant (`2*M*U` at zero energy, M = total mass) via `lasts()`-style
reasoning on the *rate of the rate*, then bootstrap to "the first derivative eventually
exceeds any bound" and then to "the quantity itself exceeds any bound." The
`problemsoflife` restricted formalization pipeline's `happens()` only supports a direct
rate bound on the tracked quantity itself (`by` is a fixed constant rate on
`counts_down`'s own first derivative), not on a second derivative — stating the real
two-stage bootstrap would need either a different combinator or restating the claim in
terms of a quantity whose *first* derivative is already what's bounded (e.g. track the
radial momentum-like quantity itself, whose rate is the second derivative of `K`/`I`).
That is a new, different formalization from the one pinned to `c-f65a63e4576b`, not a
proof of the one that's published.
