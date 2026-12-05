# %% [markdown]
# # Module 5 — Stochastic Differential Equations
#
# **Read alongside:** textbook lessons 13 (expectation and variance), 16 (continuous densities) and
# 19 (averages: LLN and CLT). **Calculus needed:** Module 0 §1 (derivative as a limit of slopes),
# §2 (product rule), §3 (second and partial derivatives), §5 (the integral and the fundamental theorem)
# and §6 (densities and expectations).
#
# **What this module is for.** An ordinary differential equation says "over a short time $dt$, $x$ moves
# by $\mu(x)\,dt$". A *stochastic* differential equation adds a random push: "…plus $\sigma(x)$ times a
# fresh Brownian shock $dW$". Every model in finance is written this way: stocks (GBM), interest rates
# (Vasicek, CIR), volatility. This module shows what such an equation *means*, how to simulate one
# (Euler–Maruyama), when it has exactly one solution, and how to get averages out of it without
# simulating at all (the generator, Dynkin's formula and the Kolmogorov backward equation). The last idea
# is the bridge to the Black–Scholes PDE in Module 7.
#
# | Idea | Plain meaning | Where it comes back |
# |---|---|---|
# | SDE $dX = \mu\,dt + \sigma\,dW$ | short-hand for an integral equation: drift plus random pushes | every model from here on |
# | Euler–Maruyama | follow the recipe literally, one small step at a time | Module 8 (convergence orders) |
# | Lipschitz condition | coefficients may not bend too sharply, so the solution is unique | why the models are well posed |
# | GBM | the stock-price model: percentage moves are random | Module 6, 7, the canonical call |
# | Ornstein–Uhlenbeck / Vasicek | pulled back to a long-run level; rates can go negative | bond pricing |
# | CIR | mean-reverting and kept positive by a $\sqrt{r}$ volatility | bond pricing |
# | generator $\mathcal{L}$ | the expected rate of change of $f(X)$ right now | Dynkin, Kolmogorov, Feynman–Kac |
# | Kolmogorov backward equation | expectations of the future solve a PDE in today's state | the Black–Scholes PDE (Module 7) |
#
# Every `assert` below is a claim. If the notebook runs to the end, every claim held.

# %%
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

from stochcalc import rng, sde, canonical
from stochcalc import calculus as calc
from stochcalc import montecarlo as mc

g = rng(5)

# %% [markdown]
# ## 1. What an SDE is: an integral equation in disguise
#
# The line
# $$ dX_t = \mu(t, X_t)\,dt + \sigma(t, X_t)\,dW_t, \qquad X_0 = x_0 $$
# is short-hand. Its actual meaning is the **integral equation**
# $$ X_t = x_0 + \int_0^t \mu(s, X_s)\,ds + \int_0^t \sigma(s, X_s)\,dW_s . $$
# The first integral is an ordinary (Riemann) integral of the drift; the second is the Ito integral of
# Module 3 (left-point sums). A **solution** is a process that makes both sides equal, path by path, and
# that at each time uses only the Brownian path seen so far (it cannot peek at future shocks).
#
# * **Drift** $\mu$: the average speed — where $X$ is heading.
# * **Volatility** $\sigma$: how hard the random shocks push.
#
# Two sanity checks. (1) With $\sigma = 0$ the SDE is an ordinary differential equation. For
# $dx = -x\,dt$ the solution is $x_t = x_0 e^{-t}$, and the step-by-step recipe $x_{k+1} = x_k - x_k\,dt$
# (Euler's method) gets there with an error that halves when $dt$ halves. (2) With constant $\mu$ and
# $\sigma$ the integrals are trivial: $X_t = x_0 + \mu t + \sigma W_t$ — Brownian motion with drift.

# %%
def euler_ode(f, x0, T, n):
    x = x0
    for _ in range(n):
        x = x + f(x) * (T / n)
    return x

errs = [abs(euler_ode(lambda x: -x, 1.0, 1.0, n) - np.exp(-1.0)) for n in [100, 200, 400]]
print("Euler ODE errors:", np.round(errs, 6), " ratios:", np.round([errs[0] / errs[1], errs[1] / errs[2]], 3))
assert all(1.9 < errs[i] / errs[i + 1] < 2.1 for i in range(2))       # order 1 for an ODE

