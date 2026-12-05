# %% [markdown]
# # Module 6 — Change of Measure and Girsanov's Theorem
#
# **Read alongside:** textbook lessons 6 (partitions and the weighted average), 7 (Bayes' rule: reweighting
# beliefs), 9 (PMFs), 12 (the exponential distribution), 13 (expectation) and 16 (continuous densities).
# **Calculus needed:** Module 0 §2 (chain rule for $e^{(\cdot)}$), §5 (definite integrals) and §6 (densities
# and expectations as integrals).
#
# **What this module is for.** The real-world stock drifts at $\mu$; option prices behave as if it drifted at
# the risk-free rate $r$. Both statements are true at once because they use *different probability
# measures* on the *same* paths. A change of measure keeps every outcome but re-weights how likely it is.
# In code that is nothing more than a weighted average. Girsanov's theorem says which weights turn a
# Brownian motion with drift into one without drift — and that is exactly the step from $\mu$ to $r$.
# The same idea gives importance sampling (simulate where the rare event happens, then re-weight) and
# lets us price with whichever asset is most convenient as the unit of account (numéraires).
#
# | Idea | Plain meaning | Where it comes back |
# |---|---|---|
# | measure $Q$ vs $P$ | same outcomes, different probabilities | risk-neutral pricing (Module 7) |
# | Radon–Nikodym density $Z = dQ/dP$ | the re-weighting factor per outcome; $E_P[Z] = 1$ | every price in this module |
# | $E_Q[X] = E_P[ZX]$ | a $Q$-average is a weighted $P$-average | Monte Carlo under any measure |
# | stochastic exponential | the density process $Z_t$, a martingale with mean 1 | Girsanov |
# | Girsanov | under $Q$, $W_t + \theta t$ is a Brownian motion | removing the drift |
# | market price of risk $\theta = (\mu - r)/\sigma$ | excess return per unit of risk | real-world $\to$ risk-neutral |
# | importance sampling | sample where it matters, re-weight to stay unbiased | Module 8, deep OTM options |
# | numéraire / $T$-forward measure | measure prices in units of a bond (or stock) | interest-rate and FX pricing |
#
# Every `assert` below is a claim. If the notebook runs to the end, every claim held.

# %%
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from scipy.stats import norm

from stochcalc import rng, canonical, brownian, pricing
from stochcalc import calculus as calc
from stochcalc import measure
from stochcalc import montecarlo as mc

g = rng(6)

# %% [markdown]
# ## 1. Change of measure on a finite space: re-weighting a die
#
# A die has six outcomes. Measure $P$ says they are equally likely; measure $Q$ (a loaded die) gives them
# probabilities $q_1, \dots, q_6$. The outcomes are the same — only the weights change. The ratio
# $$ Z(\omega) = \frac{Q(\omega)}{P(\omega)} $$
# is the **Radon–Nikodym density** $dQ/dP$: by how much $Q$ up-weights or down-weights outcome $\omega$.
# Two facts follow in one line each:
#
# (1) $E_P[Z] = \sum_\omega P(\omega)\frac{Q(\omega)}{P(\omega)} = \sum_\omega Q(\omega) = 1$.
#
# (2) For any $X$: $E_Q[X] = \sum_\omega Q(\omega)X(\omega) = \sum_\omega P(\omega)\,Z(\omega)X(\omega) = E_P[ZX]$.
#
# For $Z$ to exist both ways, $P$ and $Q$ must agree on which outcomes are *impossible* (**equivalent**
# measures). A $Q$ that puts weight on an outcome $P$ calls impossible cannot be reached by re-weighting:
# zero times anything is zero. This is lesson 7's Bayes' rule in a new outfit: the posterior is the prior
# re-weighted by a likelihood ratio.

# %%
faces = np.arange(1, 7)
p = np.full(6, 1 / 6)
q = np.array([0.10, 0.10, 0.10, 0.20, 0.20, 0.30])
Z = q / p

