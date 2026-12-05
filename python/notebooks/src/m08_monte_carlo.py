# %% [markdown]
# # Module 8 — Monte Carlo, Done Honestly
#
# **Read alongside:** textbook lessons 13 (expectation and variance), 14 (covariance and sums: why control
# variates work) and 19 (LLN and CLT: why a sample mean converges, and how fast). **Calculus needed:** M0 §1
# (derivatives: Greeks and orders of convergence), §1's "order 2" remark (log-log slopes), §4 (Taylor: where
# Milstein's extra term comes from).
#
# **What this module is for.** Monte Carlo prices anything you can simulate, but every number it produces is a
# sample mean, so it comes with an error bar. This module is about knowing exactly how big that error bar is
# and making it smaller. Two kinds of error appear: **discretisation** error (you stepped through time in chunks
# of $dt$) and **statistical** error (you used $n$ paths, not infinitely many). We measure both, shrink the
# second with variance reduction, compute Greeks by simulation, and finish with an Asian option — a payoff with
# no Black–Scholes formula — priced four ways that agree within their standard errors.
#
# | Idea | Plain meaning | Rate |
# |---|---|---|
# | standard error | std of the payoffs ÷ $\sqrt n$ | $1/\sqrt n$ |
# | strong error | how far a simulated *path* ends from the true path | Euler $dt^{1/2}$, Milstein $dt^{1}$ |
# | weak error | how far a simulated *average* is from the true average | Euler $dt^{1}$ |
# | antithetic variates | pair each $Z$ with $-Z$ | cuts variance if payoff is monotone |
# | control variate | subtract something correlated whose mean you know | variance × $(1 - \rho^2)$ |
# | pathwise / likelihood ratio | differentiate the payoff / the density | Greeks without bumping |
# | common random numbers | bump the input, keep the same draws | bump Greeks that actually work |
#
# Every `assert` below is a claim. If the notebook runs to the end, every claim held.

# %%
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

from stochcalc import rng, canonical, pricing, sde
from stochcalc import montecarlo as mc

g = rng(8)

S0, K, r, sigma, T = canonical.S0, canonical.K, canonical.r, canonical.sigma, canonical.T
BS = canonical.closed_form()
disc = np.exp(-r * T)


def call_samples(n, Z=None):
    """Discounted payoffs of the canonical call under Q, plus the S_T they came from."""
    Z = g.standard_normal(n) if Z is None else Z
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
    return disc * np.maximum(ST - K, 0.0), ST

# %% [markdown]
# ## 1. The standard error and the $1/\sqrt n$ law
#
# A Monte Carlo price is $\bar Y = \frac1n\sum Y_i$. By lesson 13, $\mathrm{Var}(\bar Y) = \mathrm{Var}(Y)/n$, so its
# **standard error** is $s/\sqrt n$ with $s$ the sample std. By the CLT (lesson 19), $\bar Y$ is about normal, so
# $\bar Y \pm 1.96\,\text{SE}$ covers the truth 95% of the time. Two consequences:
#
# * **100 times the paths buys one more correct digit.** That is slow — hence variance reduction.
# * A Monte Carlo assert must allow a few standard errors. This course always uses 4 (`Estimate.contains`):
#   a correct claim fails only once in about 15,000 runs.

# %%
ns = np.array([1_000, 10_000, 100_000, 1_000_000])
ests = [mc.estimate(call_samples(n)[0]) for n in ns]
for n, e in zip(ns, ests):
    print(f"n = {n:>9,}: {e}")
ses = np.array([e.stderr for e in ests])
assert all(e.contains(BS) for e in ests)
slope = np.polyfit(np.log(ns), np.log(ses), 1)[0]
assert abs(slope + 0.5) < 0.05                               # SE ∝ n^(-1/2)

# coverage: repeat a 2,000-path experiment 400 times; the 95% interval should catch BS about 95% of the time
reps, n_small = 400, 2_000
Y = disc * np.maximum(S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T)
                                  * g.standard_normal((reps, n_small))) - K, 0)
means, se_small = Y.mean(axis=1), Y.std(axis=1, ddof=1) / np.sqrt(n_small)
covered = np.abs(means - BS) <= 1.96 * se_small
print(f"95% intervals that contain the true price: {covered.mean():.3f}")
assert mc.estimate(covered).contains(0.95)                   # the coverage is itself an estimate

