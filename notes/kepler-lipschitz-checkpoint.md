# c-3ad573fc9942: checkpoint, in progress (not finished)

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

- **`proofs/kepler-lipschitz-attempt/energy_bound.totum.py`** — the **energy claim is fully
  proved**, both directions (`energy_abs_bound`, the last theorem in the file), machine-checked,
  resting on exactly the problem's stated hypotheses and nothing else (confirmed clean — no
  leaked assumptions anywhere in the chain). 17 theorems total, ending with that one.
- **`proofs/kepler-lipschitz-attempt/spin_bound_wip.totum.py`** — the **spin claim is not
  finished**. Built and verified, in a *separate* file (kept apart from the energy file on
  purpose — see "why two files" below): the cross-product bound (`|a x b| <= |a||b|`), the
  cross-product-difference identity, the triangle/Cauchy–Schwarz chain bounding
  `|(r x v) - (r' x v')|`, and the pieces of the final squared-difference step
  (`sum_sqrtG_bound`, `rev_cross_bound_g`, `diffC_final_bound`, `sq_diff_identity_g`). The very
  last theorem (`spin_step_bound`, combining all of those into the one remaining inequality) was
  mid-debug when this was pushed — check it first when resuming; it may already pass, or may need
  one more of the same kind of fix described below.
- **Not started**: assembling both halves into the goal's *exact* published variable names and
  claim shape (`de`, `le`, `lg`, the `P*t <= B|t|` trick, Jacobi `al, be` rows — see
  `published-goal.totum.py`), and running `pol check` against it.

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

## Sources

- `proofs/kepler-lipschitz-attempt/published-goal.totum.py` — the exact goal, pulled from the
  platform's API (same pattern as `notes/exploration.md`).
- The route for both claims (split into kinetic/potential-energy pieces for energy, and the
  `(r-r')xv + r'x(v-v')` identity for spin, each closed by Cauchy–Schwarz) is the one the
  proposal's own "how it might be answered" section sketches.
