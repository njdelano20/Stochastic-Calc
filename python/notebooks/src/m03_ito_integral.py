# %% [markdown]
# # Module 3 — The Ito Integral
#
# **Read alongside:** textbook lessons 13 (expectation and variance), 14 (covariance and sums) and
# 19 (averages: LLN and CLT). **Calculus needed:** Module 0 §5 (the definite integral as a limit of
# left / right / midpoint sums), §7 (integration by parts) and §8 (the $dW^2$ preview).
#
# **What this module is for.** A trader who holds $H_t$ shares of a stock that moves by $dW_t$ gains
# $H_t\,dW_t$ over a short step. Add those gains up and you get $\int_0^T H_t\,dW_t$, the **Ito integral**:
# the profit of a trading strategy. Ordinary calculus cannot define it, because a Brownian path is too
# rough: its length is infinite. What saves us is that its *squared* steps add up to something finite and
# non-random, $T$. This module measures both facts on simulated paths, then builds the integral as a
# limit of left-point sums and checks its three key properties: mean zero, the Ito isometry, and the
# martingale property.
#
# | Idea | Plain meaning | Where it comes back |
# |---|---|---|
# | total variation | the length of the path: $\sum \lvert \Delta W\rvert$ | why ordinary calculus fails (§1) |
# | quadratic variation $[W]_T = T$ | squared steps add up to the elapsed time | the rule $dW^2 = dt$ in Ito's formula (M4) |
# | cross variation | $\sum \Delta W^1 \Delta W^2$; 0 if independent, $\rho T$ if correlated | multi-dimensional Ito (M4) |
# | Ito integral $\int H\,dW$ | left-point sums: hold $H$ decided *before* the move | hedging P&L (M7), SDEs (M5) |
# | Stratonovich integral | midpoint sums; obeys ordinary calculus, but peeks ahead | why finance uses Ito |
# | Ito isometry | $E[(\int H\,dW)^2] = E[\int H^2\,dt]$ | variance of any hedging error |
# | martingale property | expected future gains are zero given today's information | risk-neutral pricing (M6, M7) |
#
# Every `assert` below is a claim. If the notebook runs to the end, every claim held.

# %%
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

from stochcalc import rng, ito, canonical
from stochcalc import brownian as bm
from stochcalc import montecarlo as mc

g = rng(3)

# %% [markdown]
# ## 1. Total variation blows up; quadratic variation settles at $T$
#
# Cut $[0, T]$ into $n$ steps of size $dt = T/n$ and look at the steps $\Delta W_k = W_{t_{k+1}} - W_{t_k}$.
#
# * **Total variation** $\sum_k \lvert\Delta W_k\rvert$ is the length of the path (vertical distance travelled).
# * **Quadratic variation** $\sum_k (\Delta W_k)^2$ adds up the *squared* steps.
#
# Each step is $N(0, dt)$, so $\lvert\Delta W_k\rvert$ is about $\sqrt{dt}$ in size. Two short calculations:
#
# (1) $E\sum\lvert\Delta W_k\rvert = n \cdot \sqrt{2/\pi}\sqrt{dt} = \sqrt{2nT/\pi}$, which grows like $\sqrt n$: **infinite length** in the limit.
#
# (2) $E\sum(\Delta W_k)^2 = n \cdot dt = T$ and $\mathrm{Var}\sum(\Delta W_k)^2 = n\cdot 2dt^2 = 2T^2/n \to 0$:
# the sum stops being random. **$[W]_T = T$ on every path.** (Variance of a sum of independent pieces
# is the sum of variances — lesson 14.)
#
# A smooth curve is the opposite: finite length, and squared steps that add to zero (M0 §8).
#
# We simulate ONE very fine path and look at it through coarser and coarser grids (every 2nd point,
# every 4th, ...), so all the numbers below belong to the same path.

# %%
T = 1.0
n_max = 2**16
t_fine, W_fine = bm.brownian_paths(n_max, T, 1, g)
W_fine = W_fine[0]