fig, ax = plt.subplots(figsize=(5.5, 3.2))
ax.loglog(ns, ses, "o-", label="standard error")
ax.loglog(ns, ses[0] * np.sqrt(ns[0] / ns), "k--", lw=0.8, label=r"$1/\sqrt{n}$")
ax.set_xlabel("paths n"); ax.legend(); ax.set_title("Monte Carlo error: 100× the paths, 10× smaller")
plt.show()

# %% [markdown]
# ## 2. Strong error: Euler vs Milstein on the same Brownian path
#
# Simulate GBM $dS = \mu S\,dt + \sigma S\,dW$, whose exact solution we know (M4):
# $S_T = S_0 e^{(\mu-\sigma^2/2)T + \sigma W_T}$.
#
# * **Euler–Maruyama:** $S_{k+1} = S_k + \mu S_k\,dt + \sigma S_k\,\Delta W$.
# * **Milstein** adds the next Ito–Taylor term, $\tfrac12\sigma(x)\sigma'(x)\big((\Delta W)^2 - dt\big)$. For GBM
#   $\sigma(x) = \sigma x$, so the term is $\tfrac12\sigma^2 S_k\big((\Delta W)^2 - dt\big)$. It is exactly the
#   piece that M3's "$dW^2 = dt$" throws away *on average* but not *path by path*.
#
# The **strong error** $E|S_T - S_T^{\text{scheme}}|$ compares the scheme with the exact solution **driven by the
# same Brownian path**. So: draw one fine set of increments $\Delta W$, and build every coarser grid by adding up
# neighbouring increments (`sde.coarsen`). Fit $\log(\text{error})$ against $\log(dt)$: the slope is the order.
# (Same log-log trick as M0 §1.)

# %%
mu_s, sig_s = 0.05, 0.5                       # a big volatility makes the dW-terms dominate the error
n_fine, n_p = 2**10, 2_000
dW_fine = g.standard_normal((n_p, n_fine)) * np.sqrt(T / n_fine)
exact_T = sde.gbm_exact(1.0, mu_s, sig_s, T, dW_fine.sum(axis=1))
drift = lambda t, x: mu_s * x
vol = lambda t, x: sig_s * x
dvol = lambda t, x: sig_s + 0 * x

dts, strong_e, strong_m = [], [], []
for factor in [4, 8, 16, 32, 64, 128]:
    dW = sde.coarsen(dW_fine, factor)
    n_steps = n_fine // factor
    _, Xe = sde.euler_maruyama(drift, vol, 1.0, T, n_steps, dW=dW)
    _, Xm = sde.milstein(drift, vol, dvol, 1.0, T, n_steps, dW=dW)
    dts.append(T / n_steps)
    strong_e.append(np.mean(np.abs(Xe[:, -1] - exact_T)))
    strong_m.append(np.mean(np.abs(Xm[:, -1] - exact_T)))
dts = np.array(dts)
order_e = np.polyfit(np.log(dts), np.log(strong_e), 1)[0]
order_m = np.polyfit(np.log(dts), np.log(strong_m), 1)[0]
print(f"strong order: Euler {order_e:.3f} (theory 0.5), Milstein {order_m:.3f} (theory 1.0)")
assert abs(order_e - 0.5) < 0.15
assert abs(order_m - 1.0) < 0.15
assert all(m < e for m, e in zip(strong_m, strong_e))          # Milstein is closer on every grid

fig, ax = plt.subplots(figsize=(5.5, 3.3))
ax.loglog(dts, strong_e, "o-", label=f"Euler (slope {order_e:.2f})")
ax.loglog(dts, strong_m, "s-", label=f"Milstein (slope {order_m:.2f})")
ax.set_xlabel("dt"); ax.set_ylabel(r"E|S_T - scheme|"); ax.legend(); ax.set_title("Strong error on GBM")
plt.show()

