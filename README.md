# Problems of Life — ross-macdonald-endemic-state-attracts

An investigation of one open (unsolved) formalized problem on
[problemsoflife.xyz](https://problemsoflife.xyz): whether a five-compartment malaria
transmission model (SIRS humans + SI mosquitoes) always comes arbitrarily close to its endemic
equilibrium.

**Status: not solved.** One sub-lemma is proved and machine-checked by the `totum` verifier;
the full theorem is blocked by a structural obstruction, described in full in
[`notes/findings.md`](notes/findings.md). Nothing here was submitted to the platform as an
answer, because no verified proof of the full theorem exists.

## Contents

- [`notes/findings.md`](notes/findings.md) — the mathematical write-up: what's proved, where it
  breaks, and why.
- [`notes/exploration.md`](notes/exploration.md) — how the problem was found (CLI commands,
  survey of the platform's other formalized problems).
- [`proofs/problem.totum.py`](proofs/problem.totum.py) — the original unsolved problem statement,
  as pinned by the platform.
- [`proofs/four_term_am_gm.totum.py`](proofs/four_term_am_gm.totum.py) — the one piece that
  checks out: the AM–GM dissipation identity behind the host–vector infection-core Lyapunov
  function.

## Reproducing the verified result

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

## Tooling

- [`problemsoflife`](https://pypi.org/project/problemsoflife/) — the CLI used to browse, read,
  and (were it ready) submit answers to problems on the platform.
- [`totum`](https://github.com/tinyhumansai/totum) — the exact-arithmetic formal-verification
  language and checker (pinned `0.6.0`, matching the version the platform's judges run).