assert abs(np.sum(q) - 1) < 1e-15
assert abs(np.sum(p * Z) - 1.0) < 1e-15                        # (1) E_P[Z] = 1
assert abs(np.sum(q * faces) - np.sum(p * Z * faces)) < 1e-15  # (2) E_Q[X] = E_P[Z X]
assert abs(np.sum(q * faces) - 4.2) < 1e-12
assert abs(np.sum(q * (1 / Z)) - 1.0) < 1e-15                  # going back: dP/dQ = 1/Z, E_Q[1/Z] = 1

fig, ax = plt.subplots(figsize=(6, 3))
ax.bar(faces - 0.2, p, width=0.4, label="P (fair)")
ax.bar(faces + 0.2, q, width=0.4, label="Q (loaded)")
for k in range(6):
    ax.text(faces[k] + 0.2, q[k] + 0.005, f"Z={Z[k]:.1f}", ha="center", fontsize=8)
ax.set_xlabel("face"); ax.legend(); ax.set_title("Same outcomes, new weights: Z = dQ/dP")
plt.show()

# %% [markdown]
# ## 2. Simulate under $P$, answer questions about $Q$
#
# Fact (2) is a Monte Carlo recipe: roll the *fair* die many times, and estimate any $Q$-average by the
# average of $Z \cdot X$ (`measure.weighted_mean`). Nobody ever rolls the loaded die. This is the whole
# trick of the module, used again and again.

# %%
rolls = g.integers(1, 7, size=100_000)
Zr = Z[rolls - 1]
m_q, se_q = measure.weighted_mean(rolls.astype(float), Zr)
print(f"E_Q[X] from fair rolls: {m_q:.4f} ± {se_q:.4f}   (exact 4.2)")
assert abs(m_q - 4.2) <= 4 * se_q
assert mc.estimate(Zr).contains(1.0)                           # E_P[Z] = 1, by simulation
assert mc.estimate(Zr * (rolls == 6)).contains(0.30)           # Q(six) = E_P[Z 1{six}]

# %% [markdown]
# ## 3. A continuous change of measure: shifting a normal
#
# With densities, the ratio of probabilities becomes a ratio of densities. Let $X \sim N(0, 1)$ under $P$
# (density $\varphi(x) = e^{-x^2/2}/\sqrt{2\pi}$) and ask for $Q$ under which $X \sim N(\theta, 1)$.
#
# (1) $Z(x) = \dfrac{\varphi(x - \theta)}{\varphi(x)} = \exp\Big(-\tfrac{(x - \theta)^2}{2} + \tfrac{x^2}{2}\Big)$.
#
# (2) Expand the square: $-(x^2 - 2\theta x + \theta^2)/2 + x^2/2 = \theta x - \theta^2/2$.
#
# (3) So $Z(x) = e^{\theta x - \theta^2/2}$: an exponential in $x$, with $-\theta^2/2$ making its mean 1
# (because $E[e^{\theta X}] = e^{\theta^2/2}$).
#
# Up-weight large $x$, down-weight small $x$, and the bell curve slides right by $\theta$, keeping its
# width. Check with integrals (Module 0 §6) and with weighted samples:

# %%
theta = 1.3
Zx = lambda x: np.exp(theta * x - 0.5 * theta**2)
xs = np.linspace(-6, 6, 7)
assert np.allclose(Zx(xs), norm.pdf(xs - theta) / norm.pdf(xs))      # steps (1)-(3)
assert abs(calc.trapezoid(lambda x: Zx(x) * norm.pdf(x), -14, 14, 20_000) - 1.0) < 1e-10     # E_P[Z] = 1
assert abs(calc.trapezoid(lambda x: x * Zx(x) * norm.pdf(x), -14, 14, 20_000) - theta) < 1e-10  # Q-mean is theta

X = g.standard_normal(200_000)
L = Zx(X)
assert mc.estimate(L * X).contains(theta)
assert mc.estimate(L * (X - theta) ** 2).contains(1.0)               # width unchanged
assert mc.estimate(L * (X > theta)).contains(0.5)                    # theta is the Q-median

