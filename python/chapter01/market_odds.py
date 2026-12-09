# %% [markdown]
# # Chapter 1 Project — Market Odds
#
# You've just joined a trading desk. The head of the desk asks one question: **what are the actual odds in
# this market?** Not opinions, but frequencies. You have eleven years of daily data (2015–2025): SPY, the
# VIX, and the 30 Dow stocks.
#
# Every stage below uses one lesson of Chapter 1. You write the functions in `chapter01/lab.py`; this
# notebook runs them on the data. A stage you haven't written yet is skipped. When every stage runs, the
# last cell prints the desk's **odds sheet**, built entirely from your code.
#
# ```
# uv run pytest tests/test_ch01.py -v
# ```

# %%
import numpy as np
import matplotlib.pyplot as plt

from common import load_lab, load_market, stage

lab = load_lab(1)
mkt = load_market()
print(f"{len(mkt.dates)} trading days, {mkt.dates[0]} to {mkt.dates[-1]}; stocks: {' '.join(mkt.tickers)}")

# %% [markdown]
# ## Stage 1 — The event space (lesson 1)
#
# Each trading day is one outcome. An event is a set of days. Take $A$ = *SPY closed up* and $B$ = *AAPL
# closed up*, and build the events the desk will keep asking about.
#
# **Build:** `lab.events`

# %%
with stage(1, "events"):
    ev = lab.events(mkt.spy, mkt.stock("AAPL"))
    for name, mask in ev.items():
        print(f"   {name:<8} {mask.sum():5d} days")

# %% [markdown]
# ## Stage 2 — The measure (lesson 2)
#
# Frequency is the measure here: $P(A)$ = the share of days in $A$. Split two events into their four atoms
# and the whole of $\Omega$ is accounted for.
#
# **Build:** `lab.prob`, `lab.atoms`

# %%
with stage(2, "prob, atoms"):
    S, A = mkt.spy > 0, mkt.stock("AAPL") > 0
    t = lab.atoms(S, A)
    print(f"   P(SPY up) = {lab.prob(S):.3f}    P(AAPL up) = {lab.prob(A):.3f}")
    print("                AAPL up   AAPL not")
    print(f"   SPY up       {t[0, 0]:.3f}     {t[0, 1]:.3f}")
    print(f"   SPY not      {t[1, 0]:.3f}     {t[1, 1]:.3f}")
    print(f"   P(SPY up or AAPL up) = {1 - t[1, 1]:.3f}")

# %% [markdown]
# ## Stage 3 — Counting outcomes (lesson 3)
#
# A client wants five Dow stocks, picked at random. For each year, call a stock a **winner** if it beat SPY
# that year. What are the odds a random basket holds at least one winner? The formula is checked against
# 20,000 actual random baskets per year.
#
# **Build:** `lab.p_basket_has_winner`

# %%
def year_total(r):
    return np.prod(1 + r, axis=0) - 1


years = range(2015, 2026)
winners = {}
for y in years:
    d = mkt.year(y)
    winners[y] = year_total(mkt.R[d]) > year_total(mkt.spy[d])

g = np.random.default_rng(1)
with stage(3, "p_basket_has_winner"):
    print("   year  winners  formula  simulated")
    for y in years:
        w = int(winners[y].sum())
        picks = np.argsort(g.random((20_000, 30)), axis=1)[:, :5]
        sim = winners[y][picks].any(axis=1).mean()
        print(f"   {y}   {w:5d}    {lab.p_basket_has_winner(30, w, 5):.3f}    {sim:.3f}")

# %% [markdown]
# ## Stage 4 — Ordered versus unordered (lesson 4)
#
# The desk publishes a **top-3 podium** for the year (ordered) and also holds **3-stock baskets**
# (unordered). How many of each are possible, and what are the odds a random 5-stock basket contains
# the year's single best stock?
#
# **Build:** `lab.podiums`, `lab.baskets`

# %%
with stage(4, "podiums, baskets"):
    print(f"   possible podiums (top 3 of 30): {lab.podiums(30, 3):,}")
    print(f"   possible 3-stock baskets:       {lab.baskets(30, 3):,}")
    p_best = lab.baskets(29, 4) / lab.baskets(30, 5)
    print(f"   P(random 5-basket holds the year's best stock) = {p_best:.3f}")
    for y in (2020, 2023, 2025):
        d = mkt.year(y)
        tot = year_total(mkt.R[d])
        top = np.argsort(tot)[::-1][:3]
        print(f"   {y} podium: " + ", ".join(f"{mkt.tickers[i]} {tot[i]:+.0%}" for i in top))

# %% [markdown]
# ## Stage 5 — Sequential sampling (lesson 5)
#
# Picks happen one at a time, and each pick shrinks the pool. Then the real-data version of the same idea:
# conditioning shrinks the sample to the days you're told about. "Given" and "and" are different numbers.
#
# **Build:** `lab.cond_prob`, `lab.two_picks`

# %%
with stage(5, "two_picks, cond_prob"):
    w = int(winners[2025].sum())
    p1, p2, both = lab.two_picks(30, w)
    print(f"   2025 ({w} winners of 30): P(1st wins) = {p1:.3f}, P(2nd wins | 1st won) = {p2:.3f}, both = {both:.3f}")
    S, A = mkt.spy > 0, mkt.stock("AAPL") > 0
    print(f"   P(AAPL up | SPY up) = {lab.cond_prob(A, S):.3f}")
    print(f"   P(SPY up | AAPL up) = {lab.cond_prob(S, A):.3f}")
    print(f"   P(AAPL up and SPY up) = {lab.prob(A & S):.3f}")