# constant coefficients: the recipe reproduces x0 + mu t + sigma W_t exactly, on the same shocks
mu, sig, n = 0.3, 0.5, 200
dW = g.standard_normal((5, n)) * np.sqrt(1 / n)
t, X = sde.euler_maruyama(lambda t, x: mu + 0 * x, lambda t, x: sig + 0 * x, 1.0, 1.0, n, dW=dW)
W = np.concatenate([np.zeros((5, 1)), np.cumsum(dW, axis=1)], axis=1)
assert np.allclose(X, 1.0 + mu * t + sig * W)

# %% [markdown]
# ## 2. Euler–Maruyama: follow the recipe one step at a time
#
# Chop $[0, T]$ into $n$ steps of length $\Delta t = T/n$ and freeze the coefficients at the *left* end of
# each step (the Ito choice — decide before you see the shock):
# $$ X_{k+1} = X_k + \mu(t_k, X_k)\,\Delta t + \sigma(t_k, X_k)\,\Delta W_k, \qquad \Delta W_k \sim N(0, \Delta t). $$
# This is `sde.euler_maruyama`. For **geometric Brownian motion** $dS = \mu S\,dt + \sigma S\,dW$ we know the
# exact solution from Ito's formula (Module 4): $S_T = S_0 \exp\big((\mu - \tfrac12\sigma^2)T + \sigma W_T\big)$.
# So we can run Euler on a Brownian path and compare with the exact answer *on that same path*.
#
# The **strong error** $E|S^{\text{Euler}}_T - S_T|$ measures how far the simulated path ends from the true
# one. Using the same fine path at coarser resolutions (`sde.coarsen` adds groups of fine increments), the
# error halves every time the number of steps is multiplied by 4: it shrinks like $\sqrt{\Delta t}$
# ("strong order ½" — Module 8 measures this carefully).

# %%
S0, mu_s, sig_s, T = 100.0, 0.10, 0.20, 1.0
n_fine, n_paths = 1024, 2000
dW = g.standard_normal((n_paths, n_fine)) * np.sqrt(T / n_fine)
S_exact_T = sde.gbm_exact(S0, mu_s, sig_s, T, dW.sum(axis=1))
drift = lambda t, x: mu_s * x
vol = lambda t, x: sig_s * x

strong = {}
for factor in [64, 16, 4, 1]:
    n = n_fine // factor
    _, S_eu = sde.euler_maruyama(drift, vol, S0, T, n, dW=sde.coarsen(dW, factor))
    strong[n] = np.mean(np.abs(S_eu[:, -1] - S_exact_T))
    print(f"n = {n:>5}   E|Euler - exact| = {strong[n]:.4f}")

ns = sorted(strong)
ratios = [strong[ns[i]] / strong[ns[i + 1]] for i in range(len(ns) - 1)]
assert all(1.6 < q < 2.5 for q in ratios), ratios                    # 4x steps -> about half the error
assert strong[1024] < 0.002 * S0                                     # fine grid: within 0.2% of S0

# the two paths, side by side, for one sample
t_f = np.linspace(0, T, n_fine + 1)
W0 = np.concatenate([[0.0], np.cumsum(dW[0])])
_, S_c = sde.euler_maruyama(drift, vol, S0, T, 16, dW=sde.coarsen(dW[:1], 64))
fig, ax = plt.subplots(figsize=(6.5, 3.5))
ax.plot(t_f, sde.gbm_exact(S0, mu_s, sig_s, t_f, W0), "k", lw=1, label="exact solution")
ax.plot(np.linspace(0, T, 17), S_c[0], "o--", ms=3, label="Euler, 16 steps (same shocks)")
ax.set_xlabel("t"); ax.set_ylabel("S"); ax.legend(); ax.set_title("Euler–Maruyama follows the path it is driven by")
plt.show()

# %% [markdown]
# ## 3. Existence and uniqueness: when is there exactly one solution?
#
# **The rule of thumb (Lipschitz condition).** If $\mu$ and $\sigma$ never bend more steeply than some fixed
# slope $L$ — $|\mu(x) - \mu(y)| \le L|x - y|$, same for $\sigma$ — and grow at most linearly in $x$, then the
# SDE has exactly one solution, and it does not explode. Intuition: two solutions that start together can only
# drift apart at a rate proportional to their distance, and a distance that starts at 0 then stays at 0.
#
# **A counter-example (no randomness needed).** $dx = 3x^{2/3}\,dt$, $x_0 = 0$. Here the slope of
# $3x^{2/3}$ is $2x^{-1/3}$, which is infinite at $x = 0$: not Lipschitz. And uniqueness really fails:
#
# (1) $x_t = 0$ solves it: both sides are 0.
#
# (2) $x_t = t^3$ solves it: $\frac{d}{dt} t^3 = 3t^2$ and $3 (t^3)^{2/3} = 3t^2$.
#
# (3) For *any* $a \ge 0$, "sit at 0 until time $a$, then leave": $x_t = \big(\max(t - a, 0)\big)^3$.
#
# Infinitely many solutions from the same start. A model like this cannot be simulated meaningfully: Euler
# started at exactly 0 stays at 0 forever, while Euler started at $10^{-9}$ follows $t^3$.

