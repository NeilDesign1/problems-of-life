# Ross–Macdonald attractor: why the proof doesn't close

Investigation date: 2026-12-17
Problem: [`ross-macdonald-endemic-state-attracts`](https://problemsoflife.xyz) on Problems of Life
Theorem: `malaria_nears_its_endemic_state`
Status: **unsolved** — this is the only formalized ("theorem"-kind) problem on the platform
with zero accepted answers; every other listed problem has already been proved by another solver.

Rendered write-up (design treatment, same content): see the published artifact linked from the
session this repo came from, or read this file directly.

## 1. The model

Five compartments. Humans move `Sh → Ih → Rh → Sh` (susceptible, infected, recovered-with-waning-
immunity); mosquitoes move `Sv → Iv` only (no recovery):

```
Sh' = Lh - bv*Sh*Iv - mh*Sh + r2*Rh
Ih' = bv*Sh*Iv - (mh+dl+r1)*Ih
Rh' = r1*Ih - (r2+mh)*Rh
Sv' = Lv - bh*Sv*Ih - mv*Sv
Iv' = bh*Sv*Ih - mv*Iv
```

All rate constants (`Lh, mh, bv, r1, r2, dl, Lv, mv, bh`) are positive (`dl` may be zero). The
`GIVEN` clause fixes a specific endemic equilibrium `(Shx, Ihx, Rhx, Svx, Ivx)`, all positive,
satisfying the five balance equations (each compartment's inflow equals its outflow there).

**Claim**: for any margin `e > 0`, starting anywhere in the positive orthant, the trajectory comes
within `e` (Euclidean distance) of the equilibrium at *some* later moment. This is existential —
"at some later moment," not "eventually forever" — which is weaker than full asymptotic stability
but still requires the state to get arbitrarily close to that one specific point infinitely often
in the limit, i.e. that the equilibrium attracts the orbit's closure, not just that *some* bounded
quantity settles.

## 2. What doesn't work: the raw Euclidean distance

The naive candidate Lyapunov function `V = (Sh-Shx)² + (Ih-Ihx)² + (Rh-Rhx)² + (Sv-Svx)² + (Iv-Ivx)²`
is **not** monotonically non-increasing in general. Writing the linearized dynamics around the
equilibrium as perturbations `(a,b,c,p,q) = (Sh-Shx, Ih-Ihx, Rh-Rhx, Sv-Svx, Iv-Ivx)`, the
quadratic part of `dV/dt` contains a cross term between `b` (human-infected deviation) and `q`
(mosquito-infected deviation) with coefficient `bv·Shx + bh·Svx`. Restricting to the 2-dimensional
slice `a = c = p = 0`, `dV/dt` reduces to

```
-(mh+dl+r1)·b² - mv·q² + (bv·Shx + bh·Svx)·b·q
```

whose discriminant is positive — and hence the form is sign-indefinite — whenever
`(bv·Shx + bh·Svx)² > 4·(mh+dl+r1)·mv`, which is not excluded by any hypothesis in `GIVEN`. So for
some admissible parameter choices, raw Euclidean distance increases near the equilibrium. This
isn't a proof-writing inconvenience; the claim genuinely needs a *weighted* Lyapunov function.

## 3. What does work: the infection core

Standard technique for bilinear-incidence epidemic models (Korobeinikov; Guo–Li–Shuai
graph-theoretic Lyapunov functions for networked/multi-group models): use the Volterra function
`g(u) = u - 1 - ln(u)` (≥ 0, zero only at `u=1`) on each compartment that participates in the
mass-action infection terms, weighted by the equilibrium flux.

Restricting to the four compartments that carry the `bv·Sh·Iv` / `bh·Sv·Ih` bilinear terms
(`Sh, Ih, Sv, Iv`), and using the equilibrium identities
`bv·Shx·Ivx = (mh+dl+r1)·Ihx` and `bh·Svx·Ihx = mv·Ivx` to balance weights, every term
in the combined derivative cancels except:

```
A · [4 - 1/x - 1/p - x·q/y - p·y/q]      where x=Sh/Shx, p=Sv/Svx, y=Ih/Ihx, q=Iv/Ivx
                                                A = bv·Shx·Ivx > 0
```

The four terms `1/x, 1/p, xq/y, py/q` have product exactly 1, so by AM–GM their sum is at least 4,
with equality iff `x = p = 1` and `y = q`. **This piece is correct and machine-verified** —
see [`proofs/four_term_am_gm.totum.py`](../proofs/four_term_am_gm.totum.py):

```
$ python -m totum --evidence proofs/four_term_am_gm.totum.py
ok
proofs/four_term_am_gm.totum.py: ok (1 theorems; resting 1 on assumptions)
  theorem 'four_term_am_gm': rests on assumptions
    given: 'x > 0'
    given: 'p > 0'
    given: 'y > 0'
    given: 'q > 0'
```

(`totum`'s `show(claim, using=hints)` runs an automatic sum-of-squares style search using the
supplied hint expressions as candidate squares — it isn't told the AM–GM proof, just given enough
candidate terms to find one.)

## 4. Where it breaks: the fifth compartment

`Rh` (recovered humans) sits outside the infection cycle. It only couples to the rest of the
system through two linear edges: `+r2·Rh` feeding back into the `Sh` equation (waning immunity),
and `r1·Ih` feeding into its own equation (recovery). This closes a third cycle,
`Sh → Ih → Rh → Sh`, layered on top of the host–vector cycle the AM–GM bound already covers.

I tried extending the Lyapunov function with an `Rh` term of each standard kind:

- **Logarithmic**, matching the other four: `m·Rhx·g(Rh/Rhx)`.
- **Quadratic**, the natural choice for a compartment with no bilinear term of its own:
  `(k/2)·(Rh-Rhx)²`.

For both, I computed the exact contribution on the set where the infection-core bound is already
tight (`x=1, p=1, y=q` — i.e. `Sh=Shx`, `Sv=Svx`, `Ih/Ihx = Iv/Ivx`), where the AM–GM piece
contributes exactly 0, so whatever the `Rh` term does there determines the sign of the whole
derivative.

**Quadratic case, worked in full.** On that set, the leftover `Sh`-side term (`r2·(Rh-Rhx)·(1-Shx/Sh)`)
vanishes (`x=1`), and the quadratic `Rh` term's own derivative is

```
k·r1·(Rh-Rhx)·(Ih-Ihx) - k·(r2+mh)·(Rh-Rhx)²
```

As a function of `(Rh-Rhx)` alone (for any fixed `Ih ≠ Ihx`), this is a downward parabola;
completing the square, its **maximum over all values of `Rh`** is

```
k · r1² · Ihx² · (y-1)² / (4·(r2+mh))        where y = Ih/Ihx
```

which is **strictly positive whenever `y ≠ 1`, for every `k > 0`.** There is no weight that
avoids this — the maximum scales linearly in `k`, so smaller `k` only shrinks it, never zeroes
it (and `k=0` drops `Rh` from the Lyapunov function entirely, which isn't a proof of anything
about `Rh`).

The logarithmic case fails the same way (shown by direct substitution, not reproduced here in
full): e.g. with `x=1, p=1`, `y=3` (`Ih = 3·Ihx`), `v=2` (`Rh = 2·Rhx`), the combined `Rh`
log-term's contribution is `m·(r2+mh)·Rhx·(v-1)(y-v)/v = m·(r2+mh)·Rhx/2 > 0` for any `m > 0`.

**Why this isn't a dead end specific to my two attempts**: the root cause is structural, not a
bad weight. The `Sh → Ih` edge of the waning-immunity cycle carries rate `bv·Iv` — a function of
the *state*, not a fixed constant. The AM–GM telescoping trick that makes the host–vector cycle
work requires every edge weight around a cycle to be a constant, so that the ratios multiply to
exactly 1. The `Sh-Ih-Rh` cycle doesn't have that property, because its `Sh→Ih` edge is shared
with (and already fully accounted for by) the other cycle.

## 4b. One more attempt: a non-separable joint term

Before giving up on a direct construction, I tried the obvious non-separable candidate: instead
of scoring `Ih` and `Rh` independently and summing, score their *mismatch*,
`h = (y - v)² / 2` where `y = Ih/Ihx`, `v = Rh/Rhx`. Computed symbolically via `totum`'s
`change()` (see `proofs/joint_term_probe.totum.py`) and simplified using the equilibrium
identity `r1·Ihx = (r2+mh)·Rhx`, its derivative along the real dynamics reduces to

```
y·v·(r1 + 2·r2 + 3·mh + dl)  -  y²·(r1 + r2 + 2·mh + dl)  -  v²·(r2 + mh)  +  (y - v)·Sh·Iv·bv/Ihx
```

The `y²`, `v²`, and `y·v` coefficients don't match any perfect-square pattern (a true
`-(y-v)²`-style bound would need the `y²` and `v²` coefficients to equal half the `y·v`
coefficient in magnitude, which they don't here — e.g. the `v²` coefficient `(r2+mh)` has no
relation to the `y·v` coefficient `(r1+2r2+3mh+dl)` forced by any hypothesis), and there's still
an uncancelled cross term with the infection-core variables. This single candidate doesn't work
either; I'm leaving it in the repo as a documented negative result rather than a general proof
that *no* non-separable function can work.

## 5. What would actually close this

1. **A non-separable Lyapunov function** that couples the `Ih` and `Rh` deviations jointly rather
   than scoring each compartment independently and summing. The state-dependence of the shared
   edge is exactly what a sum-of-independent-terms function cannot absorb; something that tracks
   a combined quantity (e.g. a function of `Ih` and `Rh` together, not `f(Ih) + g(Rh)`) might.
2. **Or a counterexample.** SIRS-type vector-borne models with waning immunity are documented in
   the epidemiological literature to undergo Hopf bifurcations (sustained oscillations) for some
   parameter regimes. If that occurs here, the theorem as stated is false, and the correct
   resolution is a concrete parameter choice plus a certified limit cycle — itself a nontrivial
   undertaking (certifying a limit cycle is generally harder than certifying a fixed point).
3. Either route is open-ended research, which is consistent with this being the one problem left
   unsolved among the platform's formalized claims.

## 6. What's in this repo

- `proofs/problem.totum.py` — the original, unsolved problem statement as pinned by the platform
  (fetched from the catalog API; `sorry(...)` still in place — this is *not* a solution).
- `proofs/four_term_am_gm.totum.py` — the one piece of the argument that is fully proved and
  machine-checked by `totum`.
- `notes/findings.md` — this file.
- `notes/exploration.md` — log of how the open problem was found (CLI commands, platform survey).

No answer was submitted to the platform for this problem, because no verified proof exists. A
`sorry`-containing or hand-wavy submission would just be recorded as "not proved" and wouldn't
represent genuine progress — that's not what this repo is claiming.
