# %% [markdown]
# # Chapter 2 Project — Loan Book Risk Engine
#
# You've moved to the credit desk. The bank holds a book of **500 business loans**, and the risk committee
# meets on Friday with three questions: **how much do we expect to lose in a year, how bad can a bad year
# get, and what happens in a recession?**
#
# There's no loan-level data you're allowed to take home, so the book below is simulated, but with
# parameters in a realistic range (three rating grades, default rates of 0.5%–6%, 45% loss given default).
# Where a real-world check is possible, the project also tests the same models on SPY, using the market data
# from Chapter 1.
#
# You write the functions in `chapter02/lab.py`, one stage per lesson (9–20). This notebook runs them; a
# stage you haven't written is skipped. The last cell is the committee's **risk report**.
#
# ```
# uv run pytest tests/test_ch02.py -v
# ```

# %%
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm   # used only to SIMULATE the book; your lab builds its own tools

from common import load_lab, load_market, stage

lab = load_lab(2)
mkt = load_market()
g = np.random.default_rng(2026)

# ---- the loan book --------------------------------------------------------------------------
N = 500
grade = np.repeat(["A", "B", "C"], [200, 200, 100])
PD = np.select([grade == "A", grade == "B"], [0.005, 0.02], 0.06)      # 1-year default probability
EAD = g.lognormal(np.log(1_000_000) - 0.125, 0.5, N).round(-3)         # exposure at default, mean ~$1M
LGD = 0.45                                                             # loss given default
RHO = 0.15                                                             # how strongly loans share the economy


def simulate_years(years, rho=RHO, pd_mult=1.0):
    """Default indicators for many simulated years, shape (years, N).

    One-factor model: a loan defaults when Z_economy * sqrt(rho) + its own shock * sqrt(1 - rho) falls
    below a threshold set by its PD. rho = 0 makes loans independent.
    """
    thr = norm.ppf(np.minimum(PD * pd_mult, 0.99))
    Z = g.standard_normal((years, 1))
    eps = g.standard_normal((years, N))
    return np.sqrt(rho) * Z + np.sqrt(1 - rho) * eps < thr


D_corr = simulate_years(20_000)            # the book as it really behaves
D_ind = simulate_years(20_000, rho=0.0)    # the same book if loans were independent
loss_corr = D_corr @ (EAD * LGD)
loss_ind = D_ind @ (EAD * LGD)
print(f"{N} loans, total exposure ${EAD.sum() / 1e6:,.0f}M; average PD {PD.mean():.2%}")

# %% [markdown]
# ## Stage 1 — A discrete probability law (lesson 9)
#
# The number of defaults in a year is a discrete random variable. Twenty thousand simulated years give its
# probability law. Turn the samples into a PMF, and read off the odds of a quiet year.
#
# **Build:** `lab.empirical_pmf`, `lab.cdf_at`

# %%
with stage(1, "empirical_pmf, cdf_at"):
    k_corr = D_corr.sum(axis=1)
    vals, probs = lab.empirical_pmf(k_corr)
    print(f"   defaults per year ranged {vals.min()}..{vals.max()}; most likely {vals[np.argmax(probs)]}")
    print(f"   P(10 or fewer defaults) = {lab.cdf_at(vals, probs, 10):.3f}")
    print(f"   P(more than 20)         = {1 - lab.cdf_at(vals, probs, 20):.3f}")

# %% [markdown]
# ## Stage 2 — The binomial distribution (lesson 10)
#
# If every loan defaulted independently with the average PD, the default count would be
# Binomial(500, p̄). Compare that textbook law with the book as it really behaves.
#
# **Build:** `lab.binom_pmf`, `lab.binom_tail`