# %%
rhs = lambda x: 3 * np.abs(x) ** (2 / 3)
for a in [0.0, 0.5, 1.2]:
    x_a = lambda s, a=a: np.maximum(s - a, 0.0) ** 3
    for s in [0.3, 1.0, 1.7, 2.0]:
        assert abs(calc.derivative(x_a, s, 1e-6) - rhs(x_a(s))) < 1e-6, (a, s)   # each one solves the ODE

assert calc.derivative(rhs, 1e-9, 1e-12) > 1e3          # the slope of the coefficient blows up at 0

n = 4000
grid = np.linspace(0, 2, n + 1)
from_zero = [0.0]; from_eps = [1e-9]
for _ in range(n):
    from_zero.append(from_zero[-1] + rhs(from_zero[-1]) * (2 / n))
    from_eps.append(from_eps[-1] + rhs(from_eps[-1]) * (2 / n))
assert from_zero[-1] == 0.0
assert abs(from_eps[-1] - (2 + 1e-3) ** 3) / 8 < 0.01    # exact solution from eps is (t + eps^(1/3))^3

fig, ax = plt.subplots(figsize=(6, 3.2))
for a in [0.0, 0.5, 1.0, 1.5]:
    ax.plot(grid, np.maximum(grid - a, 0) ** 3, label=f"leave 0 at a = {a}")
ax.plot(grid, from_zero, "k--", label="Euler from exactly 0")
ax.set_title(r"$dx = 3x^{2/3}dt$, $x_0=0$: many solutions"); ax.set_xlabel("t"); ax.legend(fontsize=8)
plt.show()

# %% [markdown]
# **Why the linear-growth part matters too.** $dx = x^2\,dt$, $x_0 = 1$ has the unique solution
# $x_t = 1/(1 - t)$, which is infinite at $t = 1$: the solution *explodes*. $x^2$ grows faster than
# linearly. Every model in this module (GBM, OU, CIR away from 0) has coefficients that pass the test —
# CIR's $\sqrt{r}$ is not Lipschitz at 0, which is exactly why §7 has to take care there.

# %%
x_blow = lambda s: 1 / (1 - s)
for s in [0.0, 0.5, 0.9]:
    assert abs(calc.derivative(x_blow, s, 1e-7) - x_blow(s) ** 2) < 1e-4 * x_blow(s) ** 2

# %% [markdown]
# ## 4. Geometric Brownian motion: the stock-price model
#
# $dS = \mu S\,dt + \sigma S\,dW$ says the *percentage* change $dS/S$ has mean $\mu\,dt$ and standard deviation
# $\sigma\sqrt{dt}$. Its solution (Module 4) is $S_T = S_0 e^{(\mu - \sigma^2/2)T + \sigma W_T}$, so $\log S_T$ is
# normal: $S_T$ is **lognormal**. Consequences, each derived from $E[e^{cZ}] = e^{c^2/2}$ for $Z \sim N(0,1)$:
#
# * mean $E[S_T] = S_0 e^{\mu T}$ (the $-\sigma^2/2$ and the $+\sigma^2/2$ from $E[e^{\sigma W_T}]$ cancel);
# * variance $\operatorname{Var}(S_T) = S_0^2 e^{2\mu T}(e^{\sigma^2 T} - 1)$;
# * median $S_0 e^{(\mu - \sigma^2/2)T}$, *below* the mean: a few big winners pull the mean up;
# * $P(S_T > S_0) = N\big((\mu - \tfrac12\sigma^2)\sqrt T / \sigma\big)$.

# %%
ST = sde.gbm_terminal(S0, mu_s, sig_s, T, 200_000, g)
mean_th = S0 * np.exp(mu_s * T)
var_th = S0**2 * np.exp(2 * mu_s * T) * (np.exp(sig_s**2 * T) - 1)
med_th = S0 * np.exp((mu_s - 0.5 * sig_s**2) * T)

