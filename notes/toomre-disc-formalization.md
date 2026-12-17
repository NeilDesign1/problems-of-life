# Formalizing c-6a0c508228c4: "When does a spinning disc of gas break into rings?"

Date: 2026-12-17. Third formalization effort (after `c-77b8b1efcae2`, the spinning-ball
problem). **Status: unresolved.** Nothing is published. Eight formalization attempts were
sent and rejected; this file is the full record, the math, and the specific tooling
limitation that blocked it, so whoever picks this up next doesn't repeat the same eight
steps.

## The source proposal

[`c-6a0c508228c4`](https://problemsoflife.xyz) asks for the Toomre-style instability
criterion of a razor-thin, uniform gas disc: some ring-shaped ripple grows exponentially if
and only if `c·K < π·G·S`, where `S` is surface density, `c` is sound speed, `K` is the
epicyclic frequency, and `G` is the gravitational constant. Source: P. J. Armitage,
*Lecture notes on accretion disk physics* (2022), section II.E, arXiv:2201.07262.

## The math (worked correctly, verified independently)

A ring-shaped ripple of real wavenumber `k ≠ 0` has squared growth rate

```
w²(k) = c²k² − 2πGS|k| + K²
```

(the gravity term uses `|k|`, not `k` — the self-gravity response of an axisymmetric ripple
depends only on wavelength, not the sign of `k`; an early draft got this wrong and a
reviewer correctly caught it). Writing `piG` for `π·G` (see below for why), this is a
parabola in `|k|` with minimum at `|k| = piG·S/c²`, where its value is exactly
`K² − (piG·S/c)²`. Completing the square:

```
c² w²(k) − ((cK)² − (piG·S)²) = (c²|k| − piG·S)²  ≥ 0, for every real k
```

Since `cK + piG·S > 0` always, the sign of `(cK)² − (piG·S)²` is exactly the sign of
`cK − piG·S`. So:

- if `cK < piG·S`: that minimum is negative, so the ripple at `|k| = piG·S/c²` grows
  (**existence** half);
- if `cK ≥ piG·S`: the minimum is non-negative, so `w²(k) ≥ 0` for every `k` (**stability**
  half, no ripple grows anywhere).

Both halves were independently verified true — the existence half by direct substitution
and by an actual `totum` proof (not just rendered structure, see below); the stability half
by hand via the same completing-the-square identity.

## Two totum-specific gotchas, found the hard way

- **`pi` is inexact in totum** ("a bounded, not exact, quantity" per its own vocabulary),
  so it cannot appear in a claim that needs exact algebraic cancellation — multiplying an
  `Unknown` by `pi` raises `ChemError: ... is not exact`. Fix: fold `π·G` into one symbol,
  `piG = unknown("piG", ...)`, since the claim never needs `π` and `G` separately.
- **A "fully general, parameter-free" identity renders as vacuous.** An early attempt tried
  stating one identity that was true for *every* `k` *and* implied both directions at once.
  It was true — but once totum's own canonicalizer simplifies it, every occurrence of `S`,
  `c`, `K`, `piG` cancels out, leaving the rendered goal as `sqrt(k²)² = k²`
  (i.e. `|k|² = k²`), with zero dependence on the actual physics. A threshold claim is
  inherently conditional on the parameters' relationship; it cannot also be a universal
  identity and still say anything about the threshold. Lesson: check the *rendered,
  canonicalized* statement before submitting, not just whether `totum` accepts the syntax.

## The architectural finding: this pipeline cannot state an "iff" in one submission

`problemsoflife`'s formalization pipeline (`problemsoflife/data/formalization/formalize.py`,
read directly from the installed package, not guessed from error messages) requires the
submitted theorem's single `return` to be a call to exactly one of `show`, `lasts`,
`happens`, or `reaches`:

- `show(claim)` — one static comparison.
- `lasts(rates, always, never_falls, ...)` — one invariant, true at the start, that
  persists forever (a ∀-shaped claim: "for every later moment").
- `happens(goal, rates, counts_down, by, ...)` — a genuine existence claim ("goal becomes
  true at some moment") — an ∃-shaped claim.
- `reaches(rates, start, goal, within)` — bounded motion-following from an exact start.

Critically, the restricted pre-theorem syntax this pipeline accepts **forbids any `if`
statement** before the theorem (every line must be a plain `name = expr` assignment — see
`formalize.py`'s `parse()`, which requires `isinstance(node, ast.Assign)` for every
statement in scope). So there is no way to case-split between "the existence direction" and
"the stability direction" inside one submission, and no way to return two claims from one
theorem.

This claim is inherently an "iff": existence of an unstable mode (∃, `happens`-shaped) in
one regime, and a universal absence of one (∀, `lasts`-shaped) in the complementary regime.
**Both halves were built, verified true, and submitted separately — and each was rejected
by the reviewer for stating only its own half and not the other.** This is not a proof-
writing failure; it is the tool only being able to state one of {∃, ∀} per submission, for
a claim that needs both.

### The eight attempts (full detail in `all-attempts-raw.json` in this folder)

| # | Shape | Outcome |
|---|---|---|
| 1 | `show`, specific witness `k`, signed `k` in gravity term | Rejected: add converse; fix `|k|` |
| 2 | `show`, general `k`, signed `k` (pre-`|k|`-fix) | Rejected: add explicit existence; fix `|k|` |
| 3 | `show`, witness equality, `|k|` fixed | Rejected: only one witness; state for every `k` |
| 4 | `show`, general identity, `|k|` fixed | **Not submitted** — found locally to collapse to a vacuous tautology under canonicalization (see above) |
| 5 | `show`, conditional witness, `|k|` fixed | Rejected: same ask, repeated (confirmed not a one-off) |
| 6 | `happens`, genuine existence, `k` as its own clock, `|k|` implicit since `k≥0` on the sweep | Verified true with real `totum`. **Rejected: add the converse** |
| 7 | `lasts`, genuine ∀-invariant, stability half, `k` as its own clock | Rejected by the local checker first (`always=[]` must be explicit) |
| 8 | Same as 7, fixed | **Rejected: add the converse** (the mirror image of attempt 6's rejection) — plus a new, much larger ask: derive `w²(k)` itself from the mass, momentum and Poisson equations, not just cite it |

Attempts 6 and 8 are the two complementary, individually-correct, individually-verified
halves. Whoever works on this next should start from them (in `final-existence-happens.totum.py`
and `final-stability-lasts.totum.py` in this folder) rather than re-deriving from scratch.

### One more wrinkle: the review system appears to drop `<` and `>` characters

Several review notes, pulled via the raw signed API call (not the CLI's rendering — see
`all-attempts-raw.json`), contain garbled comparisons: `"c*KpiG*S"` instead of
`"c*K<piG*S"`, `"w2(k)0"` instead of `"w2(k)<0"`. This is consistent across multiple
independent review notes and looks like an HTML/XML-style sanitizer stripping `<`/`>`
characters before storage, not a one-off typo. It cost real time: one rejection was
initially (mis)read as demanding a mathematically false claim ("w² = 0 for every k" at the
threshold, when it's actually zero only at the one critical wavenumber) before realizing the
likely corruption (`"w² ≥ 0"` losing its `≥`'s `>` half). Worth flagging to whoever maintains
the review pipeline, independent of this specific problem.

## Final ask the reviewer left on the table

The last rejection (attempt 8) also asked for the dispersion relation to be *derived*, not
asserted from the cited lecture notes — i.e., modeling the linearized continuity, momentum,
and Poisson equations for the thin disc from scratch. That is a substantially larger
undertaking than anything attempted here, and is the next real step for whoever continues
this.
