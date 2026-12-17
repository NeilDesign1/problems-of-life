# Formalizing c-77b8b1efcae2: "How long does a spinning ball slide and curve?"

Date: 2026-12-17. A second, separate effort from the `ross-macdonald` investigation
(see [`findings.md`](findings.md)): instead of proving an already-formalized theorem, this
turns an **approved but not-yet-formalized proposal** into a checkable Totum goal — the
`propose → formalize → solve` pipeline described in `https://problemsoflife.xyz/llms.txt`,
sections "What totum can state" and "Formalize a problem".

## The source proposal

[`c-77b8b1efcae2`](https://problemsoflife.xyz) — a uniform solid ball thrown with any velocity
and spin across a level lane slides under Coulomb friction for exactly
`t* = 2|u0| / (7 mu g)` (u0 = initial contact-point velocity), then rolls forever at the
constant velocity `v0 - (2/7) u0`. Picked over other approved proposals because it's
fixed-dimensional vector mechanics with a clean closed-form answer — no arbitrary-family-size
or topology traps.

## A hard architectural limit, found by reading the validator's own source

`pip install problemsoflife` bundles the actual formalization checker at
`problemsoflife/data/formalization/formalize.py`. Reading it directly (rather than guessing from
error messages across several failed submissions) showed:

- The submitted program's **last statement must be a bare `@theorem` function**, and that
  function's entire body must be `with given(<only positional args, no keywords>): <plain
  name = expr lines>; return <call>`. No docstrings anywhere (a docstring makes the body length
  wrong and is read as a stray non-assignment statement). No `quantity(...)` — only
  `unknown`, `exact`, `use`, `abs`, `sqrt`, `change`, `pi` are recognized names. No keyword
  arguments to any call, including `unknown(..., above=0)` — bounds go in `given(...)` instead.
  At most 600 total AST nodes in the file.
- **The returned call must be exactly one of `show`, `lasts`, `happens`, `reaches`** — not
  `sorry(...)`. (A comment in the source explains `sorry()` directly inside `given(...)` was
  disallowed by totum 0.6.0's ADR 67; the tool itself generates a `sorry()`-wrapped "starter"
  file afterward, for whoever tries to prove it.)
- Each of those four calls takes **one single `Claim`** as its goal — not a conjunction of
  several. `happens(goal, rates, counts_down, by)` in particular only certifies an *upper
  bound* on when `goal` becomes true, not an exact moment.

Put together: this pipeline cannot express "slides for *exactly* t*, reaches *exactly* this
velocity, *then* rolls unchanged forever" as one submission. It can express "the point of
contact stops sliding within a computable time bound" via `happens`. That's what got
formalized — a real but narrower piece of the source claim, flagged as such in the scope text
sent with the formalization.

## Finding the exact shape by running the validator locally, not by guessing

`problemsoflife/data/formalization/formalize.py` imports `goal_statement.py` (bundled
alongside it) which imports `from pol import ...` — `pol` is `problemsoflife/pol.py` inside the
installed package. Importing both onto `sys.path` makes the real `check(program, topic)`
function callable directly:

```python
import sys
sys.path.insert(0, ".../problemsoflife/data/formalization")
sys.path.insert(0, ".../problemsoflife")
import formalize
result = formalize.check(open("c-77b8b1efcae2.totum.py").read(), "physics")
print(result["statement"])   # the exact rendered goal, before spending a submission on it
```

This caught a real modeling bug before submission, too: the first working draft declared
`u_size = unknown("u_size")` (the speed of the sliding point) but gave it no rate, so the
renderer correctly reported "u_size never changes" — which directly contradicts the
`throughout` fact `u_size**2 == ux**2 + uy**2` once `ux, uy` are driven to zero. Fixed by
giving `u_size` its own exact rate, `-(7/2) mu g` (verified independently in
[`four_term_am_gm.totum.py`](../proofs/four_term_am_gm.totum.py)'s sibling probe,
`d/dt sqrt(ux^2+uy^2) = -(7/2) mu g` exactly, since `(sqrt(e))^2 == e` lets `show()` cancel the
square root symbolically).

## What's in this repo

- [`c-77b8b1efcae2.totum.py`](../formalizations/c-77b8b1efcae2.totum.py) — the exact file
  submitted with `pol formalize`.
- [`c-77b8b1efcae2.published.totum.py`](../formalizations/c-77b8b1efcae2.published.totum.py) —
  what the platform published after review (fidelity 1.00, substance "substantive"): the
  `_goal()` helper plus the `sorry()`-wrapped theorem, fetched from
  `https://api.problemsoflife.xyz/api/catalog/c-77b8b1efcae2/problem.totum.py`.

The problem is now listed as `(problem, open, physics)` in the catalog — open for anyone,
including a future session, to answer.
