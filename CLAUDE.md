# Stochastic-Calc

Nick's stochastic processes / stochastic calculus course. Two halves:

- **The textbook** (repo root, `chapter-*/`, `textbook.pdf`): PDFs only, built from LaTeX source held with Muse.
  Do not edit PDFs here; quiz answers are held for grading and never committed.
- **The Python companion** (`python/`): stochastic calculus for finance, verified numerically. Worked alongside
  Nick's calculus learning, so Module 0 is a calculus refresher and every module lists the calculus it needs.

## Python companion

- Setup / test (from `python/`): `uv sync` then `uv run pytest -q`
- Reference-solution check: `$env:STOCHCALC_SOLUTIONS=1; uv run pytest -q tests/test_ex_*.py`
- After editing `notebooks/src/*.py`: `uv run python tools/build_notebooks.py` (tests fail if `.ipynb` is stale)

Invariants:
- `notebooks/src/mNN_*.py` (percent format) is the source of truth; `.ipynb` is generated. Every source has >= 15
  `assert`s and runs top to bottom in the test suite (`tests/test_notebooks.py`).
- Only numpy, scipy, matplotlib in notebooks and `stochcalc/`. Fixed seeds via `stochcalc.rng(seed)`.
- Monte Carlo asserts compare against theory within a stated number of standard errors (use `montecarlo.Estimate.contains`), never a bare tolerance that passes by luck.
- The canonical thread (`stochcalc/canonical.py`): one ATM call priced by hedging, PDE and expectation must agree
  with each other and Black-Scholes to 1e-4.
- `exercises/mNN.py` are Nick's stubs (raise NotImplementedError until he attempts them); tests skip them until then.
  `python/solutions/` holds reference answers and is gitignored, like the quiz answers.
- uv needs `link-mode = "copy"` (set in pyproject) because OneDrive refuses hardlinks.

<!-- roadmap-rule:start (managed by `roadmap agent-rule`) -->
## Roadmap (keep it current)

- `docs/roadmap/` is this project's roadmap and its single source of truth for planned, active and finished work (WebRoadmap format; view it with `roadmap serve`).
- **Every change must update the roadmap in the same commit:** set the entry's status when work starts or finishes (`roadmap set ID status=active|done`), add outcomes and numbers to its **Notes**, add entries for new work, ideas or findings (`roadmap add PHASE --title ...`), and fix links (`roadmap link A B`). Run `roadmap check` before committing.
- This applies to agents and subagents too: a brief or task that changes the project names the roadmap entry it updates.
<!-- roadmap-rule:end -->