# %%
with stage(2, "binom_pmf, binom_tail"):
    pbar = PD.mean()
    k = np.arange(0, 41)
    b = lab.binom_pmf(N, pbar, k)
    print(f"   binomial mean {N * pbar:.1f}; P(K > 20): binomial {lab.binom_tail(N, pbar, 20):.4f}"
          f"   vs the real book {np.mean(D_corr.sum(axis=1) > 20):.4f}")
    fig, ax = plt.subplots(figsize=(6.5, 3))
    ax.bar(k, b, alpha=0.5, label=f"Binomial(500, {pbar:.3f})")
    vc, pc = np.unique(D_corr.sum(axis=1), return_counts=True)
    m = vc <= 40
    ax.plot(vc[m], pc[m] / pc.sum(), "k.-", lw=1, label="the real book (correlated)")
    ax.set_xlabel("defaults in a year"); ax.legend(); ax.set_title("Same average, very different tails")
    plt.show()

# %% [markdown]
# ## Stage 3 — The Poisson distribution (lesson 11)
#
# Rare events at a steady rate are Poisson, and Binomial(500, small p) is close to Poisson(500p). Then a
# real check: count SPY's big down days (worse than −2%) month by month. If they arrived at a steady rate,
# the variance of the monthly count would equal its mean.
#
# **Build:** `lab.poisson_pmf`, `lab.dispersion`

# %%
with stage(3, "poisson_pmf, dispersion"):
    lam = N * PD.mean()
    k = np.arange(0, 30)
    print(f"   Poisson({lam:.0f}) vs the independent book, P(K = {int(lam)}): "
          f"{lab.poisson_pmf(lam, int(lam)):.4f} vs {np.mean(D_ind.sum(axis=1) == int(lam)):.4f}")
    month = mkt.dates.astype("datetime64[M]")
    months, idx = np.unique(month, return_inverse=True)
    big = np.bincount(idx, weights=mkt.spy < -0.02)
    print(f"   SPY: {len(months)} months, {big.sum():.0f} big down days; mean {big.mean():.2f}/month")
    print(f"   dispersion (var/mean) of the monthly count = {lab.dispersion(big):.2f}   (Poisson: 1)")
    print(f"   dispersion of the book's yearly defaults   = {lab.dispersion(D_corr.sum(axis=1)):.2f}")

# %% [markdown]
# ## Stage 4 — The exponential distribution (lesson 12)
#
# If big down days came at a steady rate, the waits between them would be exponential and memoryless: having
# waited $s$ days wouldn't change the odds of waiting $t$ more. Fit the rate, then test the memory.
#
# **Build:** `lab.fit_rate`, `lab.conditional_survival`

# %%
with stage(4, "fit_rate, conditional_survival"):
    days = np.flatnonzero(mkt.spy < -0.02)
    waits = np.diff(days).astype(float)                  # trading days between big down days
    rate = lab.fit_rate(waits)
    print(f"   {len(waits)} waits; fitted rate {rate:.3f}/day (one every {1 / rate:.0f} trading days)")
    for s, t in [(5, 20), (60, 20)]:
        print(f"   P(W > {s}+{t} | W > {s}) = {lab.conditional_survival(waits, s, t):.3f}"
              f"   vs P(W > {t}) = {np.mean(waits > t):.3f}   (exponential: both {np.exp(-rate * t):.3f})")

# %% [markdown]
# ## Stage 5 — Expectation and variance (lesson 13)
#
# One loan's loss is $0$ or $\text{EAD} \times \text{LGD}$. Its expected loss is the number banks provision
# for. The bank also earns a 2% spread on each loan, so the loan's **net income** is a linear function of
# its loss. Is this loan worth making?
#
# **Build:** `lab.mean_var`, `lab.linear_moments`

# %%
with stage(5, "mean_var, linear_moments"):
    i = int(np.argmax(EAD * (grade == "C")))              # the biggest C-grade loan
    loss_i = EAD[i] * LGD
    m, v = lab.mean_var([0, loss_i], [1 - PD[i], PD[i]])
    inc_m, inc_v = lab.linear_moments(m, v, -1, 0.02 * EAD[i])
    print(f"   loan #{i} (grade C, ${EAD[i]:,.0f}): E[loss] ${m:,.0f}, SD ${np.sqrt(v):,.0f}")
    print(f"   net income = spread - loss: mean ${inc_m:,.0f}, SD ${np.sqrt(inc_v):,.0f}")
    EL = sum(lab.mean_var([0, EAD[j] * LGD], [1 - PD[j], PD[j]])[0] for j in range(N))
    print(f"   whole book: expected loss ${EL / 1e6:.2f}M   (simulated average {loss_corr.mean() / 1e6:.2f}M)")

