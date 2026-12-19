# c-2b5604b99bba: Newton's pull, its tidal Taylor remainders, and the derivative bounds

Problem: <https://problemsoflife.xyz/problems/c-2b5604b99bba> ("Under Newton's gravity, a point
mass's pull stays within explicit bounds of its linear and quadratic tidal approximations if
`|h| <= theta|Y|`"). Status on the platform: formalized, open, 0 answers. **Status here: not
solved** — two of the goal's four conjuncts are proved and machine-checked; the other two
(the Taylor-remainder bounds themselves) are not.

## 1. The claim

For `F(z) = z/|z|^3` (Newton's field, `G = 1`, unit mass), `Y != 0`, `s = 1 - theta` with
`0 < theta < 1`, and `|h| <= theta|Y|`:

- (A) `|F(Y+h) - F(Y) - DF(Y)h| <= 3|h|^2/(s|Y|)^4`
- (B) `|F(Y+h) - F(Y) - DF(Y)h - D^2F(Y)[h,h]/2| <= 4|h|^3/(s|Y|)^5`
- for every `z != 0` and every `h`: `|D^2F(z)[h,h]| <= 6|h|^2/|z|^4` and
  `|D^3F(z)[h,h,h]| <= 24|h|^3/|z|^5`

The totum formalization fixes a 2D frame: `h = (r, 0)` on the x-axis, `Y = (x, y)` in the same
plane (and, for the two derivative bounds alone, a general offset `(k, 0)`, `k` of either sign).
Every vector bound `|V| <= B` is written `V.(u,v) <= B|(u,v)|` for every direction `(u,v)` — the
same claim, stated so that no vector/norm primitive is needed.

## 2. What's proved

[`proofs/tidal_derivative_bounds.totum.py`](../proofs/tidal_derivative_bounds.totum.py), checked
by `totum 0.6.0`:

- `second_derivative_bound` — the `D^2F` bound, for every `z != 0` and every `h = (k, 0)`.
  Totum's own `change()` (the same symbolic derivative used throughout the published goal) gives
  this directly; no hints are needed at all.
- `third_derivative_bound` — the `D^3F` bound, for every `z != 0` and every `h = (k, 0)`, `k` of
  either sign. This one is **not** automatic (see §4): it needs a case split on the sign of `k`
  and a Cauchy–Schwarz-style reduction of the vector bound to a scalar one (`clean_cubic_bound`
  and its squared form `third_derivative_cs_squared_bound`), proved once for a generic point and
  reused for each sign of `k` via `.where()`.
- `segment_stays_beyond_sR` — the geometric lemma behind both (A) and (B): with `s = 1-theta`,
  `0 < theta < 1`, `r <= theta|Y|` and `0 <= t <= 1`, the point `Y + t(r,0)` stays at distance at
  least `s|Y|` from the origin along the whole segment. Proved from a 2D reverse-triangle
  inequality (`reverse_triangle_2d`, itself unconditional) and a `|h| <= theta|Y|` root bound
  (`bound_by_scaled_root`, also unconditional, of the shape `A <= D*sqrt(E)` from `A^2 <= D^2 E`).

Every theorem above rests on exactly the hypotheses it should and nothing extra — no sneaked-in
assumptions, no leaked case-split condition outside its own `path:` line (checked by eye against
`totum --evidence`'s "rests on assumptions" report for each theorem). This matters here because
of §4: generic lemmas are reused via `.where()` rather than inlined, and `.where()`'s hypothesis
discharge only consults what's already in scope, not any `using=` hint passed to the call that
needs it, so a careless inline derivation silently drags along an un-discharge-able premise.

## 3. The route to (A) and (B), and why it should work in principle

The published goal frames (A) and (B) exactly so that they *don't* need a vector-valued Taylor
remainder — the thing the proposal's source repo (`senamakel/three-body-problem`, leaf
`s1-tidal-force-and-potential-bounds-general`) explicitly flagged as unreachable: "`F` is
rational and vector-valued, not a polynomial in one unknown, so the `taylor_bound` / `mean_value`
words cannot express it, and totum has no vector-valued Taylor remainder rule or vector
integral." By projecting onto every direction `(u, v)` up front, the claim becomes a bound on the
*scalar* function `g(t) = F(Y + t h).(u,v)`, which totum's `along_segment` + `taylor_bound` are
built for exactly:

```python
g = along_segment(Fx(x, y) * u + Fy(x, y) * v, [x, y], [x, y], [x + r, y], by=t)
bound = 6 * r**2 / (1-s)**4 / dist**4 * sqrt(u**2 + v**2)
claims = taylor_bound(g, by=t, at=0, end=1, order=1, bound=bound, using=[...])
```

`taylor_bound`'s first returned claim is exactly `g(1) - T(1) <= bound/2`, which unpacks to (A)
verbatim; `order=2` with the cubic bound gives (B). The `bound` needed at each order is exactly
`6/(s|Y|)^4` and `24/(s|Y|)^5` times the appropriate power of `r` — i.e., exactly
`second_derivative_bound` / `third_derivative_bound` above, evaluated at the worst point of the
segment (distance `s|Y|`, by `segment_stays_beyond_sR`) instead of at `Y` itself. Every piece
needed is already proved in §2.

## 4. Where it stops, and the specific obstruction

Wiring the pointwise bound into `taylor_bound`'s `using` is not a direct plug-in. Two distinct
difficulties showed up, one fixed and one not:

**Fixed: the chain-rule factor.** `taylor_bound` differentiates `g` with respect to its formal
`by` variable at unit rate; since `g` is built by substituting `x -> x + t*r`, its second
derivative is `r^2` times the *unscaled* pointwise bound, not the pointwise bound itself. A
`using` hint that forgets the `r^2` factor is true but the wrong size, and `taylor_bound` fails
silently (no error — it just can't find a proof) rather than complaining about the mismatch. Once
multiplied through by `r^2` (via a generic `given(C >= 0, P <= Q): show(C*P <= C*Q)` lemma,
`.where()`-applied — direct multiplication through the full compound expression timed out, the
same way direct division does below), the pointwise-bound-at-a-moving-point fact is itself
provable, and provable fast, as long as it is built the right way:

- the bound and its Cauchy–Schwarz/SOS proof (§2) have to be proved once for a *generic* point
  (bare unknowns `Xg, Yg`, and a bare `Dxy` with `given(Dxy**2 == Xg**2 + Yg**2)` standing in for
  `|Y|` — **not** `Dxy = sqrt(Xg**2+Yg**2)` written out, because totum's term-by-term search
  cannot derive `sqrt(E) > 0`, or even `sqrt(E)**2 > 0`, from `sqrt(E) > 0` for a compound `E`
  automatically, while the identical positivity of a bare unknown declared `above=0` is free);
  substituting the actual moving point in afterward via `.where()` is cheap, but doing the same
  algebra with the moving point's `sqrt((x+t*r)**2+y**2)` written out from the start is not —
  several of the intermediate steps, tried that way, ran for minutes without finishing (not an
  error, a non-terminating-in-practice search).

**Not fixed: taylor_bound's own recursion won't take the hint.** Even with the pointwise bound
correctly scaled and provable on its own (verified directly, outside `taylor_bound`), passing it
through `taylor_bound(..., using=[my_hint])` for the real `g` built by `along_segment` still
fails on the exact same expression it failed on with no hint at all — i.e. the hint is not
reaching the inner claim that needs it. `taylor_bound`'s `order=1` case nests two `Increasing`
claims (`chain(0, ...)` and `chain(1, ...)`); `using` callables are invoked once per level with
that level's own fresh runner, and the level-1 result is passed to level 0 as one of its
`helpers`, so level 0's own proof (`Increasing.proof()`, which takes the *rate* of its own claim
and tries that from `helpers`) is where the connection between "the rate of level 0's claim is
level 1's claim" actually has to be found automatically by `rate.proof(helpers)` — and that
step, not anything about our hint's content, is what's failing. This is a narrower, more specific
gap than the source repo's "no vector-valued Taylor remainder rule": the *scalar* reformulation
that projection gives us is exactly the shape `taylor_bound` is for, and the single-order,
variable-bound examples in totum's own tests work; what doesn't yet work is a `using` hint whose
value itself depends on the runner through a second, user-supplied algebraic step (the
segment-distance substitution), composed with `taylor_bound`'s own two-level internal recursion.

Filed upstream: [tinyhumansai/totum#255](https://github.com/tinyhumansai/totum/issues/255),
with a reduced reproduction and the exact three-way comparison (no hint / well-definedness hint
only / both hints) that pins the symptom down to "the derivative-bound hint is accepted without
error but has no effect on the outcome."

## 5. What would still be needed

Given §4's second obstruction, finishing (A) and (B) needs either: a way to make the moving-point
derivative bound available to `taylor_bound`'s *level-0* rate check specifically (not just the
level-1 hint slot it's handed to), or restructuring the claim as a hand-written chain of
`increases()` calls (the primitive `taylor_bound` itself is built from) with the segment-distance
substitution folded into each one explicitly, rather than going through `taylor_bound` as a
black box. Neither was completed here.

## 6. Sources

- The proposal: <https://problemsoflife.xyz/problems/c-2b5604b99bba>, from
  `senamakel/three-body-problem`, node S1, leaf
  [`s1-tidal-force-and-potential-bounds-general`](https://github.com/senamakel/three-body-problem/blob/c4ac1570cd7ca0727472a6c7bdd0cfbb637e2da6/three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.totum.py),
  and its [notes](https://github.com/senamakel/three-body-problem/blob/c4ac1570cd7ca0727472a6c7bdd0cfbb637e2da6/three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.md)
  (read for the hand-proof's route: Taylor with integral remainder, the Gegenbauer expansion
  behind the `D^3F` norm identity, the segment geometry — not read again here once understood,
  nothing here rests on it being correct).
- `proofs/tidal-attempts/published-goal.totum.py` — the exact pinned goal, pulled from the
  platform's API (`/api/catalog/c-2b5604b99bba/problem.totum.py`).
- The Gegenbauer-coefficient identity behind `clean_cubic_bound`'s SOS certificate
  (`576|z|^8 - (N3x^2+N3y^2) = 45y^2|z|^2(48x^4+24x^2y^2+11y^4)`) was found by a direct `sympy`
  expansion of the closed forms `totum`'s own `change()` produces, not read from the source
  leaf's (differently normalized, unit-vector) version of the same fact.
