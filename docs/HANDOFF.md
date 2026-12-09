# Handoff — Stochastic-Calc

## Current state (2026-12-08)

- **Textbook** (PDFs, repo root): chapters 1–2 published; the LaTeX side (Muse) pushed a derivation rollout on
  2026-12-08 that rewrote README.md. Quizzes held for grading.
- **Chapter projects** (`python/`): replaces the M0–M8 stochastic-calculus companion (deleted 2026-12-08 at Nick's
  request; recoverable from commit cef67c2). Nick works one project per chapter on his second pass through the book.
  - **Chapter 1 — Market Odds** (`python/chapter01/`): built. 8 stages / 12 stubs in `lab.py` (inputs and outputs
    only, no hints: Nick asked for implicit prompts), 28 grader tests, notebook `market_odds.py` → `.ipynb`.
    Data `python/data/market_daily.csv` (SPY, VIX, Dow 30, 2015–2025). `uv run pytest -q`: 3 passed, 28 skipped
    (Nick's stubs); 31 pass with `STOCHCALC_SOLUTIONS=1`. Seven planted typical mistakes are all caught.

  - **Chapter 2 — Loan Book Risk Engine** (`python/chapter02/`): built 2026-12-08. 12 stages / 22 stubs (numpy,
    math, statistics only; a test rejects scipy imports), 30 grader tests, notebook `loan_book.py` → `.ipynb`.
    Simulated 500-loan book (one-factor model, rho 0.15) + SPY checks. 15 planted typical mistakes all caught.
    Whole suite: 6 passed / 57 skipped with stubs; 63 pass with solutions.

## Next steps

1. Nick works Chapter 1's lab; grade it (roadmap phase1/b): code and understanding, plus his two-sentence note
   under the odds sheet.
2. Grade Chapter 2's lab when Nick finishes it (phase1/f).
3. Chapter 3 — regimes as a Markov chain (phase1/d) after the textbook's chapter 3 exists.

## Open questions for Nick

- None open.