assert mc.estimate(ST).contains(mean_th)
assert mc.estimate((ST - mean_th) ** 2).contains(var_th)
assert mc.estimate(ST > S0).contains(norm.cdf((mu_s - 0.5 * sig_s**2) * np.sqrt(T) / sig_s))
assert mc.estimate(ST <= med_th).contains(0.5)          # half the mass below the median
assert med_th < mean_th
print(f"mean {mean_th:.3f}  median {med_th:.3f}  sd {np.sqrt(var_th):.3f}")

# %% [markdown]
# ## 5. Ornstein–Uhlenbeck / Vasicek: pulled back to a level
#
# $$ dX = \theta(m - X)\,dt + \sigma\,dW . $$
# When $X$ is above $m$ the drift is negative, when below it is positive: $X$ is **mean-reverting** with
# speed $\theta$. As an interest-rate model (Vasicek) $X = r$ is the short rate.
#
# **Solving it with the product rule.** (1) Look at $Y_t = e^{\theta t} X_t$. Since $e^{\theta t}$ is
# deterministic, the product rule has no $dW\,dW$ corner term:
# $dY = \theta e^{\theta t} X\,dt + e^{\theta t}\,dX$.
# (2) Substitute $dX$: the $-\theta X\,dt$ inside cancels the first term, leaving
# $dY = e^{\theta t}(\theta m\,dt + \sigma\,dW)$.
# (3) Integrate from 0 to $t$ and divide by $e^{\theta t}$:
# $$ X_t = m + (x_0 - m)e^{-\theta t} + \sigma \int_0^t e^{-\theta(t-s)}\,dW_s . $$
# (4) The Ito integral has mean 0, so $E[X_t] = m + (x_0 - m)e^{-\theta t}$ (`sde.ou_mean`).
# (5) Ito isometry: $\operatorname{Var}(X_t) = \sigma^2 \int_0^t e^{-2\theta(t-s)}ds = \frac{\sigma^2}{2\theta}(1 - e^{-2\theta t})$
# (`sde.ou_var`). And $X_t$ is **normal** (a sum of independent normal shocks with fixed weights).
#
# Because the step from $t$ to $t + \Delta t$ is normal with known mean and variance, `sde.ou_exact` samples
# it with **no discretisation error** at all. As $t \to \infty$ the distribution settles to the
# **stationary distribution** $N\big(m, \sigma^2/(2\theta)\big)$, whatever the start.

# %%
th, m_lr, s_ou, x0 = 1.5, 0.05, 0.03, 0.12
assert abs(calc.trapezoid(lambda s: s_ou**2 * np.exp(-2 * th * (2.0 - s)), 0, 2.0, 20_000) - sde.ou_var(th, s_ou, 2.0)) < 1e-10  # step (5)

t, X = sde.ou_exact(x0, th, m_lr, s_ou, 4.0, 200, 40_000, g)
for k in [25, 100, 200]:
    e_mean = mc.estimate(X[:, k])
    e_var = mc.estimate((X[:, k] - sde.ou_mean(x0, th, m_lr, t[k])) ** 2)
    assert e_mean.contains(sde.ou_mean(x0, th, m_lr, t[k])), (k, e_mean)
    assert e_var.contains(sde.ou_var(th, s_ou, t[k])), (k, e_var)

# stationary: by t = 4 (six times 1/theta) the start is forgotten
stat_sd = s_ou / np.sqrt(2 * th)
assert abs(sde.ou_var(th, s_ou, 4.0) - stat_sd**2) < 1e-5 * stat_sd**2
assert mc.estimate(np.abs(X[:, -1] - m_lr) < 1.96 * stat_sd).contains(0.95)   # normal, so 95% inside ±1.96 sd

fig, ax = plt.subplots(figsize=(6.5, 3.5))
ax.plot(t, X[:8].T, lw=0.8)
mt, sd_t = sde.ou_mean(x0, th, m_lr, t), np.sqrt(sde.ou_var(th, s_ou, t))
ax.plot(t, mt, "k", lw=2, label="mean")
ax.fill_between(t, mt - 2 * sd_t, mt + 2 * sd_t, color="grey", alpha=0.25, label="mean ± 2 sd")
ax.axhline(m_lr, ls=":", c="k"); ax.legend(); ax.set_title("Vasicek short rate: pulled back to m = 5%")
plt.show()