# %% [markdown]
# ## Stage 6 — Covariance and sums (lesson 14)
#
# The book's loss is a sum of 500 loan losses. Its variance is every variance **plus every covariance**.
# Independent loans have none; real loans share the economy. Build both covariance matrices and compare.
#
# **Build:** `lab.var_of_sum`

# %%
with stage(6, "var_of_sum"):
    li = D_ind * (EAD * LGD)
    lc = D_corr * (EAD * LGD)
    sd_ind = np.sqrt(lab.var_of_sum(np.cov(li.T)))
    sd_corr = np.sqrt(lab.var_of_sum(np.cov(lc.T)))
    print(f"   SD of annual loss, independent loans: ${sd_ind / 1e6:.2f}M")
    print(f"   SD of annual loss, the real book:     ${sd_corr / 1e6:.2f}M   ({sd_corr / sd_ind:.1f}x)")
    print(f"   check, straight from the simulated totals: {loss_ind.std() / 1e6:.2f}M and {loss_corr.std() / 1e6:.2f}M")

# %% [markdown]
# ## Stage 7 — Joint distributions (lesson 15)
#
# Take two C-grade borrowers. The joint PMF of their default indicators holds everything: each one's own
# default rate (the marginals) and how they move together (the covariance).
#
# **Build:** `lab.marginals`, `lab.cov_from_joint`

# %%
with stage(7, "marginals, cov_from_joint"):
    c1, c2 = np.flatnonzero(grade == "C")[:2]
    a, b = D_corr[:, c1], D_corr[:, c2]
    joint = np.array([[np.mean(~a & ~b), np.mean(~a & b)], [np.mean(a & ~b), np.mean(a & b)]])
    px, py = lab.marginals(joint)
    print("   joint PMF (rows: #1 defaults 0/1, cols: #2):")
    print(f"      {joint[0, 0]:.4f}  {joint[0, 1]:.4f}\n      {joint[1, 0]:.4f}  {joint[1, 1]:.4f}")
    print(f"   marginal default rates: {px[1]:.4f}, {py[1]:.4f}   (PD {PD[c1]:.2f})")
    cv = lab.cov_from_joint(joint, [0, 1], [0, 1])
    print(f"   Cov = {cv:.5f}; P(both) = {joint[1, 1]:.4f} vs {px[1] * py[1]:.4f} if independent"
          f"  ({joint[1, 1] / (px[1] * py[1]):.1f}x)")

# %% [markdown]
# ## Stage 8 — Continuous densities (lesson 16)
#
# LGD isn't really fixed at 45%: recoveries vary. A standard choice is the density $f(x) = 6x(1-x)$ on
# $[0, 1]$. Then a real check of the most famous density in finance: are SPY's daily returns normal? Compare
# how often big moves happen with what the normal curve allows.
#
# **Build:** `lab.density_prob`, `lab.normal_tail`

# %%
with stage(8, "density_prob, normal_tail"):
    f = lambda x: 6 * x * (1 - x)
    print(f"   P(LGD > 70%) = {lab.density_prob(f, 0.7, 1.0):.4f};  "
          f"E[LGD] = {lab.density_prob(lambda x: x * f(x), 0, 1):.4f}")
    z = (mkt.spy - mkt.spy.mean()) / mkt.spy.std()
    print("   SPY moves beyond k standard deviations:")
    for k in (2, 3, 4, 5):
        act, nrm = np.mean(np.abs(z) > k), lab.normal_tail(k)
        print(f"     k={k}:  actual {act:.5f}   normal {nrm:.6f}   ({act / nrm:,.0f}x)")

# %% [markdown]
# ## Stage 9 — Pairwise versus mutual independence (lesson 17)
#
# A supplier (C) sells to two manufacturers (A, B) that compete for the same contract: exactly one of them
# wins it. Suppose C fails exactly when **one** of A and B fails. Each pair of the three looks independent;
# the three together are not. Your check should see through it. The real book fails both tests.
#
# **Build:** `lab.independence_checks`