# %% [markdown]
# ## 3. Weak error: getting the average right
#
# For pricing we only need $E[f(S_T)]$ to be right, not every path. That is the **weak error**
# $|E f(S_T) - E f(S^{\text{scheme}}_T)|$, and for Euler it has order 1 — better than its strong order ½.
#
# For GBM the Euler average can be worked out exactly. **Derivation:**
#
# (1) $S_{k+1} = S_k(1 + \mu\,dt + \sigma\Delta W_k)$, and $\Delta W_k$ is independent of $S_k$ with mean 0.
#
# (2) Take expectations: $E[S_{k+1}] = E[S_k](1 + \mu\,dt)$.
#
# (3) Repeat $N$ times: $E[S_N] = S_0(1 + \mu\,dt)^N$, versus the truth $S_0 e^{\mu T}$.
#
# (4) The same with squares, using $E[\Delta W^2] = dt$: $E[S_N^2] = S_0^2\big((1+\mu dt)^2 + \sigma^2 dt\big)^N$,
# versus $S_0^2 e^{(2\mu + \sigma^2)T}$.
#
# Check (3) by simulation on a coarse grid, then read the weak order off the exact formulas.

# %%
N_c = 4
_, Xe4 = sde.euler_maruyama(drift, vol, 1.0, T, N_c, n_paths=400_000, rng=g)
assert mc.estimate(Xe4[:, -1]).contains((1 + mu_s * T / N_c) ** N_c)          # step (3) by simulation
assert mc.estimate(Xe4[:, -1] ** 2).contains(((1 + mu_s * T / N_c) ** 2 + sig_s**2 * T / N_c) ** N_c)  # (4)

Ns = 2 ** np.arange(2, 11)
weak1 = np.abs(np.exp(mu_s * T) - (1 + mu_s * T / Ns) ** Ns)
weak2 = np.abs(np.exp((2 * mu_s + sig_s**2) * T) - ((1 + mu_s * T / Ns) ** 2 + sig_s**2 * T / Ns) ** Ns)
w1 = np.polyfit(np.log(T / Ns), np.log(weak1), 1)[0]
w2 = np.polyfit(np.log(T / Ns), np.log(weak2), 1)[0]
print(f"weak order of Euler: mean {w1:.3f}, second moment {w2:.3f}  (theory 1)")
assert abs(w1 - 1) < 0.05 and abs(w2 - 1) < 0.05

# %% [markdown]
# ## 4. Antithetic variates
#
# If $Z \sim N(0,1)$ then so is $-Z$. Pair them: $\tfrac12\big(f(Z) + f(-Z)\big)$ has the same mean, and when $f$ is
# monotone (a call is: higher $Z$, higher payoff) the two halves are negatively correlated, so
# $$ \mathrm{Var}\Big(\tfrac{f(Z)+f(-Z)}{2}\Big) = \tfrac12\mathrm{Var} f(Z)\,(1 + \rho) < \tfrac12\mathrm{Var} f(Z). $$
# A fair comparison counts cost: a pair costs two payoff evaluations, so the **variance-reduction factor per
# evaluation** is $\mathrm{Var} f(Z) \,/\, \big(2\,\mathrm{Var}(\text{pair})\big) = 1/(1+\rho)$.

# %%
n = 200_000
Z = g.standard_normal(n)
y_plus, _ = call_samples(n, Z)
y_minus, _ = call_samples(n, -Z)
anti = mc.antithetic(y_plus, y_minus)
rho = np.corrcoef(y_plus, y_minus)[0, 1]
vrf_anti = y_plus.var(ddof=1) / (2 * (0.5 * (y_plus + y_minus)).var(ddof=1))
print(f"antithetic: {anti}, corr(f(Z), f(-Z)) = {rho:.3f}, VRF per evaluation = {vrf_anti:.2f}")
assert anti.contains(BS)
assert rho < 0
vp, vm = y_plus.var(ddof=1), y_minus.var(ddof=1)
cov_pm = np.cov(y_plus, y_minus)[0, 1]
assert abs((0.5 * (y_plus + y_minus)).var(ddof=1) - 0.25 * (vp + vm + 2 * cov_pm)) < 1e-9 * vp  # lesson 14
assert vrf_anti > 1.5                                         # here rho = -0.5, so the factor is about 2

