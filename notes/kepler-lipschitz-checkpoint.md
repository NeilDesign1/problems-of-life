# c-3ad573fc9942: both bounds proved, blocked on a platform CPU budget (not finished)

Problem: <https://problemsoflife.xyz/problems/c-3ad573fc9942> — a pair's Kepler energy and
squared spin (angular momentum) change by at most an explicit Lipschitz constant times the
change in the full three-body state `z = (q, Y, u, V)` (Jacobi variables), as long as the pair's
gap stays in `[d, Delta]` and its speed stays at most `V`. Two claims:

- (energy) `|E_pair(z) - E_pair(z')| <= c sqrt(n^2 V^2 + k^2/d^4) |z - z'|`
- (spin) `||r x v|^2(z) - |r x v|^2(z')| <= 2 c Delta V sqrt(Delta^2 + V^2) |z - z'|`

**This is a checkpoint, pushed mid-work so it isn't lost — not a finished proof, not submitted
anywhere.** Picked this problem because it needs exactly the Cauchy–Schwarz/triangle-inequality
toolkit built for [[notes/tidal-taylor-remainder.md]] and explicitly does **not** need
`taylor_bound`/`along_segment` (the thing that blocked that attempt) — see the writeup on why
this looked tractable.

## Status

- **`proofs/kepler-lipschitz-attempt/energy_bound.totum.py`** — the **energy claim's core bound is
  fully proved**, both directions (`energy_abs_bound`, the last theorem in the file), machine-
  checked, resting on exactly the problem's stated hypotheses and nothing else (confirmed clean —
  no leaked assumptions anywhere in the chain). 17 theorems total, ending with that one. It's built
  directly on the real published variable names (`ma, mb, al, be, d, Dl, vm, q1..Vc3`), but its
  claim still has `1/gap`, `1/gapc` in it rather than the goal's cleared-denominator `de` form, and
  doesn't yet have the final `P*t <= B*sqrt(t^2)` step — see "not started" below.
- **`proofs/kepler-lipschitz-attempt/spin_bound.totum.py`** (was `spin_bound_wip.totum.py`,
  renamed now that it's complete) — the **spin claim's core bound is fully proved**: 36 theorems,
  `spin_abs_bound` (the last one) gives `|Gg - Gcg| <= 2 DeltaG VmG sqrt(VmG^2+DeltaG^2)
  sqrt(dRg2+dVg2)` both directions, resting on exactly the stated hypotheses, no leaks. Built with
  *generic* placeholder vectors (`Rg1..Rg3, Vg1..Vg3, Rcg1..Rcg3, Vcg1..Vcg3, DeltaG, VmG` standing
  in for `r, v, r', v', Delta, V`) rather than the real `al*q+be*Y`-style compound expressions, for
  the same speed reason noted below — so it still needs a final `.where()` substitution of the real
  compound expressions, plus a `row_combo`-style lemma connecting `sqrt(dRg2+dVg2)` to `row * dz`
  (exactly the same lemma `row_combo_bound_squared` already built for the energy half), before it
  matches the goal's exact shape.
- **`proofs/kepler-lipschitz-attempt/goal-assembly-wip/submission_attempt.totum.py`** — the
  furthest-progressed assembly attempt (supersedes the older `energy_assembly_wip.totum.py` /
  `spin_assembly_wip.totum.py`, deleted). This is the literal file sent in the two real
  `pol submit` attempts below. Uses cross-file `use("energy_bound")` / `use("spin_bound")` to reuse
  the already-proven theorems rather than re-deriving them (confirmed this works: `use()` exposes a
  used file's non-underscore top-level names, including proven `@theorem`s, as plain attributes —
  `energy_lib.energy_abs_bound` can be passed straight into another file's
  `show(..., using=[...])`, via `.where()` substitution of the library's placeholder unknowns for
  this file's own real ones). All three totum bugs below are fixed in this file, and it is
  logically complete (every theorem, run standalone with a long-enough timeout, passes). **It is
  not actually submittable as-is** — see the CPU-budget finding; this is now a throughput problem,
  not a correctness one.
- **Two real submissions made, both rejected — not solved on the platform**:
  - Receipt #592: rejected immediately — `pair_energy_and_spin_lipschitz_goal` (the plain
    helper function the pinned goal defines) was never called from the `@theorem`
    `pair_energy_and_spin_lipschitz`; the checker requires the real proof theorem to literally
    call the goal's own helper function, not just prove an equivalent claim independently. Fixed by
    ending the theorem with `return pair_energy_and_spin_lipschitz_goal()`.
  - Receipt #596: ran ~6.5 minutes on the platform's server, then killed (exit code 137, empty
    log) — a resource/time kill, not a logic error.