# %%
with stage(9, "independence_checks"):
    p = np.zeros((2, 2, 2))
    for a_ in (0, 1):
        for b_ in (0, 1):
            p[a_, b_, a_ ^ b_] = 0.25
    print(f"   supplier example: (pairwise, mutual) = {lab.independence_checks(p)}")
    tri = D_corr[:, np.flatnonzero(grade == "C")[:3]]
    q = np.zeros((2, 2, 2))
    np.add.at(q, (tri[:, 0].astype(int), tri[:, 1].astype(int), tri[:, 2].astype(int)), 1 / len(tri))
    print(f"   three C loans in the real book (checked to 1e-9, so sampling noise alone fails it):"
          f" {lab.independence_checks(q)}")

# %% [markdown]
# ## Stage 10 — Two-stage models (lesson 18)
#
# First the economy is chosen: **boom** (80%) or **recession** (20%, every PD tripled). Then defaults
# happen. The default count is a mixture. Run it backwards: having seen $k$ defaults this year, how likely
# is it that we're in a recession?
#
# **Build:** `lab.mixture_pmf`, `lab.posterior_stage`  (uses your `binom_pmf` from stage 2)

# %%
with stage(10, "mixture_pmf, posterior_stage"):
    k = np.arange(0, 120)
    w = np.array([0.8, 0.2])
    pmfs = np.array([lab.binom_pmf(N, PD.mean(), k), lab.binom_pmf(N, 3 * PD.mean(), k)])
    mix = lab.mixture_pmf(w, pmfs)
    print(f"   mixture mean {np.dot(k, mix):.1f} defaults (boom {N * PD.mean():.0f}, recession {3 * N * PD.mean():.0f})")
    for obs in (12, 18, 22, 28):
        print(f"   saw {obs:2d} defaults -> P(recession) = {lab.posterior_stage(w, pmfs[:, obs])[1]:.3f}")
    fig, ax = plt.subplots(figsize=(6.5, 3))
    ax.plot(k, 0.8 * pmfs[0], label="boom part"); ax.plot(k, 0.2 * pmfs[1], label="recession part")
    ax.plot(k, mix, "k", lw=2, label="mixture")
    ax.set_xlabel("defaults"); ax.legend(); ax.set_title("A two-stage model is a weighted sum of laws")
    plt.show()

# %% [markdown]
# ## Stage 11 — Averages: LLN and CLT (lesson 19)
#
# The average loss over many years settles down (LLN), and a sum of many loan losses looks normal (CLT),
# which gives a quick 99% worst-year loss. Does the shortcut hold for independent loans? For the real book?
# And a market aside: how precisely do eleven years of data pin down SPY's average daily return?
#
# **Build:** `lab.standard_error`, `lab.clt_quantile`

# %%
with stage(11, "standard_error, clt_quantile"):
    mu1 = (PD * EAD * LGD).mean()
    var1 = (PD * (1 - PD) * (EAD * LGD) ** 2).mean()        # average loan's variance (loans differ; close enough)
    q_clt = lab.clt_quantile(mu1, var1, N, 0.99)
    print(f"   99% worst-year loss: CLT ${q_clt / 1e6:.2f}M | simulated independent ${np.quantile(loss_ind, 0.99) / 1e6:.2f}M"
          f" | simulated real book ${np.quantile(loss_corr, 0.99) / 1e6:.2f}M")
    print(f"   mean annual loss {loss_corr.mean() / 1e6:.3f}M +/- {lab.standard_error(loss_corr) / 1e6:.3f}M (SE over 20,000 years)")
    se = lab.standard_error(mkt.spy)
    print(f"   SPY mean daily return {mkt.spy.mean():.5f} +/- {se:.5f}: "
          f"annualised {252 * mkt.spy.mean():.1%} +/- {252 * se:.1%}")
    run = np.cumsum(loss_corr) / np.arange(1, len(loss_corr) + 1)
    fig, ax = plt.subplots(figsize=(6.5, 3))
    ax.plot(run / 1e6); ax.axhline((PD * EAD * LGD).sum() / 1e6, color="k", ls="--", label="expected loss")
    ax.set_xscale("log"); ax.set_xlabel("simulated years"); ax.set_ylabel("running average loss ($M)")
    ax.set_title("LLN: the average settles on the expected loss"); plt.show()