# %% [markdown]
# ## Stage 6 — Partitions and total probability (lesson 6)
#
# Split the days into three **volatility regimes** by the VIX: calm (< 15), normal (15–25), stressed
# (≥ 25). Every day is in exactly one regime: a partition. What are the odds SPY rises **tomorrow**, in each
# regime and overall?
#
# **Build:** `lab.regimes`, `lab.total_probability`

# %%
with stage(6, "regimes, total_probability"):
    reg = lab.regimes(mkt.vix[:-1], [15, 25])          # today's regime
    up_next = mkt.spy[1:] > 0                           # tomorrow's move
    names = ["calm", "normal", "stressed"]
    p_parts = np.array([np.mean(reg == i) for i in range(3)])
    p_given = np.array([up_next[reg == i].mean() for i in range(3)])
    for i in range(3):
        print(f"   {names[i]:<9} {p_parts[i]:6.1%} of days   P(up tomorrow | {names[i]}) = {p_given[i]:.3f}")
    print(f"   total probability: {lab.total_probability(p_given, p_parts):.3f}"
          f"   (counted directly: {up_next.mean():.3f};  plain average of the three: {p_given.mean():.3f})")

    fig, ax = plt.subplots(figsize=(6, 3))
    ax.bar(names, p_given, width=0.5 * p_parts / p_parts.max() + 0.2, color=["C2", "C0", "C3"])
    ax.axhline(up_next.mean(), color="k", ls="--", lw=1, label="overall")
    ax.set_ylim(0.4, 0.65); ax.set_ylabel("P(SPY up tomorrow)"); ax.legend()
    ax.set_title("Odds by regime (bar width ~ share of days)")
    plt.show()

# %% [markdown]
# ## Stage 7 — Bayes' rule (lesson 7)
#
# A trader swears by a crash warning: **the VIX jumps more than 15% in a day**. The event that matters is
# **SPY falls more than 2% the next day**. You know how often big drops happen, and how often the warning
# fires before a drop and before a normal day. Run Bayes. How much is the warning worth?
#
# **Build:** `lab.bayes`

# %%
with stage(7, "bayes"):
    drop = np.r_[mkt.spy[1:] < -0.02, False]
    jump = np.r_[False, mkt.vix[1:] / mkt.vix[:-1] > 1.15]
    prior = drop.mean()
    hit, false_alarm = jump[drop].mean(), jump[~drop].mean()
    post = lab.bayes(prior, hit, false_alarm)
    print(f"   base rate P(big drop) = {prior:.3f}")
    print(f"   P(warning | drop) = {hit:.3f}   P(warning | no drop) = {false_alarm:.3f}")
    print(f"   P(drop | warning) = {post:.3f}  ({post / prior:.1f}x the base rate; still {1 - post:.0%} false alarms)")

# %% [markdown]
# ## Stage 8 — Independence and mutual exclusivity (lesson 8)
#
# Independence means $P(A \cap B) = P(A)P(B)$. The **gap** between the two sides measures how far the
# market is from it. Check three pairs: two tech stocks, *up* vs *down* on the same day, and a big down
# day vs the day after.
#
# **Build:** `lab.independence_gap`

# %%
with stage(8, "independence_gap"):
    a, m = mkt.stock("AAPL") > 0, mkt.stock("MSFT") > 0
    up, down = mkt.spy > 0, mkt.spy < 0
    bd = mkt.spy < -0.02
    pairs = {
        "AAPL up / MSFT up": (a, m),
        "SPY up / SPY down (same day)": (up, down),
        "big drop today / big drop tomorrow": (bd[:-1], bd[1:]),
    }
    for name, (x, y) in pairs.items():
        gap = lab.independence_gap(x, y)
        print(f"   {name:<36} gap {gap:+.4f}   P(A and B) / (P(A)P(B)) = {np.mean(x & y) / (x.mean() * y.mean()):.2f}")

# %% [markdown]
# ## The odds sheet
#
# Everything above, condensed into what the desk asked for. Every number comes from your functions.

# %%
print("=" * 64)
print("  MARKET ODDS, 2015-2025  (SPY, VIX, Dow 30; daily)")
print("=" * 64)
with stage(2, "base rates", quiet=True):
    print(f"  SPY up on a given day ................ {lab.prob(mkt.spy > 0):6.1%}")
    print(f"  SPY down more than 2% ................ {lab.prob(mkt.spy < -0.02):6.1%}")
with stage(3, "picking", quiet=True):
    w = int(winners[2025].sum())
    print(f"  5 random Dow names hold a 2025 winner . {lab.p_basket_has_winner(30, w, 5):6.1%}")
with stage(6, "regimes", quiet=True):
    reg = lab.regimes(mkt.vix[:-1], [15, 25])
    print(f"  SPY up tomorrow | VIX calm ........... {(mkt.spy[1:] > 0)[reg == 0].mean():6.1%}")
    print(f"  SPY up tomorrow | VIX stressed ....... {(mkt.spy[1:] > 0)[reg == 2].mean():6.1%}")
with stage(7, "warning", quiet=True):
    print(f"  big drop tomorrow | VIX jumped 15% ... {lab.bayes(prior, hit, false_alarm):6.1%}")
with stage(8, "clustering", quiet=True):
    x, y = bd[:-1], bd[1:]
    print(f"  big drops cluster: P(both) / P*P ..... {np.mean(x & y) / (x.mean() * y.mean()):6.1f}x"
          f"   (gap {lab.independence_gap(x, y):+.4f})")
print("=" * 64)

# %% [markdown]
# **Before you call it done**, write two sentences in your own words under this cell: which number on the
# sheet surprised you most, and which lesson explains why.