# %% [markdown]
# **Euler is not exact here.** One Euler step is $X_{k+1} = (1 - \theta\Delta t)X_k + \theta m\,\Delta t + \sigma\Delta W$.
# In the long run its variance $v$ must satisfy $v = (1 - \theta\Delta t)^2 v + \sigma^2\Delta t$, so
# $v = \frac{\sigma^2}{\theta(2 - \theta\Delta t)}$ — too big by a factor $\frac{2}{2 - \theta\Delta t}$. With
# big steps that bias is visible; exact sampling has none. This is the general lesson: use an exact
# sampler when one exists, and remember that Euler's error lives in the *distribution*, not just the path.

# %%
dt_big = 0.5
v_euler = s_ou**2 / (th * (2 - th * dt_big))
_, X_eu = sde.euler_maruyama(lambda t, x: th * (m_lr - x), lambda t, x: s_ou + 0 * x, m_lr, 40 * dt_big, 40, 40_000, g)
assert mc.estimate((X_eu[:, -1] - m_lr) ** 2).contains(v_euler)       # Euler lands on ITS stationary variance
assert not mc.estimate((X_eu[:, -1] - m_lr) ** 2).contains(stat_sd**2)  # ... which is not the true one
print(f"true stationary var {stat_sd**2:.3e}   Euler (dt = {dt_big}) {v_euler:.3e}")

# %% [markdown]
# ## 6. The Vasicek bond price by Monte Carlo
#
# A zero-coupon bond pays 1 at time $T$. With a random short rate, money in the bank grows by
# $e^{\int_0^T r_s ds}$, so today's price of the bond is the average discount factor
# $$ P(0, T) = E\Big[e^{-\int_0^T r_s\,ds}\Big] . $$
# (The averaging is under the *risk-neutral* measure — Module 6 explains that word; here just take the
# parameters as given.) For Vasicek the answer is known in closed form (`sde.vasicek_bond`) because
# $\int_0^T r\,ds$ is normal. Simulate exact rate paths, integrate each with the trapezoid rule (Module 0 §5),
# and average.

# %%
r0, a_v, b_v, s_v, T_b = 0.03, 0.5, 0.05, 0.02, 5.0
t, R = sde.ou_exact(r0, a_v, b_v, s_v, T_b, 250, 20_000, g)
disc = np.exp(-np.trapezoid(R, t, axis=1))
bond_mc = mc.estimate(disc)
bond_cf = sde.vasicek_bond(r0, a_v, b_v, s_v, T_b)
print(f"Vasicek P(0,5): MC {bond_mc}   closed form {bond_cf:.5f}")
assert bond_mc.contains(bond_cf)

# with sigma = 0 the rate is deterministic and the bond is exp(-integral of the mean path)
det = np.exp(-calc.trapezoid(lambda s: sde.ou_mean(r0, a_v, b_v, s), 0, T_b, 20_000))
assert abs(sde.vasicek_bond(r0, a_v, b_v, 1e-8, T_b) - det) < 1e-9
assert bond_cf > det          # randomness raises the bond price: E[e^{-I}] > e^{-E[I]} (convexity)

# %% [markdown]
# ## 7. CIR: mean reversion that stays positive
#
# $$ dr = a(b - r)\,dt + \sigma\sqrt{r}\,dW . $$
# The volatility $\sigma\sqrt{r}$ shrinks as $r$ approaches 0, so the rate is pushed back up before it goes
# negative. The **Feller condition** $2ab \ge \sigma^2$ (`sde.feller_ok`) says the upward pull beats the noise
# near 0 strongly enough that $r$ never touches 0 at all.
#
# A plain Euler step can still jump below 0, and then $\sqrt{r}$ is undefined. **Full truncation**
# (`sde.cir_euler`) uses $\max(r, 0)$ inside the drift and the square root. The mean obeys the same ODE as for
# OU (the $dW$ term has mean 0), so $E[r_t] = b + (r_0 - b)e^{-at}$ (`sde.cir_mean`, re-derived in Solved
# exercise 3). The variance is
# $$ \operatorname{Var}(r_t) = r_0\frac{\sigma^2}{a}\big(e^{-at} - e^{-2at}\big) + \frac{b\sigma^2}{2a}\big(1 - e^{-at}\big)^2 . $$
# The bond $E[e^{-\int r}]$ has a closed form too (`sde.cir_bond`).

