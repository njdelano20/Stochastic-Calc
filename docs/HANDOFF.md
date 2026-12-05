# Handoff — Stochastic-Calc

## Current state (2026-12-05)

- **Textbook** (PDFs, repo root): chapters 1–2 published, quizzes held for grading. LaTeX source is with Muse.
- **Python companion** (`python/`): v1 complete. `stochcalc` library, 9 notebooks (M0 calculus refresher →
  M8 Monte Carlo capstone), 375 asserts, 41 exercise stubs with graders. `uv run pytest -q` from `python/`:
  25 passed, 87 skipped (the skips are Nick's unattempted exercises). All 87 pass against `python/solutions/`
  (gitignored). Every notebook also passes with three shifted seed offsets (no lucky Monte Carlo asserts).
- Canonical call (S0=K=100, r=5%, σ=20%, T=1): BS 10.45058; CRR N=4000 err −3e-5, Crank–Nicolson err −1.6e-5,
  quadrature err ~1e-15.

## Next steps

1. Nick works M0 alongside the calc refresher (`exercises/m00.py`, `uv run pytest tests/test_ex_m00.py -v`), then
   sends work for grading module by module (roadmap phase2/b).
2. Ideas (roadmap phase 2): a separate solved-exercises notebook per module; link textbook chapters 3+ to modules.

## Open questions for Nick

- Pace: one module per week alongside the calculus, or finish the calc refresher first?
- Does he want the reference solutions somewhere he can't see them by accident (they sit in `python/solutions/`
  on his OneDrive, gitignored)?
