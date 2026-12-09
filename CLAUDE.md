# Stochastic-Calc

Nick's stochastic processes / stochastic calculus course. Two halves:

- **The textbook** (repo root, `chapter-*/`, `textbook.pdf`): PDFs only, built from LaTeX source held with Muse.
  Do not edit PDFs here; quiz answers are held for grading and never committed.
- **The chapter projects** (`python/`): one Python project at the end of each chapter that applies the chapter
  to real financial data. Nick works them on his second pass through the book.

## Python chapter projects

- One project per textbook chapter in `python/chapterNN/`: `<project>.py` (percent-format notebook source, the
  source of truth), generated `<project>.ipynb`, and `lab.py` (Nick's stubs: inputs/outputs only, no method hints,
  by his request; he is tested on applying the math in code).
- Setup / test (from `python/`): `uv sync` then `uv run pytest -q`. Reference check:
  `$env:STOCHCALC_SOLUTIONS=1; uv run pytest -q` (uses gitignored `python/solutions/chNN.py`).
- After editing a notebook source: `uv run python tools/build_notebooks.py` (a test fails if `.ipynb` is stale).

Invariants:
- Each stage = one lesson. Tests grade each stage alone (reference helpers, never the student's other functions),
  skip while a function raises NotImplementedError, and fail with a message naming the broken property, not the answer.
- The notebook must run top to bottom with blank stubs (stages skip via `common.stage`) and with solutions (no skips).
- Data: `python/data/market_daily.csv` from MarketDataLibrary (read-only) + the VIX Yahoo cache; derived returns
  only (public repo). numpy/scipy/matplotlib only.
- uv needs `link-mode = "copy"` (set in pyproject) because OneDrive refuses hardlinks.

## Roadmap (keep it current)

- `docs/roadmap/` is this project's roadmap and its single source of truth for planned, active and finished work (WebRoadmap format; view it with `roadmap serve`).
- **Every change must update the roadmap in the same commit:** set the entry's status when work starts or finishes (`roadmap set ID status=active|done`), add outcomes and numbers to its **Notes**, add entries for new work, ideas or findings (`roadmap add PHASE --title ...`), and fix links (`roadmap link A B`). Run `roadmap check` before committing.
- This applies to agents and subagents too: a brief or task that changes the project names the roadmap entry it updates.
<!-- roadmap-rule:end -->