# %% [markdown]
# ## 5. Control variates
#
# Find something $X$ that moves with the payoff $Y$ and whose mean you know exactly. For the call, $X = S_T$
# with $E_Q[S_T] = S_0 e^{rT}$. Estimate $E[Y]$ by the average of $Y - b(X - E[X])$: still unbiased for any $b$
# (the extra term has mean zero). Its variance is (lesson 14)
# $$ \mathrm{Var}(Y) - 2b\,\mathrm{Cov}(Y,X) + b^2\mathrm{Var}(X), $$
# a parabola in $b$; setting its derivative to zero (M0 §1) gives $b^* = \mathrm{Cov}(Y,X)/\mathrm{Var}(X)$ and the
# minimum $\mathrm{Var}(Y)(1 - \rho^2)$. A control with correlation 0.9 cuts the variance by $1/(1-0.81) \approx 5$.

# %%
y, ST = call_samples(200_000)
cv, b = mc.control_variate(y, ST, S0 * np.exp(r * T))
plain = mc.estimate(y)
rho_cv = np.corrcoef(y, ST)[0, 1]
vrf_cv = (plain.stderr / cv.stderr) ** 2
print(f"plain {plain}\ncontrol {cv}   b = {b:.4f}, rho = {rho_cv:.3f}, VRF = {vrf_cv:.2f}")
assert plain.contains(BS) and cv.contains(BS)
assert abs(vrf_cv - 1 / (1 - rho_cv**2)) < 1e-6 * vrf_cv    # VRF = 1/(1 - rho²) exactly, in-sample
for b_other in [0.5 * b, 1.5 * b]:                            # b* really is the bottom of the parabola
    assert np.var(y - b_other * ST) > np.var(y - b * ST)

# %% [markdown]
# ## 6. Greeks by simulation
#
# Delta $= \partial C/\partial S_0$. Three ways to get it from paths, compared with `pricing.bs_greeks`:
#
# * **Pathwise:** differentiate inside the average. $S_T$ is proportional to $S_0$, so $\partial S_T/\partial S_0 = S_T/S_0$
#   and the payoff's derivative is $\mathbf 1\{S_T > K\}\,S_T/S_0$ (chain rule, M0 §2).
# * **Likelihood ratio:** leave the payoff alone and differentiate the *density* of $S_T$; this gives
#   payoff $\times\, Z/(S_0\sigma\sqrt T)$. Works for jumpy payoffs too, but noisier.
# * **Bump:** $(C(S_0+h) - C(S_0-h))/2h$ (M0 §1). With **common random numbers** (the same $Z$ for both runs) the
#   noise cancels; with fresh draws for each, the noise is divided by $2h$ and swamps everything.

# %%
greeks = pricing.bs_greeks(S0, K, r, sigma, T)
n = 200_000
pw = mc.delta_pathwise(S0, K, r, sigma, T, n, g)
lr = mc.delta_likelihood_ratio(S0, K, r, sigma, T, n, g)
crn = mc.delta_bump(S0, K, r, sigma, T, n, g, h=0.01, common=True)
fresh = mc.delta_bump(S0, K, r, sigma, T, n, g, h=0.01, common=False)
print(f"BS delta {greeks['delta']:.5f}")
for name, e in [("pathwise", pw), ("likelihood ratio", lr), ("bump, CRN", crn), ("bump, fresh draws", fresh)]:
    print(f"{name:>18}: {e}")
    assert e.contains(greeks["delta"])
assert lr.stderr > 1.5 * pw.stderr                           # LR is unbiased but noisier here
assert fresh.stderr > 100 * crn.stderr                       # without CRN the bump is useless
assert abs(crn.stderr - pw.stderr) < 0.05 * pw.stderr        # with CRN and small h it IS the pathwise estimator

# pathwise vega: dS_T/dsigma = S_T (sqrt(T) Z - sigma T)
Zv = g.standard_normal(n)
STv = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Zv)
vega = mc.estimate(disc * (STv > K) * STv * (np.sqrt(T) * Zv - sigma * T))
print(f"pathwise vega {vega}   BS vega {greeks['vega']:.5f}")
assert vega.contains(greeks["vega"])

