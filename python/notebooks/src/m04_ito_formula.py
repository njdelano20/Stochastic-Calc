# %% [markdown]
# # Module 4 — Ito's Formula
#
# **Read alongside:** textbook lessons 13 (expectation and variance), 14 (covariance and sums) and
# 16 (continuous densities). **Calculus needed:** Module 0 §2 (product rule and its corner term, chain
# rule), §3 (second and partial derivatives), §4 (Taylor polynomials) and §7 (integration by parts).
#
# **What this module is for.** Module 3 computed $\int W\,dW$ by a trick with squares. Ito's formula is
# the general rule behind that trick: it tells you how $f(W_t)$, or $f(t, S_t)$ for a stock price $S$,
# changes over a short step. It is the chain rule of ordinary calculus **plus one extra term**,
# $\tfrac12 f''\,dt$, which comes from the Taylor term that refuses to vanish because $dW^2 = dt$.
# With it you can derive the stock-price model (geometric Brownian motion), handle two correlated
# stocks, and see why the average log-return of a stock is below the log of its average price —
# and in Module 7, derive the Black-Scholes equation.
#
# | Idea | Plain meaning | Where it comes back |
# |---|---|---|
# | Ito's formula $df = f'\,dW + \tfrac12 f''\,dt$ | chain rule + curvature correction | everywhere from here on |
# | the table $dW^2 = dt$, $dt\,dW = dt^2 = 0$ | which small terms survive | multi-dimensional Ito, product rule |
# | time-dependent $f(t, W)$ | add $f_t\,dt$; zero $dt$-term ⇔ martingale | the Black-Scholes PDE (M7) |
# | GBM $S_t = S_0e^{\sigma W_t + (\mu - \sigma^2/2)t}$ | the stock model, solved exactly | M5 (SDEs), M7, M8 |
# | correlated BMs, $dW^1dW^2 = \rho\,dt$ | two stocks that move together | baskets, spread options |
# | stochastic product rule | $d(XY) = X\,dY + Y\,dX + dX\,dY$: the corner survives | discounting, change of numéraire (M6) |
# | Ito correction | $E[\log S_T] = \log E[S_T] - \tfrac12\sigma^2T$ | volatility drag, the $-\tfrac12\sigma^2$ in Black-Scholes |
#
# Every `assert` below is a claim. If the notebook runs to the end, every claim held.

# %%
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

from stochcalc import rng, ito, sde, pricing, canonical
from stochcalc import brownian as bm
from stochcalc import calculus as calc
from stochcalc import montecarlo as mc

g = rng(4)
T = 1.0

# %% [markdown]
# ## 1. Deriving Ito's formula: Taylor plus $dW^2 = dt$
#
# Take a smooth $f$ and a Brownian path on a grid of $n$ steps, $dt = T/n$.
#
# (1) **Taylor** (M0 §4) around $W_{t_k}$, step $\Delta W_k$:
# $f(W_{t_{k+1}}) - f(W_{t_k}) = f'(W_{t_k})\Delta W_k + \tfrac12 f''(W_{t_k})(\Delta W_k)^2 + \tfrac16 f'''(\cdot)(\Delta W_k)^3$.
#
# (2) **Add over $k$.** The left side telescopes to $f(W_T) - f(W_0)$. The right side has three sums.
#
# (3) **First sum** $\sum f'(W_{t_k})\Delta W_k$ is a left-point sum: it tends to the Ito integral $\int f'(W)\,dW$ (M3).
#
# (4) **Second sum.** Write $(\Delta W_k)^2 = dt + \big((\Delta W_k)^2 - dt\big)$. The bracket has mean 0 and
# variance $2dt^2$, and the brackets are uncorrelated, so $\sum \tfrac12 f''(W_{t_k})\big((\Delta W_k)^2 - dt\big)$
# has variance of order $n\,dt^2 = T\,dt \to 0$ — the same reason $[W]_T = T$ in M3. What is left is $\sum\tfrac12 f''(W_{t_k})\,dt \to \int\tfrac12 f''(W)\,dt$.
#
# (5) **Third sum.** Each $\lvert\Delta W_k\rvert^3$ is of size $dt^{3/2}$; $n$ of them add to about $T\sqrt{dt} \to 0$.
#
# **Ito's formula:** $\displaystyle f(W_T) = f(W_0) + \int_0^T f'(W_t)\,dW_t + \tfrac12\int_0^T f''(W_t)\,dt$,
# written for short as $df = f'(W)\,dW + \tfrac12 f''(W)\,dt$.
#
# In ordinary calculus step (4) would vanish too — that is the "corner" of M0 §2, a product of two small
# things. Here $(\Delta W)^2$ is as big as $dt$, so it survives. The bookkeeping rule is a multiplication
# table: **$dW\cdot dW = dt$, $dt\cdot dW = 0$, $dt\cdot dt = 0$.**
#
# Watch each sum on one fine path seen at coarser and coarser grids, with $f = e^x$ (so $f = f' = f'' = f'''$):