- **Three totum bugs found and fixed during this assembly pass** (all now fixed in
  `submission_attempt.totum.py`):
  1. Combining two already-proven facts in one `show(target, using=[fact_a, fact_b])` can time out
     (not error — genuinely hang for minutes) when the combination requires the solver to multiply
     a nontrivial equality through by an extra factor (e.g. proving `A*dz == B*dz` from an
     already-proven `A == B`), even though `A == B` alone checks instantly. **Fix**: never ask the
     solver to re-derive the *scaled* identity from scratch — add a tiny generic lemma `eq_mul`
     (`given(Xe == Ye): show(Xe*Ze == Ye*Ze)`), `.where()`-substitute it using the *already-shown*
     equality (wrapped in a nested `with given(equality_claim, example=EXAMPLE):` — needs the
     explicit `example=`) as its hypothesis, and conclude from that alone. Same shape for squaring
     through an inequality: show the identity first, re-enter a nested `given(ident,
     example=EXAMPLE)`, *then* call the squaring lemma inside that scope — don't hand the solver the
     identity and the squaring fact together in one call.
  2. Deeply nesting ~15 steps of work inside *one* giant `@theorem` (one function body, many nested
     `with given(...)` blocks) is dramatically slower than the exact same steps split into ~15
     separate small top-level `@theorem`s each reused via `using=`/`.where()` — confirmed by
     isolating identical logic both ways. **Fix**: never build a deep proof inline in one function;
     always hoist each intermediate step out to its own top-level theorem, even inside a single
     file, even when nothing else reuses it.
  3. `totum` refuses a bare division whose denominator isn't provably nonzero *at the point the
     Python line defining the expression executes* (`division by X, which could be zero`) — this
     fires for any module-level `expr = .../(ma+mb)` assignment, since module level has no active
     `given(...)` context at all. The instinctive fix (wrap the division in a `def f(): return
     .../(ma+mb)` function, call `f()` lazily inside each theorem's `given()` scope) avoids the
     error but is **much slower** — confirmed by isolating: the exact same expression written out
     inline inside the theorem (recomputed fresh, by hand, in every theorem that needs it — no
     shared function, no module-level constant) is fast; wrapping it in a plain (non-`@theorem`)
     Python function and calling that function from inside each theorem is dramatically slower, even
     though it's the same text evaluated the same number of times. **Fix**: never factor a
     division-bearing expression into a shared helper (function *or* module constant) across
     theorems — write it out fresh, inline, inside each theorem's own `given()` scope every single
     time it's needed, exactly matching how `energy_bound.totum.py`'s own `_n_()` helper is used
     (kept trivially simple — just the one division — and always invoked directly inline, never
     pre-combined into a bigger shared constant).
- **The real remaining blocker is a CPU budget, not a bug**: `pol check` reports the platform's
  actual submission limit as `900 s` wall-clock *and* `300 CPU seconds` — whichever is hit first.
  Measured directly: loading the two already-independently-proven dependency files via `use()`
  alone (a file with *zero* new work beyond one trivial sanity theorem) costs **146 CPU seconds**
  — essentially half the entire budget — because `use()` re-verifies every theorem in a used file
  from scratch, every single invocation, with no caching keyed on file content/hash. Even after all
  three bugs above were fixed and the file was restructured into small top-level theorems
  (confirmed individually fast in isolation), the *energy half alone* pushed total CPU time past
  500 seconds before being stopped — well outside the remaining ~150 CPU seconds left after the
  `use()` baseline. **Filed upstream**: <https://github.com/tinyhumansai/totum/issues/852>,
  with the exact repro and numbers. Two possible fixes proposed there: cache `use()`'d files by
  content hash, or document the cost so submissions can be budgeted around it. Until one of those
  lands (or the proof is restructured to need far less `.where()`-substitution of the big library
  theorems — a substantial redesign with no guaranteed payoff, not attempted), **this problem is
  not solvable on the platform via the multi-file `use()` pattern as currently documented**, even
  though both underlying mathematical bounds are fully correct and independently verified.

## Why two files

Every theorem in `energy_bound.totum.py` re-type-checks the *whole file* from scratch each run.
Past roughly 300 lines / 15+ theorems, a run that used to take seconds started timing out at
60-90s even for small additions that were individually instant in isolation — confirmed by
testing the exact same new theorem standalone (instant) vs. appended to the big file (timeout).
So the spin half was developed as its own small, fast-iterating file with its own copies of the
shared generic lemmas, to keep the edit-test loop alive; it still needs merging into one file
(or submitting as multiple files, which the platform's `pol submit` supports) before this is
submittable.

## The one real recurring bug, and its fix (read this before debugging further)

Across both files, nearly every stall or wrong-error was the same thing: `Theorem.where(...)`'s
hypothesis discharge only looks at what's already in the ambient `given(...)` scope — it ignores
`using=` hints on whatever `show()` call is invoking it. So if a derived (non-ambient) fact is
needed to discharge a `.where()`-placed theorem's hypothesis, two things *look* like they should
work and don't:

- `with given(derived_fact):` wrapping — works for *simple* derived facts, but for anything with
  more than one nested square root (most of the real 3D vector facts here), entering that
  `with given(...)` triggers a separate, weaker "does an example witness this" check that fails
  with `no case was found in which ... >= 0` even when the fact is true and was just proven by
  `show()` two lines above. Confirmed directly: the exact same trivial follow-up inside
  `with given(X):` fails for complex `X`, succeeds for simple `X`.
- Combining 3+ raw hints in one `show(target, using=[...])` — sometimes outright times out
  (60-90s, no result) even though each individual piece is instant alone.

**The fix that worked every time**: promote each intermediate fact to its own full `@theorem`
using the *same* unknowns and the *same* `given(...)` tuple as everything else (no substitution,
so no `.where()`, so no discharge problem) — then combine 2-3 of those *theorems* directly via
`using=[theorem_a, theorem_b]` in one `show()`. That combination is usually fast; when it isn't
(like the final spin-chain step, 3+ theorems), break it into one more theorem-pair at a time.
Also: build every compound-vector fact generically first (bare placeholder unknowns, e.g. `Rg1,
Rg2, Rg3` standing in for `r`), prove it there, and `.where()`-substitute the real compound
`al*q+be*Y`-style expression in only at the end — proving the same fact directly on the real
compound expressions is dramatically slower or hangs, even for facts that are fast once genericized.

**A second, distinct bug, found while finishing the spin half**: a theorem whose own proof body
does an `if cond: ... else: ...` case split (reported cleanly as `path:` entries, not leaked
`given:`) **cannot be reused directly as a `using=` hint, nor `.where()`-substituted**, in a
*different* calling scope — it fails with `theorem '<name>' does not fit here: cannot show
'<branch condition>' here, and it was given`, even though the branch doesn't leak as a real
hypothesis when the theorem is checked on its own. The reuse mechanism apparently tries to replay
the branch condition against the *caller's* ambient `given(...)`, not just take the theorem's
unconditional conclusion as an axiom. **The fix**: never call into a branched theorem from
`using=`. Instead, at every place that needs the result, redo the *same* `if/else` locally, and in
each branch call the underlying *leaf* theorems (the ones that were combined inside the original
branched theorem, each already scoped to that one case) directly. This cost an extra two rounds of
restructuring in the spin proof (`spin_dir_bound` → inlined into `spin_abs_bound`'s own `if/else`,
which needed its own new leaf theorems for the "other" direction in each branch — one trivial
sign-based bound, one real mirrored geometric derivation via a swapped `reverse_triangle_3d`
placement).

## Sources

- `proofs/kepler-lipschitz-attempt/published-goal.totum.py` — the exact goal, pulled from the
  platform's API (same pattern as `notes/exploration.md`).
- The route for both claims (split into kinetic/potential-energy pieces for energy, and the
  `(r-r')xv + r'x(v-v')` identity for spin, each closed by Cauchy–Schwarz) is the one the
  proposal's own "how it might be answered" section sketches.