# %%
a_c, b_c, s_c = 0.8, 0.05, 0.10
assert sde.feller_ok(a_c, b_c, s_c) and not sde.feller_ok(a_c, b_c, 0.40)

t, Rc = sde.cir_euler(r0, a_c, b_c, s_c, T_b, 250, 20_000, g)
var_cir = (r0 * s_c**2 / a_c * (np.exp(-a_c * T_b) - np.exp(-2 * a_c * T_b))
           + b_c * s_c**2 / (2 * a_c) * (1 - np.exp(-a_c * T_b)) ** 2)
assert mc.estimate(Rc[:, -1]).contains(sde.cir_mean(r0, a_c, b_c, T_b))
assert mc.estimate((Rc[:, -1] - sde.cir_mean(r0, a_c, b_c, T_b)) ** 2).contains(var_cir)
cir_mc = mc.estimate(np.exp(-np.trapezoid(Rc, t, axis=1)))
print(f"CIR P(0,5): MC {cir_mc}   closed form {sde.cir_bond(r0, a_c, b_c, s_c, T_b):.5f}")
assert cir_mc.contains(sde.cir_bond(r0, a_c, b_c, s_c, T_b))

# Feller holds: (almost) no path ever needs truncating. Feller fails: most paths hit 0.
_, Rbad = sde.cir_euler(r0, a_c, b_c, 0.40, T_b, 250, 20_000, g)
hit_ok, hit_bad = np.mean(Rc.min(axis=1) <= 0), np.mean(Rbad.min(axis=1) <= 0)
print(f"share of paths touching 0:  Feller ok {hit_ok:.4f}   Feller violated {hit_bad:.3f}")
assert hit_ok < 0.001 and hit_bad > 0.5

fig, ax = plt.subplots(1, 2, figsize=(9, 3.2), sharey=True)
ax[0].plot(t, Rc[:6].T, lw=0.8); ax[0].set_title(r"CIR, $2ab \geq \sigma^2$")
ax[1].plot(t, Rbad[:6].T, lw=0.8); ax[1].set_title(r"CIR, $2ab < \sigma^2$: sticks near 0")
for a_ in ax:
    a_.axhline(0, c="k", lw=0.5); a_.set_xlabel("t")
plt.show()

# %% [markdown]
# ## 8. The generator and Dynkin's formula
#
# Apply Ito's formula (Module 4) to $f(X_t)$ for $dX = \mu\,dt + \sigma\,dW$:
# $$ df(X) = \underbrace{\Big(\mu f'(X) + \tfrac12\sigma^2 f''(X)\Big)}_{\mathcal{L}f(X)}dt + \sigma f'(X)\,dW . $$
# The bracket is the **generator** $\mathcal{L}f$: the *expected* rate of change of $f(X)$ right now. The first
# part is ordinary chain rule; the $\tfrac12\sigma^2 f''$ part is the Ito correction (Module 0 §3's curvature).
#
# Integrate from 0 to $T$ and take expectations; the $dW$ integral has mean 0. That is **Dynkin's formula**:
# $$ E[f(X_T)] - f(x_0) = E\Big[\int_0^T \mathcal{L}f(X_s)\,ds\Big] . $$
# It turns a question about the *end* into an integral of something you can often compute in closed form.
#
# **Check on OU with $f(x) = x^2$.** Here $\mathcal{L}f(x) = 2x\,\theta(m - x) + \sigma^2$. Path by path the
# difference $f(X_T) - f(x_0) - \int_0^T \mathcal{L}f\,ds$ is the Ito integral $\int 2X\sigma\,dW$, which has
# mean 0. And both sides of Dynkin can also be computed from `ou_mean` and `ou_var` using $E[X^2] = \text{mean}^2 + \text{var}$.

# %%
def generator(mu, sigma, f, x, t=0.0):
    """L f(x) = mu f'(x) + 1/2 sigma^2 f''(x), with numerical derivatives (Module 0)."""
    return mu(t, x) * calc.derivative(f, x, 1e-4) + 0.5 * sigma(t, x) ** 2 * calc.second_derivative(f, x, 1e-3)

ou_mu = lambda t, x: th * (m_lr - x)
ou_sig = lambda t, x: s_ou
Lf = lambda x: 2 * x * th * (m_lr - x) + s_ou**2
for xx in [-0.02, 0.05, 0.3]:
    assert abs(generator(ou_mu, ou_sig, lambda y: y**2, xx) - Lf(xx)) < 1e-8