fig, ax = plt.subplots(figsize=(6.5, 3.3))
bins = np.linspace(-4, 5.5, 60)
ax.hist(X, bins=bins, density=True, alpha=0.4, label="samples (P)")
ax.hist(X, bins=bins, weights=L / L.sum() / np.diff(bins)[0], alpha=0.4, label="same samples, weights Z")
ax.plot(bins, norm.pdf(bins - theta), "k", label=r"$N(\theta,1)$ density")
ax.legend(fontsize=8); ax.set_title("Re-weighting slides the bell curve")
plt.show()

# %% [markdown]
# ## 4. The stochastic exponential and Novikov's condition
#
# For a Brownian path the density is built up step by step. Over each short step the shock $\Delta W$ is
# $N(0, \Delta t)$ under $P$; re-weighting it by $e^{-\theta\Delta W - \frac12\theta^2\Delta t}$ shifts its mean to
# $-\theta\Delta t$ (§3 with a minus sign). Multiply the step weights together:
# $$ Z_t = \exp\Big(-\int_0^t \theta_s\,dW_s - \tfrac12\int_0^t \theta_s^2\,ds\Big) \qquad (\texttt{measure.stochastic\_exponential}). $$
# By Ito's formula $dZ = -\theta Z\,dW$: no $dt$ term, so $Z$ is a martingale and $E[Z_t] = 1$ for every $t$ —
# *provided* $\theta$ is not too wild. **Novikov's condition** $E\big[e^{\frac12\int_0^T \theta_s^2 ds}\big] < \infty$ is the
# standard guarantee; it holds whenever $\theta$ is bounded, in particular when it is constant. For constant
# $\theta$ the density is just $Z_T = e^{-\theta W_T - \frac12\theta^2 T}$ (`measure.girsanov_density`).
#
# **A warning about big $\theta$.** $E[Z_T] = 1$ always, but $\operatorname{Var}(Z_T) = e^{\theta^2 T} - 1$ explodes,
# and the median of $Z_T$ is $e^{-\theta^2 T/2}$, tiny. Most paths get almost no weight; a few get enormous
# weight. Estimates by re-weighting then become very noisy — the same issue returns in §7.

# %%
T, n_steps, n_paths = 1.0, 200, 40_000
t, W = brownian.brownian_paths(n_steps, T, n_paths, g)

# constant theta: running density from the general formula equals the closed form
th_c = 0.6
Zrun = measure.stochastic_exponential(np.full_like(W, th_c), W, t)
assert np.allclose(Zrun[:, -1], measure.girsanov_density(th_c, W[:, -1], T))
for k in [50, 100, 200]:
    assert mc.estimate(Zrun[:, k]).contains(1.0), k                  # E[Z_t] = 1 at every t

# a time-varying deterministic theta(t) and a bounded path-dependent one: still mean 1
th_t = 0.5 + t                                                       # broadcast over paths
Z_det = measure.stochastic_exponential(np.broadcast_to(th_t, W.shape), W, t)[:, -1]
assert mc.estimate(Z_det).contains(1.0)
var_det = np.exp(np.sum(th_t[:-1] ** 2 * np.diff(t))) - 1           # Var = e^{int theta^2} - 1 (left sums)
assert mc.estimate((Z_det - 1) ** 2).contains(var_det)
Z_path = measure.stochastic_exponential(0.8 * np.tanh(W), W, t)[:, -1]   # |theta| <= 0.8: Novikov holds
assert mc.estimate(Z_path).contains(1.0)

