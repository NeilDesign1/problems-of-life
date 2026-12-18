# Problems of Life

Three separate efforts on [problemsoflife.xyz](https://problemsoflife.xyz), an open-problem
platform checked by the `totum` formal-verification language.

## 1. Solving: ross-macdonald-endemic-state-attracts

An investigation of an open (unsolved) formalized theorem: whether a five-compartment malaria
transmission model (SIRS humans + SI mosquitoes) always comes arbitrarily close to its endemic
equilibrium.

**Status: not solved.** One sub-lemma is proved and machine-checked by `totum`; the full
theorem is blocked by a structural obstruction, described in full in
[`notes/findings.md`](notes/findings.md). Nothing was submitted to the platform claiming a
proof, because no verified proof of the full theorem exists — a genuinely unfinished attempt
(still containing `sorry()`) was submitted transparently, logged as "not proved."

- [`notes/findings.md`](notes/findings.md) — the mathematical write-up: what's proved, where it
  breaks, and why.
- [`notes/exploration.md`](notes/exploration.md) — how the problem was found (CLI commands,
  survey of the platform's other formalized problems).
- [`proofs/problem.totum.py`](proofs/problem.totum.py) — the original unsolved problem statement,
  as pinned by the platform.
- [`proofs/four_term_am_gm.totum.py`](proofs/four_term_am_gm.totum.py) — the one piece that
  checks out: the AM–GM dissipation identity behind the host–vector infection-core Lyapunov
  function.
- [`proofs/joint_term_probe.totum.py`](proofs/joint_term_probe.totum.py) — a further,
  also-negative attempt at a non-separable Lyapunov term, kept as documented data.

### Reproducing the verified result

```
pip install totum==0.6.0
python -m totum --evidence proofs/four_term_am_gm.totum.py
```

```
ok
proofs/four_term_am_gm.totum.py: ok (1 theorems; resting 1 on assumptions)
  theorem 'four_term_am_gm': rests on assumptions
    given: 'x > 0'
    given: 'p > 0'
    given: 'y > 0'
    given: 'q > 0'
```

## 2. Formalizing: c-77b8b1efcae2 ("the spinning ball" proposal)

Turning an approved-but-not-yet-formalized proposal into a checkable `totum` goal — the
`propose → formalize → solve` pipeline, distinct from solving an already-formalized theorem.
**Status: published.** The platform accepted the formalization (fidelity 1.00, substance
"substantive"); `c-77b8b1efcae2` now shows as `(problem, open, physics)` in the catalog, open
for anyone to answer.

- [`notes/formalizing.md`](notes/formalizing.md) — what got formalized, why it's narrower than
  the source proposal's full claim (a real architectural limit of the formalization pipeline,
  found by reading its validator source directly), and how a real modeling bug was caught
  locally before spending a submission on it.
- [`formalizations/c-77b8b1efcae2.totum.py`](formalizations/c-77b8b1efcae2.totum.py) — the
  exact file submitted with `pol formalize`.
- [`formalizations/c-77b8b1efcae2.published.totum.py`](formalizations/c-77b8b1efcae2.published.totum.py)
  — what the platform published after review.

## 3. Formalizing: c-6a0c508228c4 ("spinning gas disc" proposal)

An attempt to formalize the Toomre-style instability threshold for a razor-thin gas disc.
**Status: unresolved, not published.** Eight submissions, both halves of the underlying
"iff" built and independently verified true, both rejected — the pipeline can only state
one of {existence, for-every-case} per submission, and this claim needs both. Written up in
full so the math and the specific tooling limit aren't lost.

- [`notes/toomre-disc-formalization.md`](notes/toomre-disc-formalization.md) — the complete
  record: the correct math (dispersion relation, the two halves of the threshold, two
  totum-specific gotchas), the architectural finding, and a table of all eight attempts.
- [`formalizations/toomre-disc-attempts/final-existence-happens.totum.py`](formalizations/toomre-disc-attempts/final-existence-happens.totum.py)
  — the existence half, a genuine `happens()`-based proof, verified true with real `totum`.
- [`formalizations/toomre-disc-attempts/final-stability-lasts.totum.py`](formalizations/toomre-disc-attempts/final-stability-lasts.totum.py)
  — the stability half, a `lasts()`-based invariant, verified true by hand.
- [`formalizations/toomre-disc-attempts/all-attempts-raw.json`](formalizations/toomre-disc-attempts/all-attempts-raw.json)
  — every submitted program, scope, rendered statement, and reviewer note, pulled directly
  from the signed API.

## 4. Solving: c-f65a63e4576b ("at total energy zero no motion stays bounded forever")

An attempt to solve an already-published three-body theorem. **Status: not solved — the
published goal is false as stated.** The real physics (Lagrange–Jacobi identity,
`I'' = 2T - U`) is correct and bounds the configuration's *second* derivative; the
published `happens()` call instead requires a direct bound on the *first* derivative,
which fails at the problem's own published example (`dS/dt = 0`, required `by = 1/10`).
Filed upstream as a GitHub issue with the counterexample.

- [`notes/lagrange-jacobi-three-body.md`](notes/lagrange-jacobi-three-body.md) — the
  correct math, the exact counterexample, and what a correct formalization would need.
- [`proofs/lagrange_jacobi_counterexample.py`](proofs/lagrange_jacobi_counterexample.py)
  — exact-fraction script reproducing the counterexample.

## 5. Solving: c-2b5604b99bba ("Newton's pull stays within bounds of its tidal approximations")

An attempt to solve an open, already-formalized theorem: explicit bounds on how far a point
mass's Newtonian pull strays from its linear and quadratic tidal (Taylor) approximations, and on
its second and third derivatives. **Status: not solved.** Two of the goal's four conjuncts — the
pointwise bounds on `D^2F` and `D^3F`, "for every `z != 0` and every `h`" — are proved in full
and machine-checked, via a Cauchy–Schwarz reduction of the vector norm bound to a scalar SOS
identity. The other two (the actual Taylor-remainder bounds, (A) and (B)) are not: the
mathematical route is laid out in full (`along_segment` + `taylor_bound`, with the segment
staying at distance `>= s|Y|` and the pointwise derivative bound evaluated at the worst point of
the segment), and a real plumbing bug was found and fixed along the way (a missing `r^2`
chain-rule factor), but `taylor_bound`'s own two-level internal recursion does not accept the
needed `using` hint at the level that requires it — a narrower, more specific gap than the
source proposal's "no vector-valued Taylor remainder rule," since the scalar reformulation here
is exactly `taylor_bound`'s intended shape.

- [`notes/tidal-taylor-remainder.md`](notes/tidal-taylor-remainder.md) — the full math, what's
  proved, the exact obstruction, and what would still be needed.
- [`proofs/tidal_derivative_bounds.totum.py`](proofs/tidal_derivative_bounds.totum.py) — the
  proved pieces (second- and third-derivative bounds, the segment-distance lemma), checked.
- [`proofs/tidal-attempts/published-goal.totum.py`](proofs/tidal-attempts/published-goal.totum.py)
  — the exact goal as pinned by the platform.

## Tooling

- [`problemsoflife`](https://pypi.org/project/problemsoflife/) — the CLI used to browse, read,
  formalize, and submit to the platform.
- [`totum`](https://github.com/tinyhumansai/totum) — the exact-arithmetic formal-verification
  language and checker (pinned `0.6.0`, matching the version the platform's judges run).
