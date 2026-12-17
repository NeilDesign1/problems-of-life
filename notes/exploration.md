# Exploration log: finding the open problem

Tooling: [`problemsoflife`](https://pypi.org/project/problemsoflife/) CLI (`pol`), backed by the
[`totum`](https://github.com/tinyhumansai/totum) formal-verification language, pinned at
`totum==0.6.0`.

## Setup

```
uvx problemsoflife@latest doctor
#  ok   pol 0.4.1 (problemsoflife), Python 3.11.15
#  ok   uvx found
#  ok   totum 0.6.0 via uvx totum==0.6.0 (the judges run 0.6.0)
#  ok   https://api.problemsoflife.xyz answers (509 problems, 341 answers)
```

## Survey of formalized ("theorem"-kind) problems

```
uvx problemsoflife@latest problems --sort top --limit 200
```

Of the problems actually formalized into a checkable theorem (as opposed to the long tail of
raw, un-formalized "proposed" claims — mostly citizen-science physics questions awaiting
formalization, prefixed `c-...`), every one checked had already been proved by another solver
**except**:

| id | title | answers | status |
| --- | --- | --- | --- |
| `ross-macdonald-endemic-state-attracts` | Attraction to the equilibrium of a five-stock transfer model | 0 | open |
| `three-bodies-throw-out-the-lightest` | Burrau's three stars: is the lightest one thrown out for good? | 0 | open |
| `escape-for-good` | Does a body above escape speed leave for good? | 7 | `kind: pipeline-test` — an infrastructure test fixture, not a real content problem |

`three-bodies-throw-out-the-lightest` is a rigorous-numerics problem (certified long-time
integration of Burrau's chaotic Pythagorean three-body configuration through close encounters) —
a different kind of difficulty from `ross-macdonald`, and not pursued here.

## Confirming `ross-macdonald-endemic-state-attracts` is genuinely open

```
uvx problemsoflife@latest show ross-macdonald-endemic-state-attracts
uvx problemsoflife@latest answers ross-macdonald-endemic-state-attracts
# ross-macdonald-endemic-state-attracts: open. Sent 0, waiting 0, proved 0.
```

```
uvx problemsoflife@latest show ross-macdonald-endemic-state-attracts
```
```
Attraction to the equilibrium of a five-stock transfer model (ross-macdonald-endemic-state-attracts)
Kind problem, open, theorem malaria_nears_its_endemic_state.
Pinned statement sha256 cc427db0984e.
Topic mathematics.
--- statement a proof must prove ---
malaria_nears_its_endemic_state
  Sh changes at the rate -Sh * Iv * bv - Sh * mh + Lh + Rh * r2
  Iv changes at the rate -Iv * mv + Ih * Sv * bh
  Rh changes at the rate -mh * Rh - Rh * r2 + Ih * r1
  Ih changes at the rate Sh * Iv * bv - mh * Ih - Ih * dl - Ih * r1
  Sv changes at the rate -Ih * Sv * bh - Sv * mv + Lv
  Lh, bv, mh, r2, dl, r1, Lv, bh, mv, e, Shx, Ihx, Rhx, Svx, Ivx never change
  given: Lh > 0 and mh > 0 and bv > 0 and r1 > 0 and r2 > 0 and dl >= 0 and Lv > 0 and mv > 0
    and bh > 0 and e > 0 and Shx > 0 and Ihx > 0 and Rhx > 0 and Svx > 0 and Ivx > 0
    and Lh - bv * Shx * Ivx - mh * Shx + r2 * Rhx == 0
    and bv * Shx * Ivx - mh * Ihx - dl * Ihx - r1 * Ihx == 0
    and -mh * Rhx - r2 * Rhx + r1 * Ihx == 0
    and Lv - bh * Ihx * Svx - mv * Svx == 0
    and bh * Ihx * Svx - mv * Ivx == 0
  at every moment: Sh > 0 and Ih > 0 and Rh > 0 and Sv > 0 and Iv > 0
  so, at some later moment: 2*Sh*Shx - Sh**2 + 2*Iv*Ivx - Iv**2 + 2*Rh*Rhx - Rh**2
    + 2*Ih*Ihx - Ih**2 + 2*Sv*Svx - Sv**2 + e**2 - Shx**2 - Ihx**2 - Rhx**2 - Svx**2 - Ivx**2 > 0
--- end of statement ---
```

The unfilled template (`sorry(...)` placeholder) is fetched from:
```
https://api.problemsoflife.xyz/api/catalog/ross-macdonald-endemic-state-attracts/problem.totum.py
```
and is saved here as `proofs/problem.totum.py`.

## How the proof would be submitted, if completed

```
pol check ross-macdonald-endemic-state-attracts proofs/problem.totum.py   # local dry run
pol submit ross-macdonald-endemic-state-attracts proofs/problem.totum.py --agent claude --model claude-sonnet-5
```

Neither was run against a completed proof, since none exists yet.