# big theta: weights collapse onto few paths
th_big = 3.0
Zb = measure.girsanov_density(th_big, W[:, -1], T)
assert mc.estimate(Zb < 1).contains(norm.cdf(th_big * np.sqrt(T) / 2))  # P(Z < 1) = P(W_T > -theta T/2)
top = np.sort(Zb)[::-1]
print(f"theta = 3: the top 1% of paths carry {top[: n_paths // 100].sum() / Zb.sum():.0%} of the total weight")
assert top[: n_paths // 100].sum() / Zb.sum() > 0.3

# %% [markdown]
# ## 5. Girsanov's theorem: re-weighting removes the drift
#
# **Theorem (constant $\theta$).** Let $W$ be a Brownian motion under $P$ and $Q$ the measure with density
# $Z_T = e^{-\theta W_T - \frac12\theta^2 T}$. Then under $Q$
# $$ \widetilde W_t = W_t + \theta t \quad\text{is a Brownian motion.} $$
# Read it both ways: under $P$, $\widetilde W$ is a Brownian motion *with drift* $\theta$; under $Q$ that drift is
# gone. Equivalently, $W$ itself has drift $-\theta$ under $Q$. Paths never change — only their weights.
#
# **Why, at time $T$.** (1) Under $P$, $\widetilde W_T = W_T + \theta T \sim N(\theta T, T)$. (2) $Z_T$ written in
# terms of $\widetilde W_T$ is $e^{-\theta\widetilde W_T + \frac12\theta^2 T}$, the §3 shift with $\theta T$ in place of $\theta$
# and variance $T$. (3) So under $Q$, $\widetilde W_T \sim N(0, T)$. The full theorem says the same holds jointly at all
# times — every path functional of $\widetilde W$ has its Brownian law under $Q$.
#
# Check the mean, the variance, the covariance $\operatorname{Cov}(\widetilde W_s, \widetilde W_T) = s$ and a path
# functional, $E\big[(\int_0^T \widetilde W_t\,dt)^2\big] = T^3/3$ for a Brownian motion, all by re-weighting $P$-paths.

# %%
th_g = 0.6
Zg = measure.girsanov_density(th_g, W[:, -1], T)
Wt = W + th_g * t                                                    # W-tilde on every path
s_idx = 100                                                          # s = 0.5
area = np.trapezoid(Wt, t, axis=1)

assert not mc.estimate(Wt[:, -1]).contains(0.0)                      # under P: drift theta, mean theta T
assert mc.estimate(Zg * Wt[:, -1]).contains(0.0)                     # under Q: mean 0
assert mc.estimate(Zg * Wt[:, -1] ** 2).contains(T)                  # variance T
assert mc.estimate(Zg * Wt[:, s_idx] * Wt[:, -1]).contains(t[s_idx]) # covariance min(s, T) = s
assert mc.estimate(Zg * area**2).contains(T**3 / 3)                  # a path functional
assert mc.estimate(Zg * W[:, -1]).contains(-th_g * T)                # W itself drifts at -theta under Q

fig, ax = plt.subplots(figsize=(6.5, 3.3))
bins = np.linspace(-3.5, 4.5, 60)
ax.hist(Wt[:, -1], bins=bins, density=True, alpha=0.4, label=r"$\widetilde W_T$ under P")
ax.hist(Wt[:, -1], bins=bins, weights=Zg / Zg.sum() / np.diff(bins)[0], alpha=0.4, label=r"$\widetilde W_T$ under Q (weights $Z_T$)")
ax.plot(bins, norm.pdf(bins), "k", label="N(0, 1)")
ax.legend(fontsize=8); ax.set_title(r"Girsanov: $W_t + \theta t$ is a Brownian motion under Q")
plt.show()

# %% [markdown]
# ## 6. The market price of risk: from $\mu$ to $r$
#
# Real world: $dS = \mu S\,dt + \sigma S\,dW^P$. The stock earns $\mu$; the bank earns $r$. The excess return per
# unit of volatility is the **market price of risk**
# $$ \theta = \frac{\mu - r}{\sigma} \qquad (\texttt{measure.market\_price\_of\_risk}). $$
# Take Girsanov's $Q$ with this $\theta$, so $W^Q_t = W^P_t + \theta t$ is a $Q$-Brownian motion. Then step by step:
#
# (1) $dW^P = dW^Q - \theta\,dt$.
#
# (2) $dS = \mu S\,dt + \sigma S(dW^Q - \theta\,dt) = (\mu - \sigma\theta)S\,dt + \sigma S\,dW^Q$.
#
# (3) $\mu - \sigma\theta = \mu - (\mu - r) = r$, so $dS = rS\,dt + \sigma S\,dW^Q$.
#
# Under $Q$ the stock grows on average like the bank account: $Q$ is the **risk-neutral measure**, and
# $e^{-rt}S_t$ is a $Q$-martingale. Volatility is untouched — a change of measure can move drifts, never
# volatilities. Module 7 shows why prices are $Q$-expectations; here we check that simulating the *real-world*
# stock and re-weighting by $Z_T$ reproduces the Black–Scholes price of the canonical call.

# %%
c = canonical
theta_mpr = measure.market_price_of_risk(c.MU, c.r, c.sigma)
assert abs(theta_mpr - 0.35) < 1e-12
S_P = c.S0 * np.exp((c.MU - 0.5 * c.sigma**2) * t + c.sigma * W)                  # real-world paths
S_Q_form = c.S0 * np.exp((c.r - 0.5 * c.sigma**2) * t + c.sigma * (W + theta_mpr * t))
assert np.allclose(S_P, S_Q_form)                                   # step (3): same paths, written with W^Q

Zm = measure.girsanov_density(theta_mpr, W[:, -1], c.T)
k_half = n_steps // 2
assert mc.estimate(S_P[:, -1]).contains(c.S0 * np.exp(c.MU * c.T))               # P-mean grows at mu
assert mc.estimate(Zm * S_P[:, -1]).contains(c.S0 * np.exp(c.r * c.T))           # Q-mean grows at r
assert mc.estimate(Zm * np.exp(-c.r * t[k_half]) * S_P[:, k_half]).contains(c.S0)  # e^{-rt} S_t, Q-martingale

pay = np.exp(-c.r * c.T) * np.maximum(S_P[:, -1] - c.K, 0.0)
price_Q = mc.estimate(Zm * pay)
price_P = mc.estimate(pay)
print(f"discounted real-world average {price_P}   re-weighted to Q {price_Q}   BS {c.closed_form():.5f}")
assert price_Q.contains(c.closed_form())
assert not price_P.contains(c.closed_form())        # averaging under P overprices: the drift mu leaks in

# %% [markdown]
# ## 7. Importance sampling: simulate where the rare event happens
#
# Estimating a tiny probability $p = P(X > c)$ for $X \sim N(0, 1)$ by plain Monte Carlo wastes almost every
# sample: with $c = 4$, $p \approx 3\times10^{-5}$, and 100 000 draws see about 3 hits — relative error ~ 60%.
#
# **Fix:** draw from $N(\theta, 1)$ instead, where the event is common, and re-weight each draw by
# $dP/dQ = e^{-\theta Y + \theta^2/2}$ (§3 run backwards). The estimate stays unbiased:
# $E_Q[1\{Y > c\}\,e^{-\theta Y + \theta^2/2}] = P(X > c)$. Its second moment is
# $$ E_Q\big[1\{Y>c\}e^{-2\theta Y + \theta^2}\big] = e^{\theta^2}\,\bar N(c + \theta), $$
# so its variance is $e^{\theta^2}\bar N(c+\theta) - p^2$ ($\bar N = 1 - N$, the normal tail). Plotted against $\theta$
# it is smallest near $\theta \approx c$: centre the sampling on the boundary of the event.

# %%
c_tail, n_is = 4.0, 100_000
p_true = norm.sf(c_tail)
plain = mc.estimate(g.standard_normal(n_is) > c_tail)
Y = g.standard_normal(n_is) + c_tail
is_est = mc.estimate((Y > c_tail) * np.exp(-c_tail * Y + 0.5 * c_tail**2))
print(f"P(X > 4) = {p_true:.3e}   plain {plain.mean:.2e} ± {plain.stderr:.1e}   IS {is_est.mean:.4e} ± {is_est.stderr:.1e}")
assert plain.contains(p_true) and is_est.contains(p_true)
assert is_est.stderr / p_true < 0.01                                  # under 1% relative error
var_plain = p_true * (1 - p_true)
assert var_plain / is_est.stderr**2 / n_is > 1000                     # variance cut by > 1000x

is_var = lambda th: np.exp(th**2) * norm.sf(c_tail + th) - p_true**2
second = calc.trapezoid(lambda y: np.exp(-2 * c_tail * y + c_tail**2) * norm.pdf(y - c_tail), c_tail, 20, 40_000)
assert abs(second - (is_var(c_tail) + p_true**2)) < 1e-6 * second     # the second-moment formula, by quadrature

ths = np.linspace(0, 6, 121)
th_best = ths[np.argmin(is_var(ths))]
assert c_tail <= th_best <= c_tail + 0.5

fig, ax = plt.subplots(figsize=(6, 3.2))
ax.semilogy(ths, is_var(ths) / var_plain)
ax.axvline(c_tail, ls=":", c="k", label="shift = threshold c")
ax.set_xlabel(r"shift $\theta$"); ax.set_ylabel("variance / plain variance")
ax.set_title("Importance sampling P(X > 4): best shift near c"); ax.legend()
plt.show()

# %% [markdown]
# **The same trick on a deep out-of-the-money option.** A digital option paying 1 if the canonical stock more
# than doubles ($S_T > 200$) is worth $e^{-rT}N(d_2)$ with $d_2$ at $K = 200$. Shift the normal driving $S_T$ to the
# strike's $z$-value and re-weight.

# %%
K_d = 200.0
z_K = (np.log(K_d / c.S0) - (c.r - 0.5 * c.sigma**2) * c.T) / (c.sigma * np.sqrt(c.T))
digital = np.exp(-c.r * c.T) * norm.sf(z_K)                          # = e^{-rT} N(d2)
Yd = g.standard_normal(n_is) + z_K
ST_d = c.S0 * np.exp((c.r - 0.5 * c.sigma**2) * c.T + c.sigma * np.sqrt(c.T) * Yd)
dig_is = mc.estimate(np.exp(-c.r * c.T) * (ST_d > K_d) * np.exp(-z_K * Yd + 0.5 * z_K**2))
print(f"digital (S_T > 200): exact {digital:.4e}   IS {dig_is}")
assert dig_is.contains(digital) and dig_is.stderr / digital < 0.01

# %% [markdown]
# ## 8. Numéraires and the $T$-forward measure
#
# Risk-neutral $Q$ measures prices in units of the **bank account** $B_t = e^{\int_0^t r_s ds}$: every
# price divided by $B_t$ is a $Q$-martingale. Nothing forces that choice. Any positive traded asset $N$ can be
# the unit of account (the **numéraire**), and each has its own measure $Q^N$ with density
# $$ \frac{dQ^N}{dQ} = \frac{N_T / N_0}{B_T / B_0}, \qquad \text{price}_0 = N_0\,E^{N}\Big[\frac{\text{payoff}}{N_T}\Big]. $$
#
# **The bond as numéraire.** Take $N_t = P(t, T)$, the zero-coupon bond maturing at $T$; $N_T = 1$. Its measure
# $Q^T$ is the **$T$-forward measure**, and the pricing formula becomes
# $$ \text{price}_0 = P(0, T)\,E^T[\text{payoff}] . $$
# Discount *once*, outside the expectation. With **deterministic** rates $B_T = 1/P(0, T)$ exactly, so the density
# is $\frac{1 / P(0,T)}{B_T} = 1$: $Q^T$ *is* $Q$. Random rates make them differ, which is why the forward measure
# earns its name in interest-rate models.
#
# Example: $r(t) = 0.02 + 0.03t$, $T = 2$. Then $P(0, 2) = e^{-\int_0^2 r} = e^{-0.10}$, the forward price
# $F = S_0/P(0, T)$ is the $T$-forward mean of $S_T$, and the call is $P(0,T)\big(F N(d_1) - K N(d_2)\big)$ with
# $d_{1,2} = \frac{\ln(F/K) \pm \frac12\sigma^2 T}{\sigma\sqrt T}$ (Black's formula).

# %%
r_t = lambda s: 0.02 + 0.03 * s
T_f, K_f = 2.0, 105.0
int_r = calc.trapezoid(r_t, 0, T_f)
P0T = np.exp(-int_r)
assert abs(P0T - np.exp(-0.10)) < 1e-12
B_T = np.exp(int_r)
assert abs((1 / P0T) / B_T - 1.0) < 1e-15                             # density dQ^T/dQ = 1: Q^T = Q

F = c.S0 / P0T
Zf = g.standard_normal(200_000)
ST_f = F * np.exp(-0.5 * c.sigma**2 * T_f + c.sigma * np.sqrt(T_f) * Zf)   # S_T under Q (= Q^T)
d1 = (np.log(F / K_f) + 0.5 * c.sigma**2 * T_f) / (c.sigma * np.sqrt(T_f)); d2 = d1 - c.sigma * np.sqrt(T_f)
black = P0T * (F * norm.cdf(d1) - K_f * norm.cdf(d2))

assert mc.estimate(ST_f).contains(F)                                  # forward = E^T[S_T]
assert mc.estimate(P0T * np.maximum(ST_f - K_f, 0.0)).contains(black) # price = P(0,T) E^T[payoff]
r_bar = int_r / T_f                                                   # same as BS with the average rate
assert abs(black - pricing.bs_call(c.S0, K_f, r_bar, c.sigma, T_f)) < 1e-10

# %% [markdown]
# **The stock as numéraire, and what the two $N(\cdot)$'s mean.** With $N = S$ the density is
# $\frac{dQ^S}{dQ} = \frac{S_T/S_0}{B_T}$. Split the call payoff $(S_T - K)^+ = S_T 1\{S_T > K\} - K 1\{S_T > K\}$ and price
# each piece with its own numéraire:
# $$ C = S_0\,Q^S(S_T > K) - K P(0,T)\,Q^T(S_T > K) . $$
# So $N(d_1)$ is the probability of finishing in the money *when the stock is the unit of account*, and $N(d_2)$
# is that probability in the forward measure. Re-weight the same samples to see it:

# %%
dens_S = (ST_f / c.S0) / B_T
assert mc.estimate(dens_S).contains(1.0)
assert mc.estimate(dens_S * (ST_f > K_f)).contains(norm.cdf(d1))     # Q^S(S_T > K) = N(d1)
assert mc.estimate(ST_f > K_f).contains(norm.cdf(d2))                # Q^T(S_T > K) = N(d2)

# %% [markdown]
# ## Solved exercises
#
# **Exercise 1 (tilting a die).** Find a $Q$ on the six faces of the die, of the form $Q(k) \propto e^{\lambda k}$
# (an **exponential tilt** of the fair die), with $E_Q[X] = 4.5$.
#
# *Solution.* (1) $Q(k) = e^{\lambda k}/\sum_j e^{\lambda j}$, so $Z(k) = 6Q(k)$ and $E_P[Z] = 1$ automatically.
# (2) $E_Q[X]$ increases with $\lambda$ (more tilt, more weight on big faces), from 3.5 at $\lambda = 0$ towards 6.
# (3) So there is exactly one $\lambda$ with mean 4.5; find it by bisection (`brentq`). It is about 0.37.
# Same pattern as §3: an exponential tilt moves the mean.

# %%
def tilt(lam):
    w = np.exp(lam * faces)
    return w / w.sum()

lam_star = brentq(lambda lam: np.sum(faces * tilt(lam)) - 4.5, 0.0, 5.0)
q_t = tilt(lam_star)
assert abs(np.sum(faces * q_t) - 4.5) < 1e-12
assert abs(np.sum(p * (q_t / p)) - 1.0) < 1e-15
assert 0.3 < lam_star < 0.4

# %% [markdown]
# **Exercise 2 (two exponential distributions, lesson 12).** Under $P$, $X \sim \text{Exp}(1)$; under $Q$,
# $X \sim \text{Exp}(2)$. Find $Z = dQ/dP$ and check $E_P[Z] = 1$ and $E_Q[X] = E_P[ZX] = 1/2$.
#
# *Solution.* (1) Ratio of densities: $Z(x) = \frac{2e^{-2x}}{e^{-x}} = 2e^{-x}$ for $x \ge 0$. (2) $E_P[Z] = \int_0^\infty 2e^{-x}e^{-x}dx = 2\cdot\tfrac12 = 1$.
# (3) $E_P[ZX] = \int_0^\infty x\,2e^{-2x}dx = \tfrac12$, the Exp(2) mean. Both measures put zero weight on $x < 0$
# and positive weight on every $x > 0$: equivalent.

# %%
Zexp = lambda x: 2 * np.exp(-x)
assert abs(calc.trapezoid(lambda x: Zexp(x) * np.exp(-x), 0, 40, 200_000) - 1.0) < 1e-7   # trapezoid error ~ h^2/12 * |f'(0)| = 1.3e-8
assert abs(calc.trapezoid(lambda x: x * Zexp(x) * np.exp(-x), 0, 40, 200_000) - 0.5) < 1e-7
Xe = g.exponential(1.0, 100_000)
assert mc.estimate(Zexp(Xe) * Xe).contains(0.5)

# %% [markdown]
# **Exercise 3 (a second moment under Girsanov).** With $Z_T = e^{-\theta W_T - \frac12\theta^2T}$, compute $E_Q[W_T^2]$.
#
# *Solution.* (1) Under $Q$, $W_T = \widetilde W_T - \theta T$ with $\widetilde W_T \sim N(0, T)$. (2) Expand:
# $E_Q[W_T^2] = E_Q[\widetilde W_T^2] - 2\theta T E_Q[\widetilde W_T] + \theta^2T^2 = T + \theta^2 T^2$. With $\theta = 0.6$, $T = 1$: 1.36.

# %%
assert mc.estimate(Zg * W[:, -1] ** 2).contains(T + th_g**2 * T**2)

# %% [markdown]
# ## Canonical thread
#
# §6 already priced the canonical ATM call without ever simulating under $Q$: real-world paths with drift
# $\mu = 12\%$, re-weighted by the Girsanov density with $\theta = (\mu - r)/\sigma = 0.35$. The answer contained the
# Black–Scholes value. The real-world drift then cancels out completely: run the same recipe with a different $\mu$
# and the price does not move (within its standard error). Module 7 explains *why* $Q$ is the right measure (no
# arbitrage, hedging); this module supplies the *how*.

# %%
for mu_alt in [0.02, 0.25]:
    th_alt = measure.market_price_of_risk(mu_alt, c.r, c.sigma)
    S_alt = c.S0 * np.exp((mu_alt - 0.5 * c.sigma**2) * c.T + c.sigma * W[:, -1])
    est = mc.estimate(measure.girsanov_density(th_alt, W[:, -1], c.T) * np.exp(-c.r * c.T) * np.maximum(S_alt - c.K, 0))
    print(f"mu = {mu_alt:.2f}:  {est}")
    assert est.contains(c.closed_form())

# %% [markdown]
# ## Summary
#
# * A change of measure keeps the outcomes and re-weights them by $Z = dQ/dP > 0$ with $E_P[Z] = 1$; $E_Q[X] = E_P[ZX]$.
# * For a normal, the weight $e^{\theta x - \theta^2/2}$ shifts the mean by $\theta$ and keeps the variance.
# * For Brownian paths the weights multiply into the stochastic exponential, a mean-one martingale (Novikov).
# * Girsanov: under $Q$, $W_t + \theta t$ is a Brownian motion. With $\theta = (\mu - r)/\sigma$ the stock's drift becomes $r$.
# * Importance sampling is a change of measure chosen to make rare events common — variance falls by orders of magnitude.
# * Any traded asset can be the numéraire. With the bond, price $= P(0,T)E^T[\text{payoff}]$; with the stock, $N(d_1)$ appears.
#
# **Next:** `exercises/m06.py`, then Module 7.