ns = [2**k for k in range(4, 17, 2)]
tv, qv = [], []
for n in ns:
    Wn = W_fine[:: n_max // n]                       # the same path seen on an n-step grid
    tv.append(float(ito.total_variation(Wn)))
    qv.append(float(ito.quadratic_variation(Wn)))
    print(f"n = {n:>6}   total variation = {tv[-1]:8.3f}  (theory ~ {np.sqrt(2 * n * T / np.pi):7.2f})"
          f"   quadratic variation = {qv[-1]:.4f}")

# length grows like sqrt(n): 256 times more points -> about 16 times longer
ratio = tv[-1] / tv[2]                               # n = 65536 vs n = 256
assert 12 < ratio < 20, ratio                        # single path; each TV has ~5% relative noise at n = 256
# quadratic variation at the finest grid: within 8 standard deviations sqrt(2/n) T of T
assert abs(qv[-1] - T) < 8 * np.sqrt(2 / n_max) * T, qv[-1]

# %% [markdown]
# One path proves little, so repeat on 8,000 independent paths with $n = 512$ and compare averages
# with the formulas (1) and (2). The spread of the quadratic variation across paths should be
# $\sqrt{2/n}\,T \approx 0.0625$: small, and shrinking as $n$ grows.

# %%
n = 512
t, W = bm.brownian_paths(n, T, 8000, g)
TV = ito.total_variation(W)
QV = ito.quadratic_variation(W)
assert mc.estimate(TV).contains(np.sqrt(2 * n * T / np.pi))      # (1)
assert mc.estimate(QV).contains(T)                               # (2): mean T
assert mc.estimate((QV - T) ** 2).contains(2 * T**2 / n)         # (2): variance 2T^2/n
print(f"spread of QV across paths: {QV.std():.4f}   theory sqrt(2/n) = {np.sqrt(2 / n):.4f}")

# a smooth path for contrast: sin(2 pi t) goes up 1, down 2, up 1 -> length 4, and squared steps -> 0
smooth = np.sin(2 * np.pi * np.linspace(0, T, n_max + 1))
assert abs(ito.total_variation(smooth) - 4.0) < 1e-6
assert ito.quadratic_variation(smooth) < 1e-3

fig, ax = plt.subplots(figsize=(6, 3.5))
ax.loglog(ns, tv, "o-", label="total variation (one path)")
ax.loglog(ns, qv, "s-", label="quadratic variation (same path)")
ax.loglog(ns, np.sqrt(2 * np.array(ns) * T / np.pi), "k:", label=r"$\sqrt{2nT/\pi}$")
ax.axhline(T, color="gray", lw=0.8)
ax.set_xlabel("number of steps n"); ax.set_title("Brownian path: infinite length, finite squared length")
ax.legend(); plt.show()

# %% [markdown]
# ## 2. Cross variation: independent paths → 0, correlated paths → $\rho T$
#
# For two paths, the **cross variation** is $\sum_k \Delta W^1_k\,\Delta W^2_k$. If $W^1, W^2$ are
# independent, each product has mean 0 and variance $dt^2$, so the sum has mean 0 and variance
# $n\,dt^2 = T^2/n \to 0$: **$[W^1, W^2]_T = 0$**, written $dW^1\,dW^2 = 0$.
#
# If instead $W^2 = \rho W^1 + \sqrt{1-\rho^2}\,B$ with $B$ independent of $W^1$, then
# $\Delta W^1\Delta W^2 = \rho(\Delta W^1)^2 + \sqrt{1-\rho^2}\,\Delta W^1\Delta B$, which adds up to
# $\rho T + 0$. So $dW^1\,dW^2 = \rho\,dt$ — the rule Module 4 uses for two correlated stocks.

# %%
_, B = bm.brownian_paths(n, T, 8000, g)            # independent of W
CV = ito.cross_variation(W, B)
assert mc.estimate(CV).contains(0.0)
assert mc.estimate(CV**2).contains(T**2 / n)       # variance T^2/n

rho = 0.6
W2 = rho * W + np.sqrt(1 - rho**2) * B
assert mc.estimate(ito.cross_variation(W, W2)).contains(rho * T)

# path by path on the finest grid: |cross variation| within 8 standard deviations T/sqrt(n)
_, B_fine = bm.brownian_paths(n_max, T, 1, g)
assert abs(ito.cross_variation(W_fine, B_fine[0])) < 8 * T / np.sqrt(n_max)

# %% [markdown]
# ## 3. The Ito integral for simple strategies
#
# A **simple** strategy changes its position only at a few trading dates $0 = s_0 < s_1 < \dots < s_m = T$,
# and the position $H_j$ held over $[s_j, s_{j+1})$ may depend on everything seen up to $s_j$ — but not after.
# Its gain is a plain finite sum:
# $$ \int_0^T H\,dW = \sum_{j} H_j\,(W_{s_{j+1}} - W_{s_j}). $$
#
# Example: a contrarian who holds $+1$ share whenever the price is at or below its start, $-1$ when above.
# Two facts follow from "decided before the move":
#
# (1) **mean zero**: $E[H_j \Delta W_j] = E[H_j]\,E[\Delta W_j] = 0$, since $H_j$ is independent of the next step.
#
# (2) **isometry**: cross terms $E[H_iH_j\Delta W_i\Delta W_j]$ ($i<j$) vanish the same way, and the
# squares give $E[H_j^2]\,\Delta s_j$. So $E[(\int H\,dW)^2] = \sum_j E[H_j^2]\Delta s_j = T$ here, since $H_j^2 = 1$.
#
# On the fine grid the same strategy is a step function, and `ito.ito_integral` gives the same number.

# %%
m = 8                                           # trading dates
block = n // m
Ws = W[:, ::block]                              # the price at the trading dates, shape (paths, m+1)
Hj = np.where(Ws[:, :-1] <= 0, 1.0, -1.0)       # decided at s_j from W_{s_j} only
gain_simple = np.sum(Hj * np.diff(Ws, axis=1), axis=1)

H_fine = np.repeat(Hj, block, axis=1)           # the same position at every fine step
H_fine = np.concatenate([H_fine, H_fine[:, -1:]], axis=1)   # last column is never used
gain_grid = ito.ito_integral(H_fine, W)[:, -1]
assert np.allclose(gain_simple, gain_grid, atol=1e-10)      # one definition, two ways of computing it

assert mc.estimate(gain_simple).contains(0.0)               # (1)
assert mc.estimate(gain_simple**2).contains(T)              # (2)

# %% [markdown]
# **What goes wrong if you peek.** Let $H_j = \mathrm{sign}(W_{s_{j+1}} - W_{s_j})$: always on the right side
# of the next move. The gain is $\sum_j \lvert\Delta W_j\rvert$, with mean $m\sqrt{2\Delta s/\pi} > 0$:
# money from nothing. The Ito integral forbids this by evaluating $H$ at the **left** end of each step.

# %%
peek = np.sum(np.abs(np.diff(Ws, axis=1)), axis=1)
ds = T / m
assert mc.estimate(peek).contains(m * np.sqrt(2 * ds / np.pi))
assert not mc.estimate(peek).contains(0.0)

# %% [markdown]
# ## 4. General integrands: $\int_0^T W\,dW = \tfrac12(W_T^2 - T)$
#
# For an integrand that changes continuously, such as $H_t = W_t$, use left-point sums on finer and
# finer grids: $I^{(n)} = \sum_k W_{t_k}\,\Delta W_k$. Ordinary calculus would say
# $\int W\,dW = \tfrac12 W_T^2$. It is wrong here, and the algebra shows exactly why:
#
# (1) For any numbers, $b^2 - a^2 = 2a(b-a) + (b-a)^2$. With $a = W_{t_k}$, $b = W_{t_{k+1}}$:
# $W_{t_{k+1}}^2 - W_{t_k}^2 = 2W_{t_k}\Delta W_k + (\Delta W_k)^2$.
#
# (2) Add over $k$; the left side telescopes to $W_T^2 - W_0^2 = W_T^2$:
# $W_T^2 = 2\sum_k W_{t_k}\Delta W_k + \sum_k(\Delta W_k)^2$.
#
# (3) So $\sum_k W_{t_k}\Delta W_k = \tfrac12\big(W_T^2 - \sum_k(\Delta W_k)^2\big)$ **exactly**, on every grid.
#
# (4) By §1, $\sum(\Delta W_k)^2 \to T$. Hence $\int_0^T W\,dW = \tfrac12(W_T^2 - T)$.
#
# The $-\tfrac12 T$ is the corner term from M0 §2 that refused to vanish.
#
# **Stratonovich** uses the midpoint (average of the two ends): $\sum_k \tfrac12(W_{t_k} + W_{t_{k+1}})\Delta W_k
# = \tfrac12\sum_k (W_{t_{k+1}}^2 - W_{t_k}^2) = \tfrac12 W_T^2$ — ordinary calculus is back, but each term
# uses $W_{t_{k+1}}$, which a trader does not know yet. The gap between the two is $\tfrac12[W]_T = \tfrac12 T$.

# %%
I_ito = ito.ito_integral(W, W)[:, -1]
I_str = ito.stratonovich_integral(W, W)[:, -1]
WT = W[:, -1]
assert np.allclose(I_ito, 0.5 * (WT**2 - QV), atol=1e-10)          # step (3), exact on the grid
assert np.allclose(I_str, 0.5 * WT**2, atol=1e-10)                 # Stratonovich telescopes
assert np.allclose(I_str - I_ito, 0.5 * QV, atol=1e-10)            # the gap is half the QV

# step (4) on the single fine path: the error equals (T - QV)/2, which shrinks as the grid refines
errs = []
for n_ in ns:
    Wn = W_fine[:: n_max // n_]
    errs.append(abs(ito.ito_integral(Wn, Wn)[-1] - 0.5 * (Wn[-1] ** 2 - T)))
print("error of left sums vs (W_T^2 - T)/2:", np.round(errs, 5))
assert errs[-1] < 4 * np.sqrt(2 / n_max) * T                       # half of an 8-sd QV bound

# %% [markdown]
# Plot the running integral $I_t = \int_0^t W\,dW$ against $\tfrac12(W_t^2 - t)$ and against the
# "ordinary calculus" guess $\tfrac12 W_t^2$. The first two lie on top of each other; the guess drifts
# away by $t/2$.

# %%
I_run = ito.ito_integral(W_fine, W_fine)
fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot(t_fine, I_run, lw=2, label=r"left sums $\int_0^t W\,dW$")
ax.plot(t_fine, 0.5 * (W_fine**2 - t_fine), "--", label=r"$\frac12(W_t^2 - t)$")
ax.plot(t_fine, 0.5 * W_fine**2, ":", label=r"$\frac12 W_t^2$ (ordinary calculus)")
ax.set_xlabel("t"); ax.set_title(r"$\int W\,dW$: Ito vs the ordinary-calculus guess"); ax.legend()
plt.show()
assert np.max(np.abs(I_run - 0.5 * (W_fine**2 - t_fine))) < 0.02   # whole running path, not just T

# %% [markdown]
# ## 5. The Ito isometry: $E\big[(\int H\,dW)^2\big] = E\big[\int H^2\,dt\big]$
#
# The argument of §3 works for any left-point sum: cross terms have mean zero, and each square
# contributes $E[H_{t_k}^2]\,dt$. So the **variance of an Ito integral is the expected integral of the
# squared position**. ("Isometry" = it preserves size: random-variable size on the left, path size on the right.)
#
# Three integrands, each against its exact grid value $\sum_k E[H_{t_k}^2]\,dt$ (so no discretisation bias
# hides in the comparison), and that grid value against the continuous-time limit:
#
# * $H = W$: $E[W_t^2] = t$, so $E[\int W^2 dt] = \int_0^T t\,dt = T^2/2$.
# * $H = \cos W$: $E[\cos^2 W_t] = \tfrac12(1 + e^{-2t})$ (from $\cos^2 = \tfrac12(1+\cos 2x)$ and $E\cos(aW_t) = e^{-a^2t/2}$).
# * $H = \mathbf 1\{W > 0\}$: $E[H^2] = P(W_t > 0) = \tfrac12$ for $t > 0$, so the answer is $T/2$.

# %%
tk = t[:-1]                                     # left points
dt = T / n
cases = {
    "W":       (W,                    np.sum(tk) * dt,                                T**2 / 2),
    "cos W":   (np.cos(W),            np.sum(0.5 * (1 + np.exp(-2 * tk))) * dt,       T / 2 + (1 - np.exp(-2 * T)) / 4),
    "1{W>0}":  ((W > 0).astype(float), np.sum(np.where(tk > 0, 0.5, 0.0)) * dt,      T / 2),
}
for name, (H, grid_exact, limit) in cases.items():
    I = ito.ito_integral(H, W)[:, -1]
    est = mc.estimate(I**2)
    print(f"H = {name:<7} E[I^2] = {est}   grid value = {grid_exact:.5f}   limit = {limit:.5f}")
    assert est.contains(grid_exact), name                 # isometry
    assert abs(grid_exact - limit) < 2 * dt, name         # the grid value -> the integral as dt -> 0
    assert mc.estimate(I).contains(0.0), name             # and mean zero

# %% [markdown]
# ## 6. Zero mean and the martingale property
#
# $I_t = \int_0^t H\,dW$ is a **martingale**: given everything known at time $s$, the expected value of
# $I_T$ is $I_s$. In trading words: future gains from a strategy decided step by step have expected
# value zero, *whatever you know today*. (Module 1 met this on coin trees.)
#
# A conditional expectation is hard to see directly, but "$E[I_T - I_s \mid \text{past}] = 0$" has a
# checkable consequence: $I_T - I_s$ is uncorrelated with **every** quantity $Y$ known at time $s$, i.e.
# $E[(I_T - I_s)\,Y] = 0$. Test it for several $Y$, with $H = W$ and $s = T/2$.
#
# Stratonovich fails: $E[\tfrac12 W_T^2] = T/2 \ne 0$. Its gains have positive mean, because each term peeks.

# %%
I_path = ito.ito_integral(W, W)
k_s = n // 2
future = I_path[:, -1] - I_path[:, k_s]
for name, Y in [("W_s", W[:, k_s]), ("1{W_s > 0}", (W[:, k_s] > 0).astype(float)),
                ("I_s", I_path[:, k_s]), ("W_s^2", W[:, k_s] ** 2)]:
    assert mc.estimate(future * Y).contains(0.0), name

for k in [n // 4, n // 2, n]:                     # E[I_t] = 0 at every t
    assert mc.estimate(I_path[:, k]).contains(0.0)

assert mc.estimate(I_str).contains(T / 2) and not mc.estimate(I_str).contains(0.0)

# %% [markdown]
# ## 7. Ordinary ($dt$) integrals of a Brownian path
#
# $\int_0^T W_t\,dt$ is an ordinary Riemann integral (M0 §5) — the path is continuous, so left sums
# converge as usual. The result is random (it depends on the path) and is a sum of normals, hence normal:
#
# (1) Mean: $E\int W\,dt = \int E[W_t]\,dt = 0$.
#
# (2) Variance: $E\big[(\int W_s ds)(\int W_u du)\big] = \int\!\!\int E[W_sW_u]\,ds\,du = \int_0^T\!\!\int_0^T \min(s,u)\,ds\,du = T^3/3$.
#
# **Integration by parts** (M0 §7) also works, with no correction, because $t$ is smooth:
# $d(tW_t) = W_t\,dt + t\,dW_t$, so $\int_0^T W\,dt = T W_T - \int_0^T t\,dW_t$. On the grid the two sides
# differ only by $dt\cdot W_T$.

# %%
X = ito.riemann_dt(W, t)[:, -1]
grid_var = dt**3 * np.sum(np.minimum.outer(np.arange(n), np.arange(n)))     # dt^2 * sum min(t_j, t_k)
assert abs(grid_var - T**3 / 3) < T**3 / n                                   # (2): grid -> T^3/3
assert mc.estimate(X).contains(0.0)                                          # (1)
assert mc.estimate(X**2).contains(grid_var)                                  # (2)

t_dW = ito.ito_integral(np.broadcast_to(t, W.shape), W)[:, -1]
assert np.allclose(X + t_dW, T * WT - dt * WT, atol=1e-10)                   # parts, exact on the grid

fig, ax = plt.subplots(figsize=(6, 3.2))
ax.hist(X, bins=50, density=True, alpha=0.5, label=r"$\int_0^1 W\,dt$, 8000 paths")
xs = np.linspace(-2, 2, 200)
ax.plot(xs, norm.pdf(xs, scale=np.sqrt(T**3 / 3)), "k", label=r"$N(0, T^3/3)$")
ax.legend(); ax.set_title("The area under a Brownian path is normal"); plt.show()

# %% [markdown]
# ## 8. Solved exercises
#
# **Exercise 1.** Find $E\big[(\int_0^T t\,dW_t)^2\big]$, and check it two ways.
#
# *Solution.* (1) Isometry with $H_t = t$ (not random): $E[\int t^2 dt] = T^3/3$.
# (2) Via §7: $\int t\,dW = TW_T - \int W\,dt$, so its variance is
# $T^2\cdot T - 2T\,E[W_T\int W\,dt] + T^3/3$, and $E[W_T \int W_s ds] = \int_0^T \min(T,s)\,ds = T^2/2$.
# Total: $T^3 - T^3 + T^3/3 = T^3/3$. Same answer.

# %%
grid_t2 = np.sum(tk**2) * dt
assert abs(grid_t2 - T**3 / 3) < T**3 / n
assert mc.estimate(t_dW**2).contains(grid_t2)                    # route (1)
assert mc.estimate(WT * X).contains(np.sum(tk) * dt)             # the cross moment in route (2), grid value
assert abs(T**3 - 2 * T * T**2 / 2 + T**3 / 3 - T**3 / 3) < 1e-15   # route (2) algebra

# %% [markdown]
# **Exercise 2.** Compute $\int_0^T W^2\,dW$.
#
# *Solution.* Copy §4 with cubes. (1) $b^3 - a^3 = 3a^2(b-a) + 3a(b-a)^2 + (b-a)^3$.
# (2) Sum over the grid: $W_T^3 = 3\sum W_{t_k}^2\Delta W_k + 3\sum W_{t_k}(\Delta W_k)^2 + \sum(\Delta W_k)^3$.
# (3) $(\Delta W_k)^2 \approx dt$, so the middle sum $\to \int W\,dt$; the cubes are of size $dt^{3/2}$ each and add up to 0.
# (4) So $\int_0^T W^2 dW = \tfrac13 W_T^3 - \int_0^T W_t\,dt$.
#
# Check it on 100 fine paths: the root-mean-square error shrinks as $n$ grows (about like $\sqrt{dt}$).

# %%
def rms_error_w2dw(n_steps, n_paths=100):
    tt, WW = bm.brownian_paths(n_steps, T, n_paths, g)
    lhs = ito.ito_integral(WW**2, WW)[:, -1]
    rhs = WW[:, -1] ** 3 / 3 - ito.riemann_dt(WW, tt)[:, -1]
    return float(np.sqrt(np.mean((lhs - rhs) ** 2)))

e_coarse, e_fine = rms_error_w2dw(2**6), rms_error_w2dw(2**14)
print(f"rms error: n=64 -> {e_coarse:.4f},  n=16384 -> {e_fine:.4f}")
assert e_fine < 0.03 and e_fine < e_coarse / 4                    # sqrt(256) = 16 in theory

# %% [markdown]
# **Exercise 3.** Are $I = \int_0^T W\,dW$ and $W_T$ correlated? Are they independent?
#
# *Solution.* (1) $W_T = \int_0^T 1\,dW$. The isometry extends to products (expand $(I + W_T)^2$):
# $E[\int H\,dW \int K\,dW] = E[\int HK\,dt]$, so $\mathrm{Cov}(I, W_T) = E\int W_t\,dt = 0$. Uncorrelated.
# (2) But $I = \tfrac12(W_T^2 - T)$ is a function of $W_T$, so they are **not** independent:
# $E[I\,W_T^2] = \tfrac12(E W_T^4 - T\,E W_T^2) = \tfrac12(3T^2 - T^2) = T^2 \ne E[I]\,E[W_T^2] = 0$.

# %%
assert mc.estimate(I_ito * WT).contains(0.0)                       # (1)
assert mc.estimate(I_ito * WT**2).contains(T**2)                   # (2)
assert not mc.estimate(I_ito * WT**2).contains(0.0)

# %% [markdown]
# ## Canonical thread: hedging gains are an Ito integral
#
# The ATM call in `stochcalc/canonical.py` is replicated by holding $\Delta_t$ shares, re-chosen at each
# step *before* the next move. In discounted money ($\tilde S_t = e^{-rt}S_t$, a martingale under the
# risk-neutral measure, Module 6) the hedge's gain is the Ito integral $\int_0^T \Delta_t\,d\tilde S_t$,
# and Black-Scholes says $e^{-rT}(S_T-K)^+ = C_0 + \int_0^T \Delta\,d\tilde S$. Two checks: the gains have
# mean zero (§6, exactly, even on a coarse grid), and subtracting them from the discounted payoff
# leaves $C_0$ with a far smaller standard error than plain Monte Carlo.

# %%
p = canonical.PARAMS
n_h, paths_h = 100, 10_000
th, Wh = bm.brownian_paths(n_h, p["T"], paths_h, g)
S = p["S0"] * np.exp((p["r"] - 0.5 * p["sigma"] ** 2) * th + p["sigma"] * Wh)
S_disc = np.exp(-p["r"] * th) * S
tau = p["T"] - th[:-1]                                             # time to expiry at each left point
d1 = (np.log(S[:, :-1] / p["K"]) + (p["r"] + 0.5 * p["sigma"] ** 2) * tau) / (p["sigma"] * np.sqrt(tau))
delta = np.concatenate([norm.cdf(d1), np.zeros((paths_h, 1))], axis=1)   # last column unused
gains = ito.ito_integral(delta, S_disc)[:, -1]
disc_payoff = np.exp(-p["r"] * p["T"]) * np.maximum(S[:, -1] - p["K"], 0.0)

plain, hedged = mc.estimate(disc_payoff), mc.estimate(disc_payoff - gains)
print(f"plain MC: {plain}   payoff minus hedge gains: {hedged}   closed form: {canonical.closed_form():.5f}")
assert mc.estimate(gains).contains(0.0)
assert plain.contains(canonical.closed_form()) and hedged.contains(canonical.closed_form())
assert hedged.stderr < plain.stderr / 10

# %% [markdown]
# ## Summary
#
# * A Brownian path has infinite length but finite quadratic variation: $[W]_T = T$, path by path.
#   Independent paths have cross variation 0; correlated ones $\rho T$.
# * The Ito integral is the limit of **left-point** sums: the position is chosen before the move.
#   That choice gives mean zero, the isometry $E[(\int H\,dW)^2] = E[\int H^2 dt]$, and the martingale property.
# * $\int_0^T W\,dW = \tfrac12(W_T^2 - T)$; the $-\tfrac12T$ is quadratic variation, and midpoint
#   (Stratonovich) sums drop it at the price of peeking ahead.
# * $\int W\,dt$ is an ordinary integral, normal with variance $T^3/3$.
# * A hedge's P&L is an Ito integral; the canonical call = discounted payoff minus hedge gains.
#
# **Next:** `exercises/m03.py`, then Module 4 (Ito's formula: the general rule behind every calculation here).