# %% [markdown]
# ## 7. Capstone: an arithmetic Asian call
#
# Pays $\big(\bar S - K\big)^+$ with $\bar S$ the average of 12 monthly fixings. The arithmetic average of
# lognormals is not lognormal, so there is **no closed form** — Monte Carlo is the method. Its cousin on the
# **geometric** average does have one (`montecarlo.geometric_asian_call`: a log of a geometric average is a sum
# of normals), and the two payoffs move almost in lockstep — an excellent control variate.
#
# Price it plainly, with antithetics, and with the geometric control (`montecarlo.asian_call_mc`), then check that
# every pair of estimates agrees within $4\sqrt{\text{SE}_1^2 + \text{SE}_2^2}$ (independent runs).

# %%
n_fix, n_asian = 12, 100_000
geo_exact = mc.geometric_asian_call(S0, K, r, sigma, T, n_fix)
fix = mc.gbm_fixings(S0, r, sigma, T, n_fix, n_asian, g)
geo_mc = mc.estimate(disc * np.maximum(np.exp(np.log(fix).mean(axis=1)) - K, 0))
assert geo_mc.contains(geo_exact)                             # the control's "known mean" is right

asian = {m: mc.asian_call_mc(S0, K, r, sigma, T, n_fix, n_asian, g, method=m)
         for m in ["plain", "antithetic", "control"]}
base = asian["plain"].stderr ** 2
cost = {"plain": 1, "antithetic": 2, "control": 1}           # payoff evaluations per sample
print(f"{'method':>11} | {'price':>8} | {'SE':>7} | VRF per sample | VRF per evaluation")
for m, e in asian.items():
    vrf = base / e.stderr**2
    print(f"{m:>11} | {e.mean:8.4f} | {e.stderr:7.5f} | {vrf:14.1f} | {vrf / cost[m]:10.1f}")
names = list(asian)
for i in range(3):
    for j in range(i + 1, 3):
        a, c = asian[names[i]], asian[names[j]]
        assert abs(a.mean - c.mean) < 4 * np.hypot(a.stderr, c.stderr), (names[i], names[j])
assert base / asian["control"].stderr ** 2 > 100             # the geometric control is worth > 100× the paths
assert base / asian["antithetic"].stderr ** 2 > 2
assert asian["control"].mean < BS                            # averaging calms the price: Asian < European
assert asian["control"].mean > geo_exact                     # arithmetic mean ≥ geometric mean (AM-GM)

fig, ax = plt.subplots(figsize=(6, 3.2))
for k_, (m, e) in enumerate(asian.items()):
    ax.errorbar(k_, e.mean, yerr=4 * e.stderr, fmt="o", capsize=6)
ax.set_xticks(range(3), list(asian)); ax.set_ylabel("price ± 4 SE")
ax.set_title("Arithmetic Asian call: three estimators, one answer")
plt.show()

# %% [markdown]
# ## Solved exercises
#
# **Exercise 1.** How many paths does a plain Monte Carlo price of the canonical call need for a standard error
# of 0.02?
#
# *Solution.* SE $= s/\sqrt n$, so $n = (s/0.02)^2$. Estimate $s$ with a small pilot run, compute $n$, run it.

# %%
pilot = call_samples(10_000)[0]
s_hat = pilot.std(ddof=1)
n_need = int(np.ceil((s_hat / 0.02) ** 2))
final = mc.estimate(call_samples(n_need)[0])
print(f"pilot std {s_hat:.3f} -> n = {n_need:,} -> {final}")
assert 0.018 < final.stderr < 0.022                          # hits the target (pilot std itself is ~2% noisy)
assert final.contains(BS)

# %% [markdown]
# **Exercise 2.** A digital call pays 1 if $S_T > K$; price $e^{-rT}N(d_2)$, delta $e^{-rT}\varphi(d_2)/(S_0\sigma\sqrt T)$.
# Estimate the delta pathwise and by likelihood ratio.
#
# *Solution.* The digital payoff is flat except at $K$, where it jumps: its derivative is 0 on every path, so
# the pathwise estimate is exactly 0 — wrong. The likelihood-ratio method never differentiates the payoff, so it
# still works.