# %% [markdown]
# ## Stage 12 — Poisson thinning and synthesis (lesson 20)
#
# The bank's small-business arm gets **loan applications** at a Poisson rate of 600 a year. Each one becomes
# a loan that later defaults with probability 3%, and each default costs a random amount (mean $300k, SD
# $150k). Defaults are a thinned Poisson stream, and the total loss is a random sum. Total expectation and
# total variance give its moments with no simulation; then check against one.
#
# **Build:** `lab.compound_poisson_moments`

# %%
with stage(12, "compound_poisson_moments"):
    lam_app, p_def, m_cost, sd_cost = 600, 0.03, 300_000.0, 150_000.0
    E, V = lab.compound_poisson_moments(lam_app, p_def, m_cost, sd_cost**2)
    shape = (m_cost / sd_cost) ** 2
    nd = g.binomial(g.poisson(lam_app, 50_000), p_def)
    tot = np.array([g.gamma(shape, m_cost / shape, c).sum() for c in nd])
    print(f"   defaults per year: mean {nd.mean():.2f}, var {nd.var():.2f}  (thinned Poisson: both {lam_app * p_def:.0f})")
    print(f"   total loss: E ${E / 1e6:.2f}M (sim {tot.mean() / 1e6:.2f}M), SD ${np.sqrt(V) / 1e6:.2f}M (sim {tot.std() / 1e6:.2f}M)")

# %% [markdown]
# ## The risk report
#
# What the committee gets on Friday. Every number comes from your functions.

# %%
print("=" * 66)
print("  LOAN BOOK RISK REPORT   500 loans, ${:,.0f}M exposure".format(EAD.sum() / 1e6))
print("=" * 66)
with stage(5, "expected loss", quiet=True):
    EL = sum(lab.mean_var([0, EAD[j] * LGD], [1 - PD[j], PD[j]])[0] for j in range(N))
    print(f"  Expected annual loss ........................... ${EL / 1e6:6.2f}M")
with stage(6, "volatility", quiet=True):
    print(f"  Loss volatility (SD), real book ................ ${np.sqrt(lab.var_of_sum(np.cov(lc.T))) / 1e6:6.2f}M")
with stage(11, "tail", quiet=True):
    q_clt = lab.clt_quantile(mu1, var1, N, 0.99)
    print(f"  99% worst year, CLT shortcut ................... ${q_clt / 1e6:6.2f}M")
    print(f"  99% worst year, simulated real book ............ ${np.quantile(loss_corr, 0.99) / 1e6:6.2f}M")
with stage(2, "tail odds", quiet=True):
    print(f"  P(> 20 defaults): binomial says ................ {lab.binom_tail(N, PD.mean(), 20):7.2%}")
    print(f"  P(> 20 defaults): real book .................... {np.mean(D_corr.sum(axis=1) > 20):7.2%}")
with stage(10, "recession", quiet=True):
    k, w = np.arange(0, 120), np.array([0.8, 0.2])
    pmfs = np.array([lab.binom_pmf(N, PD.mean(), k), lab.binom_pmf(N, 3 * PD.mean(), k)])
    stress = simulate_years(20_000, pd_mult=3.0) @ (EAD * LGD)
    print(f"  Recession stress (PDs x3): expected loss ....... ${stress.mean() / 1e6:6.2f}M")
    print(f"  P(recession | 22 defaults seen) ................ {lab.posterior_stage(w, pmfs[:, 22])[1]:7.1%}")
print("=" * 66)

# %% [markdown]
# **Before you call it done**, write two sentences under this cell: which line of the report would worry the
# committee most, and which lesson's idea the CLT shortcut gets wrong for the real book.