# %%
n_max = 2**16
t_fine, W_fine = bm.brownian_paths(n_max, T, 1, g)
W_fine = W_fine[0]

print(f"{'n':>6} {'sum f dW':>10} {'sum f dW^2/2':>13} {'sum f dt/2':>11} {'gap (4)':>9} {'sum |dW|^3':>11}")
gap4, cubes = [], []
for n in [2**k for k in range(4, 17, 2)]:
    Wn = W_fine[:: n_max // n]
    dW, dt = np.diff(Wn), T / n
    s1 = np.sum(np.exp(Wn[:-1]) * dW)
    s2 = np.sum(0.5 * np.exp(Wn[:-1]) * dW**2)
    s2dt = np.sum(0.5 * np.exp(Wn[:-1]) * dt)
    gap4.append(abs(s2 - s2dt)); cubes.append(np.sum(np.abs(dW) ** 3))
    print(f"{n:>6} {s1:10.4f} {s2:13.4f} {s2dt:11.4f} {gap4[-1]:9.5f} {cubes[-1]:11.5f}")

lhs = np.exp(W_fine[-1]) - 1.0
assert abs(lhs - (s1 + s2 + np.sum(np.exp(Wn[:-1]) * dW**3 / 6))) < 1e-3   # Taylor to 3rd order, finest grid
assert gap4[-1] < 0.02                                                      # step (4): dW^2 acts like dt
assert cubes[-1] < 0.02 and 8 < cubes[2] / cubes[-1] < 32                   # step (5): ~ sqrt(dt), 256x grid -> /16
# the multiplication table on the finest grid
assert abs(np.sum(dW**2) - T) < 8 * np.sqrt(2 / n_max) * T                  # dW dW = dt
assert abs(np.sum(dt * dW)) < 1e-4 and np.sum(dt * dt * np.ones(n_max)) < 1e-4   # dt dW = 0, dt dt = 0

# %% [markdown]
# ## 2. Path-by-path checks: $x^2$, $e^x$, $\sin x$
#
# For each $f$, compute both sides of Ito's formula on the same path:
#
# | $f$ | $f'$ | $\tfrac12 f''$ | formula |
# |---|---|---|---|
# | $x^2$ | $2x$ | $1$ | $W_T^2 = 2\int W\,dW + T$ (M3 §4) |
# | $e^x$ | $e^x$ | $\tfrac12 e^x$ | $e^{W_T} = 1 + \int e^W dW + \tfrac12\int e^W dt$ |
# | $\sin x$ | $\cos x$ | $-\tfrac12\sin x$ | $\sin W_T = \int\cos W\,dW - \tfrac12\int\sin W\,dt$ |
#
# On 50 paths, the root-mean-square error should shrink as the grid refines (about like $\sqrt{dt}$, from step (4)),
# while the **ordinary chain rule** (dropping the $\tfrac12 f''$ term) stays wrong by a fixed amount.

# %%
funcs = {
    "x^2":   (lambda x: x**2,     lambda x: 2 * x,       lambda x: 2 + 0 * x),
    "e^x":   (np.exp,             np.exp,                np.exp),
    "sin x": (np.sin,             np.cos,                lambda x: -np.sin(x)),
}

def ito_check(f, fp, fpp, n_steps, n_paths=50):
    """RMS error of Ito's formula and of the ordinary chain rule over n_paths paths."""
    tt, WW = bm.brownian_paths(n_steps, T, n_paths, g)
    stoch = ito.ito_integral(fp(WW), WW)[:, -1]
    corr = ito.riemann_dt(0.5 * fpp(WW), tt)[:, -1]
    exact = f(WW[:, -1]) - f(WW[:, 0])
    rms = lambda e: float(np.sqrt(np.mean(e**2)))
    return rms(exact - stoch - corr), rms(exact - stoch)

for name, (f, fp, fpp) in funcs.items():
    e_c, _ = ito_check(f, fp, fpp, 2**6)
    e_f, naive = ito_check(f, fp, fpp, 2**14)
    print(f"f = {name:<6} Ito rms error: n=64 -> {e_c:.4f}, n=16384 -> {e_f:.4f};  chain rule alone: {naive:.3f}")
    assert e_f < 0.05 and e_f < e_c / 4, name        # theory: /16 for a 256x finer grid
    assert naive > 5 * e_f, name                      # the correction is not optional

# for x^2 the error is exactly the quadratic variation minus T (M3), on every path
tt, WW = bm.brownian_paths(1000, T, 5, g)
err = WW[:, -1] ** 2 - 2 * ito.ito_integral(WW, WW)[:, -1] - T
assert np.allclose(err, ito.quadratic_variation(WW) - T, atol=1e-10)

# %% [markdown]
# A picture of the $e^x$ case on the single fine path: Ito's formula tracks $e^{W_t}$; the ordinary
# chain rule $1 + \int e^W dW$ falls behind by $\tfrac12\int e^W dt$.

# %%
ito_part = ito.ito_integral(np.exp(W_fine), W_fine)
corr_part = ito.riemann_dt(0.5 * np.exp(W_fine), t_fine)
fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot(t_fine, np.exp(W_fine), "k", lw=2, label=r"$e^{W_t}$")
ax.plot(t_fine, 1 + ito_part + corr_part, "--", label=r"Ito: $1 + \int e^W dW + \frac12\int e^W dt$")
ax.plot(t_fine, 1 + ito_part, ":", label=r"chain rule only: $1 + \int e^W dW$")
ax.set_xlabel("t"); ax.legend(); ax.set_title("Ito's formula for $e^{W}$, one path")
plt.show()
assert np.max(np.abs(np.exp(W_fine) - 1 - ito_part - corr_part)) < 0.05

# %% [markdown]
# ## 3. Time-dependent functions $f(t, W_t)$
#
# Now $f$ also depends on time. Taylor in both variables (M0 §3, partial derivatives), keeping only
# terms that survive the multiplication table ($dt^2 = 0$, $dt\,dW = 0$, $dW^2 = dt$):
# $$ df = f_t\,dt + f_x\,dW + \tfrac12 f_{xx}\,dW^2 = \big(f_t + \tfrac12 f_{xx}\big)\,dt + f_x\,dW. $$
#
# **Key consequence.** If the $dt$ coefficient $f_t + \tfrac12 f_{xx}$ is zero, then $f(t, W_t) - f(0, 0)$ is a
# pure Ito integral, hence a **martingale** with constant mean (M3 §6). Two examples:
#
# * $f = e^{x - t/2}$: $f_t = -\tfrac12 f$, $f_{xx} = f$, so the $dt$ term is $0$. Hence $E[e^{W_T - T/2}] = 1$.
# * $f = x^3 - 3tx$: $f_t = -3x$, $f_{xx} = 6x$, so the $dt$ term is $0$.
#
# Check the $dt$ coefficient numerically with `calculus.partial`, then the formula path by path.

# %%
examples = {
    "exp(x - t/2)": (lambda t, x: np.exp(x - t / 2), lambda t, x: np.exp(x - t / 2)),
    "x^3 - 3tx":    (lambda t, x: x**3 - 3 * t * x,   lambda t, x: 3 * x**2 - 3 * t),
}
for name, (F, Fx) in examples.items():
    for (t0, x0) in [(0.2, -1.0), (0.5, 0.3), (0.9, 1.5)]:
        f_t = calc.partial(F, (t0, x0), 0)
        f_xx = calc.second_derivative(lambda x: F(t0, x), x0)
        assert abs(f_t + 0.5 * f_xx) < 1e-5, (name, t0, x0)          # zero dt-coefficient
    tt, WW = bm.brownian_paths(2**14, T, 20, g)
    rhs = F(0.0, 0.0) + ito.ito_integral(Fx(tt, WW), WW)[:, -1]       # only the dW part is left
    assert np.sqrt(np.mean((F(T, WW[:, -1]) - rhs) ** 2)) < 0.05, name

ZT = g.standard_normal(200_000) * np.sqrt(T)
assert mc.estimate(np.exp(ZT - T / 2)).contains(1.0)                 # martingale: mean stays at f(0,0) = 1

# %% [markdown]
# ## 4. Geometric Brownian motion, solved by Ito's formula
#
# The stock model is the SDE $dS = \mu S\,dt + \sigma S\,dW$: returns $dS/S$ have mean $\mu\,dt$ and
# noise $\sigma\,dW$. Its solution is $S_t = f(t, W_t)$ with $f(t,x) = S_0\exp\!\big(\sigma x + (\mu - \tfrac12\sigma^2)t\big)$. Check with §3:
#
# (1) $f_x = \sigma f$, $f_{xx} = \sigma^2 f$, $f_t = (\mu - \tfrac12\sigma^2) f$.
#
# (2) $df = \big(f_t + \tfrac12 f_{xx}\big)dt + f_x\,dW = \big(\mu - \tfrac12\sigma^2 + \tfrac12\sigma^2\big)f\,dt + \sigma f\,dW = \mu S\,dt + \sigma S\,dW$. ✓
#
# The $-\tfrac12\sigma^2$ in the exponent is there precisely to cancel Ito's $+\tfrac12\sigma^2$.
#
# Independent check: **Euler's method** builds $S$ step by step from the SDE itself,
# $S_{k+1} = S_k + \mu S_k\,dt + \sigma S_k\,\Delta W_k$, with no formula. Drive it with the **same** $\Delta W$ as
# the exact solution; the gap at $T$ should shrink as the grid refines (`sde.coarsen` views one fine set of
# increments on coarser grids).

# %%
S0, mu, sigma = canonical.S0, canonical.MU, canonical.sigma
Fgbm = lambda t, x: S0 * np.exp(sigma * x + (mu - 0.5 * sigma**2) * t)
for (t0, x0) in [(0.3, -0.4), (0.7, 0.8)]:
    s = Fgbm(t0, x0)
    drift = calc.partial(Fgbm, (t0, x0), 0) + 0.5 * calc.second_derivative(lambda x: Fgbm(t0, x), x0)
    assert abs(drift / s - mu) < 1e-5                                    # step (2): dt-coefficient = mu S
    assert abs(calc.partial(Fgbm, (t0, x0), 1) / s - sigma) < 1e-8       # dW-coefficient = sigma S

n_fine, n_paths = 2**12, 400
dW_fine = g.standard_normal((n_paths, n_fine)) * np.sqrt(T / n_fine)
W_end = dW_fine.sum(axis=1)
S_exact_T = sde.gbm_exact(S0, mu, sigma, T, W_end)
rms_err = {}
for n in [2**4, 2**6, 2**8, 2**10, 2**12]:
    _, S_eu = sde.euler_maruyama(lambda t, x: mu * x, lambda t, x: sigma * x, S0, T, n,
                                 dW=sde.coarsen(dW_fine, n_fine // n))
    rms_err[n] = float(np.sqrt(np.mean((S_eu[:, -1] - S_exact_T) ** 2)))
print("Euler vs exact GBM, rms error at T:", {k: round(v, 4) for k, v in rms_err.items()})
errs = list(rms_err.values())
assert all(a > b for a, b in zip(errs, errs[1:]))                       # monotone in n
assert rms_err[2**4] / rms_err[2**12] > 8                                # strong order 1/2: theory 16
gbm_T = sde.gbm_terminal(S0, mu, sigma, T, 200_000, g)                     # exact draws of S_T, reused in §8
assert mc.estimate(gbm_T).contains(S0 * np.exp(mu * T))

# one path, exact vs Euler on a coarse and a fine grid
t_f = np.linspace(0, T, n_fine + 1)
W_path = np.concatenate([[0.0], np.cumsum(dW_fine[0])])
fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot(t_f, sde.gbm_exact(S0, mu, sigma, t_f, W_path), "k", lw=2, label="exact $S_t$")
for n in [16, 256]:
    tn, S_eu = sde.euler_maruyama(lambda t, x: mu * x, lambda t, x: sigma * x, S0, T, n,
                                  dW=sde.coarsen(dW_fine[:1], n_fine // n))
    ax.plot(tn, S_eu[0], "o-" if n == 16 else "-", ms=3, label=f"Euler, n = {n}")
ax.set_xlabel("t"); ax.legend(); ax.set_title("GBM: Ito's formula solution vs Euler, same dW")
plt.show()

# %% [markdown]
# ## 5. Two correlated Brownian motions
#
# Two stocks rarely move independently. Build correlated Brownian motions from independent ones with
# the **Cholesky factor** $L$ of the correlation matrix $C = \begin{pmatrix}1 & \rho\\ \rho & 1\end{pmatrix}$:
# $L = \begin{pmatrix}1 & 0\\ \rho & \sqrt{1-\rho^2}\end{pmatrix}$ satisfies $LL^\top = C$, so
# $(dW^1, dW^2) = L\,(dB^1, dB^2)$ has $dW^1\,dW^2 = \rho\,dt$ (M3 §2).
#
# **Two-dimensional Ito.** Taylor in two variables, keeping $dX^2$, $dX\,dY$ and $dY^2$:
# $$ df(X, Y) = f_x\,dX + f_y\,dY + \tfrac12 f_{xx}\,dX^2 + f_{xy}\,dX\,dY + \tfrac12 f_{yy}\,dY^2 . $$
# Example: $f = e^{W^1 - W^2}$. Here $f_x = f$, $f_y = -f$, $f_{xx} = f_{yy} = f$, $f_{xy} = -f$, so
# $df = f\,dW^1 - f\,dW^2 + (\tfrac12 - \rho + \tfrac12) f\,dt$. The $dt$ part grows the mean:
# $E[f_T] = e^{(1-\rho)T}$. (Check by lesson 14: $W^1_T - W^2_T$ is normal with variance $2(1-\rho)T$, and $E e^{N(0,v)} = e^{v/2}$.)

# %%
rho = 0.7
L = np.linalg.cholesky(np.array([[1.0, rho], [rho, 1.0]]))
assert np.allclose(L @ L.T, [[1, rho], [rho, 1]])
assert abs(L[1, 0] - rho) < 1e-12 and abs(L[1, 1] - np.sqrt(1 - rho**2)) < 1e-12

def correlated_paths(n_steps, n_paths):
    dB = g.standard_normal((n_paths, n_steps, 2)) * np.sqrt(T / n_steps)
    dW = dB @ L.T
    W = np.concatenate([np.zeros((n_paths, 1, 2)), np.cumsum(dW, axis=1)], axis=1)
    return np.linspace(0, T, n_steps + 1), W[..., 0], W[..., 1]

tc, W1, W2 = correlated_paths(500, 4000)
assert mc.estimate(ito.quadratic_variation(W2)).contains(T)
assert mc.estimate(ito.cross_variation(W1, W2)).contains(rho * T)          # dW1 dW2 = rho dt
fT = np.exp(W1[:, -1] - W2[:, -1])
assert mc.estimate(fT).contains(np.exp((1 - rho) * T))

# path by path on a fine grid
tc, V1, V2 = correlated_paths(2**13, 20)
F = np.exp(V1 - V2)
rhs = 1 + ito.ito_integral(F, V1)[:, -1] - ito.ito_integral(F, V2)[:, -1] + (1 - rho) * ito.riemann_dt(F, tc)[:, -1]
assert np.sqrt(np.mean((F[:, -1] - rhs) ** 2)) < 0.05

# %% [markdown]
# ## 6. The stochastic product rule
#
# For two processes $X, Y$ on a grid, the rectangle of M0 §2 gives an **exact** identity:
# $$ X_{k+1}Y_{k+1} - X_kY_k = X_k\,\Delta Y_k + Y_k\,\Delta X_k + \Delta X_k\,\Delta Y_k . $$
# In ordinary calculus the corner $\Delta X\Delta Y$ vanishes in the limit. If both $X$ and $Y$ have a $dW$ part,
# it does not: $d(XY) = X\,dY + Y\,dX + dX\,dY$.
#
# Example: two correlated stocks $dS^i = \mu_i S^i dt + \sigma_i S^i dW^i$. The corner is
# $dS^1dS^2 = \sigma_1\sigma_2 S^1S^2\,dW^1dW^2 = \rho\sigma_1\sigma_2 S^1S^2\,dt$, so
# $d(S^1S^2) = S^1S^2\big[(\mu_1 + \mu_2 + \rho\sigma_1\sigma_2)\,dt + \sigma_1dW^1 + \sigma_2dW^2\big]$ and
# $E[S^1_TS^2_T] = S^1_0S^2_0\,e^{(\mu_1+\mu_2+\rho\sigma_1\sigma_2)T}$ — bigger than $E[S^1_T]E[S^2_T]$ when $\rho > 0$.
#
# When one factor is smooth, the corner is zero. **Discounting** is the main case:
# $d(e^{-rt}S_t) = e^{-rt}(dS - rS\,dt)$ — no extra term, because $e^{-rt}$ has no $dW$ part.

# %%
mu1, s1, mu2, s2 = 0.08, 0.25, 0.05, 0.15
tc, V1, V2 = correlated_paths(2**12, 50)
X = sde.gbm_exact(1.0, mu1, s1, tc, V1)
Y = sde.gbm_exact(1.0, mu2, s2, tc, V2)
dX, dY = np.diff(X, axis=1), np.diff(Y, axis=1)
corner = np.sum(dX * dY, axis=1)
assert np.allclose(X[:, -1] * Y[:, -1] - 1.0,
                   np.sum(X[:, :-1] * dY + Y[:, :-1] * dX, axis=1) + corner, atol=1e-10)   # exact on the grid
corner_theory = ito.riemann_dt(rho * s1 * s2 * X * Y, tc)[:, -1]
assert np.sqrt(np.mean((corner - corner_theory) ** 2)) < 0.005                 # dX dY -> rho s1 s2 XY dt

tc_, U1, U2 = correlated_paths(1, 400_000)                                     # one step: exact terminal values
XY_T = sde.gbm_exact(1.0, mu1, s1, T, U1[:, -1]) * sde.gbm_exact(1.0, mu2, s2, T, U2[:, -1])
assert mc.estimate(XY_T).contains(np.exp((mu1 + mu2 + rho * s1 * s2) * T))

r = canonical.r
disc = np.exp(-r * tc)
dD = np.diff(disc)
assert np.max(np.abs(np.sum(dD * dX, axis=1))) < 1e-3          # smooth factor: the corner vanishes (~ dt)

fig, ax = plt.subplots(figsize=(6, 3.2))
ax.plot(tc, np.concatenate([[0.0], np.cumsum(dX[0] * dY[0])]), label=r"running $\sum \Delta X\,\Delta Y$")
ax.plot(tc, ito.riemann_dt(rho * s1 * s2 * X[:1] * Y[:1], tc)[0], "--", label=r"$\int \rho\sigma_1\sigma_2 XY\,dt$")
ax.set_xlabel("t"); ax.legend(); ax.set_title("The corner term of the product rule does not vanish")
plt.show()

# %% [markdown]
# ## 7. Integration by parts
#
# Integrate the product rule from 0 to $T$ and rearrange (compare M0 §7):
# $$ \int_0^T X\,dY = X_TY_T - X_0Y_0 - \int_0^T Y\,dX - [X, Y]_T , $$
# where $[X,Y]_T = \int dX\,dY$ is the cross variation. Three cases:
#
# * $X = Y = W$: $\int W\,dW = W_T^2 - \int W\,dW - T$, so $\int W\,dW = \tfrac12(W_T^2 - T)$ — Module 3 again.
# * $X = W^1$, $Y = W^2$ correlated: taking expectations (Ito integrals have mean 0) gives $E[W^1_TW^2_T] = \rho T$.
# * $X = t$, $Y = W$: $[t, W] = 0$, so $\int t\,dW = TW_T - \int W\,dt$ (M3 §7).

# %%
tc, W1, W2 = correlated_paths(500, 4000)
lhs = ito.ito_integral(W1, W2)[:, -1]
rhs = W1[:, -1] * W2[:, -1] - ito.ito_integral(W2, W1)[:, -1] - ito.cross_variation(W1, W2)
assert np.allclose(lhs, rhs, atol=1e-10)                              # exact on the grid
assert mc.estimate(lhs).contains(0.0)
assert mc.estimate(W1[:, -1] * W2[:, -1]).contains(rho * T)

# %% [markdown]
# ## 8. The Ito correction: why $E[\log S_T] \ne \log E[S_T]$
#
# Apply Ito to $\log S$ with $f(s) = \log s$, $f' = 1/s$, $f'' = -1/s^2$, and $(dS)^2 = \sigma^2S^2\,dt$:
#
# (1) $d\log S = \frac{dS}{S} - \frac12\frac{(dS)^2}{S^2} = \mu\,dt + \sigma\,dW - \tfrac12\sigma^2\,dt$.
#
# (2) So $E[\log S_T] = \log S_0 + (\mu - \tfrac12\sigma^2)T$, while $E[S_T] = S_0e^{\mu T}$ gives $\log E[S_T] = \log S_0 + \mu T$.
#
# (3) The gap is $\tfrac12\sigma^2 T$: **volatility drag**. Adding up simple returns $\sum \Delta S/S$ overstates the
# log return by about half the sum of squared returns. The typical (median) path grows at $\mu - \tfrac12\sigma^2$,
# below the mean, so more than half of all paths end below $E[S_T]$: $P(S_T < E S_T) = \Phi(\tfrac12\sigma\sqrt T)$.

# %%
logS = np.log(gbm_T)
assert mc.estimate(logS).contains(np.log(S0) + (mu - 0.5 * sigma**2) * T)    # (2)
assert not mc.estimate(logS).contains(np.log(S0) + mu * T)                     # the naive guess fails
below = (gbm_T < S0 * np.exp(mu * T)).astype(float)
assert mc.estimate(below).contains(norm.cdf(0.5 * sigma * np.sqrt(T)))         # (3)

# path by path: sum of simple returns minus log return = sigma^2 T / 2
tq, Wq = bm.brownian_paths(2**12, T, 200, g)
Sq = sde.gbm_exact(S0, mu, sigma, tq, Wq)
simple = np.sum(np.diff(Sq, axis=1) / Sq[:, :-1], axis=1)
drag = simple - np.log(Sq[:, -1] / S0)
assert np.sqrt(np.mean((drag - 0.5 * sigma**2 * T) ** 2)) < 0.002

fig, ax = plt.subplots(figsize=(6, 3.2))
ax.hist(gbm_T, bins=120, density=True, alpha=0.5)
ax.axvline(S0 * np.exp(mu * T), color="C1", label=r"mean $S_0e^{\mu T}$")
ax.axvline(S0 * np.exp((mu - 0.5 * sigma**2) * T), color="C2", ls="--", label=r"median $S_0e^{(\mu-\sigma^2/2)T}$")
ax.set_xlim(40, 220); ax.legend(); ax.set_title("$S_T$ is skewed: the mean sits above the median")
plt.show()

# %% [markdown]
# ## 9. Solved exercises
#
# **Exercise 1.** Use Ito's formula to find $E[W_T^4]$.
#
# *Solution.* (1) $f = x^4$: $f' = 4x^3$, $f'' = 12x^2$, so $d(W^4) = 4W^3\,dW + 6W^2\,dt$.
# (2) Take expectations; the Ito integral has mean 0: $E[W_T^4] = 6\int_0^T E[W_t^2]\,dt = 6\int_0^T t\,dt = 3T^2$.
# (Matches the normal fourth moment $3\sigma^4$ with $\sigma^2 = T$.)

# %%
T2 = 2.0
W_T2 = g.standard_normal(400_000) * np.sqrt(T2)
assert mc.estimate(W_T2**4).contains(3 * T2**2)
assert abs(calc.trapezoid(lambda t: 6 * t, 0, T2) - 3 * T2**2) < 1e-9          # step (2) integral

# %% [markdown]
# **Exercise 2.** Find the dynamics of $Y = S^2$ for GBM, and $E[S_T^2]$, $\mathrm{Var}(S_T)$.
#
# *Solution.* (1) $f = s^2$: $dY = 2S\,dS + (dS)^2 = 2S(\mu S\,dt + \sigma S\,dW) + \sigma^2S^2\,dt = (2\mu + \sigma^2)Y\,dt + 2\sigma Y\,dW$.
# (2) $Y$ is itself a GBM with drift $2\mu + \sigma^2$, so $E[S_T^2] = S_0^2e^{(2\mu+\sigma^2)T}$.
# (3) $\mathrm{Var}(S_T) = E[S_T^2] - (E S_T)^2 = S_0^2e^{2\mu T}(e^{\sigma^2T} - 1)$ (lesson 13).

# %%
ES2 = S0**2 * np.exp((2 * mu + sigma**2) * T)
assert mc.estimate(gbm_T**2).contains(ES2)
assert mc.estimate((gbm_T - S0 * np.exp(mu * T)) ** 2).contains(ES2 - S0**2 * np.exp(2 * mu * T))

# %% [markdown]
# **Exercise 3.** Let $X_t = e^{-\theta t}\int_0^t e^{\theta s}\,dW_s$. Show $dX = -\theta X\,dt + dW$ and find $\mathrm{Var}(X_T)$.
#
# *Solution.* (1) Product rule with the smooth factor $e^{-\theta t}$ and $Z_t = \int_0^t e^{\theta s}dW_s$
# (so $dZ = e^{\theta t}dW$): $dX = -\theta e^{-\theta t}Z\,dt + e^{-\theta t}e^{\theta t}dW + 0 = -\theta X\,dt + dW$.
# (2) Isometry (M3 §5): $\mathrm{Var}(X_T) = e^{-2\theta T}\int_0^T e^{2\theta s}ds = \frac{1 - e^{-2\theta T}}{2\theta}$.
# This $X$ is the Ornstein–Uhlenbeck process of Module 5. Check (1) against Euler driven by the same $dW$, and (2) by Monte Carlo.

# %%
theta = 2.0
n_ou = 2**10
tt, WW = bm.brownian_paths(n_ou, T, 4000, g)
X_int = np.exp(-theta * tt) * ito.ito_integral(np.exp(theta * tt) * np.ones_like(WW), WW)
_, X_eu = sde.euler_maruyama(lambda t, x: -theta * x, lambda t, x: np.ones_like(x), 0.0, T, n_ou,
                             dW=np.diff(WW, axis=1))
assert np.sqrt(np.mean((X_int[:, -1] - X_eu[:, -1]) ** 2)) < 0.01             # (1): same process
grid_var = np.exp(-2 * theta * T) * np.sum(np.exp(2 * theta * tt[:-1])) * (T / n_ou)   # isometry on the grid
assert abs(grid_var - (1 - np.exp(-2 * theta * T)) / (2 * theta)) < 2 * theta * T / n_ou   # -> (2) as dt -> 0
assert mc.estimate(X_int[:, -1] ** 2).contains(grid_var)                       # (2)

# %% [markdown]
# ## Canonical thread: Ito's formula on the option price
#
# Let $C(t, S)$ be the Black-Scholes price of the canonical call with time $T - t$ left. Under the
# risk-neutral measure (Module 6) the stock is $dS = rS\,dt + \sigma S\,dW$, and the **discounted** price
# $e^{-rt}C(t, S_t)$ must be a martingale (M3: a fair game has no drift). Ito's formula plus the product
# rule with the smooth factor $e^{-rt}$ give its $dt$ coefficient:
# $$ e^{-rt}\Big(C_t + rS\,C_S + \tfrac12\sigma^2S^2C_{SS} - rC\Big). $$
# Setting it to zero **is** the Black-Scholes PDE, which Module 7 solves. Check numerically that the
# formula price makes it zero, at several $(t, S)$, and that $C(0, S_0)$ is the canonical price.

# %%
p = canonical.PARAMS
C = lambda t, s: pricing.bs_call(s, p["K"], p["r"], p["sigma"], p["T"] - t)
for (t0, s0) in [(0.0, 100.0), (0.3, 85.0), (0.6, 120.0), (0.9, 101.0)]:
    C_t = calc.partial(C, (t0, s0), 0)
    C_S = calc.partial(C, (t0, s0), 1)
    C_SS = calc.second_derivative(lambda s: C(t0, s), s0, h=1e-2)
    resid = C_t + p["r"] * s0 * C_S + 0.5 * p["sigma"] ** 2 * s0**2 * C_SS - p["r"] * C(t0, s0)
    assert abs(resid) < canonical.TOL, (t0, s0, resid)
    gk = pricing.bs_greeks(s0, p["K"], p["r"], p["sigma"], p["T"] - t0)         # same check with exact Greeks
    exact_resid = gk["theta"] + p["r"] * s0 * gk["delta"] + 0.5 * p["sigma"] ** 2 * s0**2 * gk["gamma"] - p["r"] * C(t0, s0)
    assert abs(exact_resid) < 1e-10
assert abs(C(0.0, p["S0"]) - canonical.closed_form()) < 1e-12

# %% [markdown]
# ## Summary
#
# * Ito's formula is Taylor's theorem with the rule $dW^2 = dt$: $df = f'\,dW + \tfrac12 f''\,dt$,
#   and for $f(t, W)$ add $f_t\,dt$. A zero $dt$ coefficient means a martingale.
# * It holds path by path; dropping the $\tfrac12 f''$ term leaves an error that does not shrink.
# * GBM $S_0e^{\sigma W + (\mu - \sigma^2/2)t}$ solves $dS = \mu S\,dt + \sigma S\,dW$; Euler converges to it.
# * Correlated BMs via Cholesky have $dW^1dW^2 = \rho\,dt$; two-variable Ito keeps the $f_{xy}\,dX\,dY$ term.
# * Product rule $d(XY) = X\,dY + Y\,dX + dX\,dY$: the corner survives unless one factor is smooth.
# * $E[\log S_T] = \log E[S_T] - \tfrac12\sigma^2T$: volatility drag, the median below the mean.
# * The Black-Scholes PDE is "the discounted option price has no drift."
#
# **Next:** `exercises/m04.py`, then Module 5 (stochastic differential equations).