T_d = 2.0
t, Xd = sde.ou_exact(x0, th, m_lr, s_ou, T_d, 400, 20_000, g)
gap = Xd[:, -1] ** 2 - x0**2 - np.trapezoid(Lf(Xd), t, axis=1)
assert mc.estimate(gap).contains(0.0)                                 # Dynkin, path-average version

EX2 = lambda s: sde.ou_mean(x0, th, m_lr, s) ** 2 + sde.ou_var(th, s_ou, s)
EX = lambda s: sde.ou_mean(x0, th, m_lr, s)
rhs_int = calc.trapezoid(lambda s: 2 * th * (m_lr * EX(s) - EX2(s)) + s_ou**2, 0, T_d, 40_000)
assert abs((EX2(T_d) - x0**2) - rhs_int) < 1e-9                       # Dynkin, closed-form version

# GBM with f = log: L f = mu - sigma^2/2 is a CONSTANT, so E[log S_T] = log S0 + (mu - sigma^2/2) T exactly
L_log = generator(lambda t, x: mu_s * x, lambda t, x: sig_s * x, np.log, 1.37)
assert abs(L_log - (mu_s - 0.5 * sig_s**2)) < 1e-6
assert mc.estimate(np.log(ST)).contains(np.log(S0) + L_log * T)

# %% [markdown]
# ## 9. The Kolmogorov backward equation
#
# Fix a payoff $f$ and a horizon $T$, and ask: if the process is at $x$ at time $t$, what is the expected
# payoff? Call it
# $$ u(t, x) = E\big[f(X_T) \,\big|\, X_t = x\big] . $$
# Apply Dynkin over a short step $[t, t + h]$: $u(t, x) = E[u(t + h, X_{t+h})] \approx u(t+h, x) + h\,\mathcal{L}u$.
# Rearranged and with $h \to 0$:
# $$ \frac{\partial u}{\partial t} + \mu(x)\frac{\partial u}{\partial x} + \tfrac12\sigma(x)^2 \frac{\partial^2 u}{\partial x^2} = 0, \qquad u(T, x) = f(x). $$
# **An expectation of the future solves a PDE backwards from the payoff.** Read it as "the expected value does
# not drift": its time decay exactly balances the generator. With discounting added, this is the
# Feynman–Kac formula, and for GBM it is the Black–Scholes PDE (Module 7).
#
# **Check on OU with $f(x) = x^2$.** With $\tau = T - t$ the time left, (4)–(5) of §5 give
# $u(t, x) = \big(m + (x - m)e^{-\theta\tau}\big)^2 + \frac{\sigma^2}{2\theta}(1 - e^{-2\theta\tau})$. Plug it into
# the PDE with numerical partial derivatives (Module 0 §3):

# %%
def u_ou(t, x, T=T_d):
    tau = T - t
    return sde.ou_mean(x, th, m_lr, tau) ** 2 + sde.ou_var(th, s_ou, tau)

for (tt, xx) in [(0.0, 0.12), (0.7, -0.01), (1.5, 0.2)]:
    u_t = calc.partial(u_ou, (tt, xx), 0, 1e-4)
    u_x = calc.partial(u_ou, (tt, xx), 1, 1e-4)
    u_xx = calc.second_derivative(lambda y: u_ou(tt, y), xx, 1e-3)
    residual = u_t + th * (m_lr - xx) * u_x + 0.5 * s_ou**2 * u_xx
    assert abs(residual) < 1e-8, (tt, xx, residual)

assert abs(u_ou(T_d, 0.37) - 0.37**2) < 1e-15                         # terminal condition u(T, x) = f(x)
assert mc.estimate(Xd[:, -1] ** 2).contains(u_ou(0.0, x0))            # u(0, x0) is the MC average

# %% [markdown]
# ## Solved exercises
#
# **Exercise 1 (half-life of a rate shock).** A Vasicek rate sits 4% above its long-run level. How long until
# the *expected* gap has halved?
#
# *Solution.* (1) The expected gap is $(x_0 - m)e^{-\theta t}$. (2) Set it equal to half: $e^{-\theta t} = \tfrac12$.
# (3) Take logs: $t_{1/2} = \ln 2 / \theta$. With $\theta = 1.5$ that is about 0.46 years. Note it does not depend
# on the size of the shock or on $\sigma$.

