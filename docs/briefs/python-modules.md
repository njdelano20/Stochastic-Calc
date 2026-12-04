# Brief: write Python companion modules M1–M8

Repo: `C:\Users\Nick Delano\OneDrive\Documents\Finance\Stochastic-Calc`. Read `CLAUDE.md` first, then
the finished exemplar you must match in tone, depth and structure:

- `python/notebooks/src/m00_calculus.py` — notebook source (percent format, `# %% [markdown]` / `# %%`)
- `python/exercises/m00.py` — Nick's stubs
- `python/tests/test_ex_m00.py` — the grader; `python/solutions/m00.py` — reference answers (gitignored)
- `python/stochcalc/*.py` — the library. **Import from it; do not edit it.** If a function is wrong or
  missing, write a local helper in the notebook and report the library problem (with a reproducer) in
  your final message.

## The reader

Nick: finance student, learning calculus right now (missed the product rule and the definite integral on a
diagnostic), finished textbook ch1–2 (probability, PMFs, binomial/Poisson/exponential, expectation,
covariance, densities, LLN/CLT). Plain-language explanation next to every formula, as in M0. Derivations in
numbered steps (1), (2), … Each claim gets an `assert` right after it. No measure theory beyond the vocabulary
needed. Original writing — this is our own curriculum, not a copy of any course.

## Per module, produce exactly these four files (and touch nothing else)

1. `python/notebooks/src/mNN_<slug>.py`
   - Title cell: `# Module N — <title>`, then **Read alongside:** (textbook lessons from the README list) and
     **Calculus needed:** (which M0 sections), a one-paragraph "what this module is for", a concept table.
   - 6–9 sections, each: idea in words → formula → code → `assert`s. At least 25 asserts. 2–4 figures (`plt.show()`).
   - A "Solved exercises" section near the end: 3 worked problems with full solutions and asserts.
   - A "Canonical thread" note (1 short cell): what this module contributes to pricing the ATM call in
     `stochcalc/canonical.py`, with a check against `canonical.closed_form()` when it makes sense.
   - Ends with a Summary and "Next: exercises/mNN.py, then Module N+1".
   - Seeds: `from stochcalc import rng; g = rng(<int>)`. Monte Carlo asserts use
     `montecarlo.estimate(...).contains(theory)` (4 standard errors) — never a loose tolerance tuned to a seed.
     Choose sample sizes so the whole notebook runs in under ~20 s.
2. `python/exercises/mNN.py` — 4–6 stub functions (docstring says exactly what to return; body
   `raise NotImplementedError`). Mix: one calculus-flavoured, the rest on the module's topic. Header docstring
   says `uv run pytest tests/test_ex_mNN.py -v`.
3. `python/tests/test_ex_mNN.py` — grader, same pattern as `test_ex_m00.py` (`exercise("mNN")`, `attempt(...)`).
   Tests check properties/values without printing the answer formula.
4. `python/solutions/mNN.py` — reference answers that pass the grader.

## Done means (run from `python/`)

```
uv run python tools/build_notebooks.py
uv run pytest -q tests/test_notebooks.py -k mNN
$env:STOCHCALC_SOLUTIONS=1; uv run pytest -q tests/test_ex_mNN.py     # (bash: STOCHCALC_SOLUTIONS=1 uv run ...)
uv run pytest -q tests/test_ex_mNN.py                                 # all SKIPPED with stubs
```

All green. Run each notebook twice with different seeds once (temporarily) to be sure no MC assert depends on
luck, then restore the seed. Do not commit, do not edit the roadmap, README, CLAUDE.md, library, or other
modules' files — the coordinator does that. Report: files, assert count per notebook, runtime, any library
issues, anything you were unsure about.

## Module contents (topics to cover)

- **M1 `m01_martingales`** — information as a filtration on coin-toss trees (`stochcalc.discrete`); conditional
  expectation as averaging over atoms (tower property, taking out what is known, checked by enumeration);
  martingales (fair walk, S_n² − n, exponential martingale for biased coin); stopping times; optional stopping
  and gambler's ruin (probability b/(a+b), duration ab, biased case) vs simulation; a stopping time that is NOT
  allowed (doubling strategy) and why.
