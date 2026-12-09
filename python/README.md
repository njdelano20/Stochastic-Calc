# Chapter projects

One Python project at the end of each textbook chapter. It takes everything the chapter teaches and applies it
to real financial data. You write the functions; the tests grade them; the notebook runs them and builds the
chapter's result.

| Chapter | Project | You build | Status |
|---|---|---|---|
| 1 Probability foundations | [Market Odds](chapter01/market_odds.ipynb): the real odds in the market, from 11 years of SPY, VIX and Dow 30 data | `chapter01/lab.py` (8 stages, 12 functions) | ready |
| 2 Random variables | [Loan Book Risk Engine](chapter02/loan_book.ipynb): expected loss, tail risk and a recession stress test for a 500-loan book, plus SPY reality checks | `chapter02/lab.py` (12 stages, 22 functions) | ready |
| 3 Markov chains | Market regimes as a Markov chain | — | after chapter 3 is written |

## Working a chapter

```powershell
cd "C:\Users\Nick Delano\OneDrive\Documents\Finance\Stochastic-Calc\python"
uv sync
uv run pytest tests/test_ch01.py -v          # grade a chapter
uv run pytest tests/test_ch01.py -k stage3   # grade one stage
```

Open `chapter01/market_odds.ipynb` (VS Code or Jupyter) to watch your functions run on the data. Stages you
haven't written are skipped. `SKIPPED` in pytest means not written yet; `FAILED` names the property that broke.
On Colab the notebook's first cell clones this repo. Reference solutions stay off GitHub, like the quiz answers.

## Data

`data/market_daily.csv`: daily total returns 2015-01-02 to 2025-12-31 for SPY and the 30 Dow stocks (today's
members, so survivorship bias applies), plus the VIX close. Derived from adjusted closes; load it with
`common.load_market()`.