# %%
t_half = np.log(2) / th
gap0 = 0.04
assert abs((sde.ou_mean(m_lr + gap0, th, m_lr, t_half) - m_lr) - gap0 / 2) < 1e-15
assert abs(t_half - 0.4621) < 1e-4

# %% [markdown]
# **Exercise 2 (negative rates under Vasicek).** With $r_0 = 3\%$, $a = 0.5$, $b = 5\%$, $\sigma = 2\%$, what is the
# probability that the rate is negative in 5 years?
#
# *Solution.* (1) $r_5$ is normal with mean $b + (r_0 - b)e^{-5a}$ and variance $\frac{\sigma^2}{2a}(1 - e^{-10a})$.
# (2) $P(r_5 < 0) = N\big(-\text{mean}/\text{sd}\big)$. (3) Numbers: mean ≈ 4.84%, sd ≈ 2.00%, so the probability
# is about 0.8%. CIR with the Feller condition would give exactly 0.

# %%
mean5 = sde.ou_mean(r0, a_v, b_v, T_b); sd5 = np.sqrt(sde.ou_var(a_v, s_v, T_b))
p_neg = norm.cdf(-mean5 / sd5)
print(f"P(r_5 < 0) = {p_neg:.4f}")
assert mc.estimate(R[:, -1] < 0).contains(p_neg)                       # R: the exact Vasicek paths of §6
assert 0.005 < p_neg < 0.012

# %% [markdown]
# **Exercise 3 (the CIR mean from Dynkin).** Show $E[r_t] = b + (r_0 - b)e^{-at}$ for CIR.
#
# *Solution.* (1) Take $f(x) = x$: $f' = 1$, $f'' = 0$, so $\mathcal{L}f(r) = a(b - r)$; the $\sigma\sqrt r$ never
# enters. (2) Dynkin over $[t, t+h]$ and $h \to 0$: $\frac{d}{dt}E[r_t] = a(b - E[r_t])$, an ODE for the mean.
# (3) It is the OU mean ODE, whose solution is the formula above. Check: the formula satisfies the ODE (numerical
# derivative) and starts at $r_0$.

# %%
for s in [0.1, 1.0, 3.0]:
    lhs = calc.derivative(lambda u: sde.cir_mean(r0, a_c, b_c, u), s)
    assert abs(lhs - a_c * (b_c - sde.cir_mean(r0, a_c, b_c, s))) < 1e-10
assert sde.cir_mean(r0, a_c, b_c, 0.0) == r0

# %% [markdown]
# ## Canonical thread
#
# The canonical call (`stochcalc/canonical.py`) lives on a GBM. Module 7 will show that its price is the
# discounted average payoff when the stock's drift is replaced by the risk-free rate $r$ (Module 6 explains why).
# This module contributes the **simulator**: run Euler–Maruyama on $dS = rS\,dt + \sigma S\,dW$ with 50 steps
# and the Monte Carlo price already contains the closed-form value within its standard error.

# %%
c = canonical
_, S_rn = sde.euler_maruyama(lambda t, x: c.r * x, lambda t, x: c.sigma * x, c.S0, c.T, 50, 100_000, g)
call_mc = mc.estimate(np.exp(-c.r * c.T) * np.maximum(S_rn[:, -1] - c.K, 0.0))
print(f"canonical call: Euler MC {call_mc}   closed form {c.closed_form():.5f}")
assert call_mc.contains(c.closed_form())

# %% [markdown]
# ## Summary
#
# * An SDE is an integral equation: ordinary integral of the drift plus Ito integral of the volatility.
# * Euler–Maruyama follows the recipe step by step; on the same Brownian path its error shrinks like $\sqrt{\Delta t}$.
# * Lipschitz coefficients with at most linear growth give exactly one solution; $3x^{2/3}$ shows what goes wrong without it.
# * GBM is lognormal; OU/Vasicek is normal and can be sampled exactly; CIR stays positive (never touches 0 under Feller).
# * Bond prices are average discount factors $E[e^{-\int r}]$, and MC agrees with the Vasicek and CIR formulas.
# * The generator $\mathcal{L}f = \mu f' + \tfrac12\sigma^2 f''$ gives Dynkin's formula and the Kolmogorov backward PDE:
#   expectations solve PDEs. That is the door to Black–Scholes.
#
# **Next:** `exercises/m05.py`, then Module 6.