- **M2 `m02_brownian`** — scaled coin walk → Brownian motion (CLT at fixed t, covariance min(s,t)); defining
  properties checked on simulated paths; independent increments; scaling; non-differentiability (difference
  quotients blow up like 1/√h); running maximum and first-passage via the reflection principle, simulation
  bias from discrete monitoring and the Brownian-bridge correction (`brownian.brownian_bridge_max_correction`).
- **M3 `m03_ito_integral`** — total variation blows up, quadratic variation → T (path by path, as n grows);
  cross variation of independent BMs → 0; the Ito integral as left-point sums for simple then general
  integrands; ∫W dW = (W_T² − T)/2 vs Stratonovich (W_T²)/2; Ito isometry E[(∫H dW)²] = E[∫H² dt]; zero mean and
  martingale property; Riemann (dt) integrals of W.
- **M4 `m04_ito_formula`** — derive Ito's formula from Taylor + dW² = dt (link back to M0 §2 corner term and §4);
  verify path-by-path on fine grids for f = x², eˣ, sin; time-dependent f(t, W); GBM as e^{σW + (μ−σ²/2)t}
  checked against Euler; multi-dimensional Ito with correlated BMs via Cholesky (dW¹dW² = ρ dt); stochastic
  product rule d(XY) = X dY + Y dX + dX dY; integration by parts; the Ito correction explains why
  E[log S_T] ≠ log E[S_T].
- **M5 `m05_sdes`** — what an SDE solution is; Euler–Maruyama; existence/uniqueness (Lipschitz) intuition and a
  non-unique example (dX = 3X^{2/3}dt); GBM; OU/Vasicek (exact sampling, mean/variance vs `ou_mean`/`ou_var`,
  stationary distribution); Vasicek bond price by MC of exp(−∫r dt) vs `vasicek_bond`; CIR (Feller condition,
  full truncation, mean vs `cir_mean`, bond vs `cir_bond`); the generator and Dynkin's formula (E f(X_T) − f(x)
  = E ∫ Lf dt) checked numerically; Kolmogorov backward equation idea.
- **M6 `m06_girsanov`** — change of measure on a finite space first (reweight a die); Radon–Nikodym density,
  E_P[Z]=1, E_Q[X]=E_P[ZX]; stochastic exponential, Novikov condition in words; Girsanov: under Q, W+θt is BM
  (check mean, variance, and a path functional by reweighting); market price of risk (μ−r)/σ moves GBM from
  real-world drift to r; importance sampling a deep OTM probability with variance reduction; numéraires and the
  T-forward measure (bond as numéraire with deterministic rates; price = P(0,T) E^T[payoff]).
- **M7 `m07_black_scholes`** — the canonical thread's home. No-arbitrage and FTAP on a one-period binomial
  model (replication, risk-neutral q, an arbitrage if q ∉ (0,1)); CRR tree and its convergence to BS
  (`pricing.crr_tree`, odd/even zig-zag, `crr_price`); continuous delta hedging (`pricing.delta_hedge`): error
  std ∝ 1/√n, mean independent of real drift μ; Feynman–Kac: PDE solution = conditional expectation; derive the
  BS PDE; Crank–Nicolson (`pricing.pde_price`) and its grid convergence; risk-neutral expectation by quadrature
  and by MC; put–call parity; completeness (one stock hedges one BM). **Final cell: the three routes agree with
  each other and with closed form to `canonical.TOL`.**
- **M8 `m08_monte_carlo`** — strong vs weak error; Euler vs Milstein on GBM driven by the same dW
  (`sde.coarsen`), estimate convergence orders by log-log fit (≈0.5 and ≈1.0 strong; ≈1 weak); MC standard
  error and the 1/√n law; antithetic variates; control variates (S_T as control for the call); Greeks: pathwise,
  likelihood ratio, bump with and without common random numbers vs `bs_greeks`; **capstone**: arithmetic Asian
  call with plain / antithetic / geometric control variate (`montecarlo.asian_call_mc`,
  `geometric_asian_call`), a table of price ± SE and variance-reduction factors, all consistent with each other
  within their standard errors; finish by pricing the canonical call by MC and showing the CI contains the
  three-route value.