# %%
d2 = (np.log(S0 / K) + (r - 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
dig_delta = disc * norm.pdf(d2) / (S0 * sigma * np.sqrt(T))
Zd = g.standard_normal(200_000)
STd = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Zd)
pathwise_digital = np.zeros_like(STd)                         # d/dS0 of 1{S_T > K} is 0 wherever it exists
lr_digital = mc.estimate(disc * (STd > K) * Zd / (S0 * sigma * np.sqrt(T)))
print(f"digital delta: exact {dig_delta:.5f}, likelihood ratio {lr_digital}, pathwise {pathwise_digital.mean()}")
assert lr_digital.contains(dig_delta)
assert abs(pathwise_digital.mean() - dig_delta) > 0.01        # pathwise misses completely

# %% [markdown]
# **Exercise 3.** For an SDE with *constant* volatility, like Ornstein–Uhlenbeck $dX = \theta(m - X)dt + s\,dW$,
# show that Euler already has strong order 1.
#
# *Solution.* Milstein's extra term is $\tfrac12 \sigma\sigma'(\dots)$ and $\sigma' = 0$, so Milstein **is** Euler,
# and inherits its order 1. Check that the two schemes give identical paths, then measure the order against a
# very fine Euler solution on the same Brownian path (the reference).

# %%
th, m_, s_ = 2.0, 1.0, 0.5
ou_mu = lambda t, x: th * (m_ - x)
ou_s = lambda t, x: s_ + 0 * x
ou_ds = lambda t, x: 0 * x
dW_ou = g.standard_normal((2_000, 2**12)) * np.sqrt(T / 2**12)
_, ref = sde.euler_maruyama(ou_mu, ou_s, 0.0, T, 2**12, dW=dW_ou)
dts_ou, err_ou = [], []
for factor in [16, 32, 64, 128, 256]:
    dWc = sde.coarsen(dW_ou, factor)
    _, Xe_ou = sde.euler_maruyama(ou_mu, ou_s, 0.0, T, 2**12 // factor, dW=dWc)
    _, Xm_ou = sde.milstein(ou_mu, ou_s, ou_ds, 0.0, T, 2**12 // factor, dW=dWc)
    assert np.array_equal(Xe_ou, Xm_ou)                       # Milstein = Euler when sigma' = 0
    dts_ou.append(factor * T / 2**12)
    err_ou.append(np.mean(np.abs(Xe_ou[:, -1] - ref[:, -1])))
order_ou = np.polyfit(np.log(dts_ou), np.log(err_ou), 1)[0]
print(f"strong order of Euler on OU: {order_ou:.3f}")
assert abs(order_ou - 1.0) < 0.15

# %% [markdown]
# ## Canonical thread
#
# Module 7 priced the one-year ATM call three ways (hedging, PDE, expectation) and found them equal to 1e-4.
# Monte Carlo is a fourth, independent check — but a statistical one: it cannot hit 1e-4, it can only say "the
# true value is inside my interval". With a million paths and $S_T$ as control variate, the interval must
# contain all three routes.

# %%
y_c, ST_c = call_samples(1_000_000)
mc_canon, _ = mc.control_variate(y_c, ST_c, S0 * np.exp(r * T))
routes = canonical.all_routes()
lo95, hi95 = mc_canon.ci()
print(f"Monte Carlo: {mc_canon}   95% CI [{lo95:.4f}, {hi95:.4f}]")
for name, v in routes.items():
    print(f"{name:>12}: {v:.6f}")
    assert mc_canon.contains(v)

# %% [markdown]
# ## Summary
#
# * Every MC number is a mean ± a standard error $s/\sqrt n$; 100× the paths buys one digit.
# * Discretisation error has two flavours: **strong** (paths; Euler ½, Milstein 1) and **weak** (averages; Euler 1).
#   Measure orders with a log-log fit on grids driven by the same Brownian path.
# * Antithetics help monotone payoffs by a factor $1/(1+\rho)$; a control variate cuts variance by $1/(1-\rho^2)$,
#   which for the Asian call with a geometric control is over 100×.
# * Greeks: pathwise is sharp for smooth payoffs, likelihood ratio handles jumps, bumping needs common random numbers.
# * The canonical call's Monte Carlo interval contains the hedging, PDE and expectation values of Module 7.
#
# **Next:** `exercises/m08.py`. That completes the core course.
