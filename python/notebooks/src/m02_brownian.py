# %% [markdown]
# # Module 2 — Brownian Motion
#
# **Read alongside:** textbook lessons 10 (the binomial distribution), 14 (covariance and sums), 16 (continuous
# densities) and 19 (averages: LLN and CLT). **Calculus needed:** M0 §1 (derivatives as limits of slopes — here
# they fail to exist), M0 §5–6 (integrals of densities: normal probabilities are areas), and the chain rule from
# M0 §2 for exercise 1.
#
# **What this module is for.** Brownian motion $W_t$ is the random input of every model in this course: stock
# prices, interest rates and hedging errors are all built from it. Here we build it from the coin walk of
# Module 1 by shrinking the steps, list the four properties that define it, and check each one on simulated
# paths. Then we meet its two famous oddities — a path that is continuous but has no slope anywhere, and a
# running maximum that the *reflection principle* computes exactly — and see how a computer, which can only look
# at a path on a grid, gets the maximum wrong and how to fix it.
#
# | Idea | Plain meaning | Where it comes back |
# |---|---|---|
# | scaled walk | coin walk with steps $\pm\sqrt{\Delta t}$ every $\Delta t$ | CRR tree (Module 7) |
# | $W_t \sim N(0, t)$ | the CLT applied to the walk at a fixed time | every Black–Scholes formula |
# | independent increments | the next move ignores the past | martingale property, Ito integral (Module 3) |
# | $\mathrm{Cov}(W_s, W_t) = \min(s,t)$ | overlap of the two paths' shared history | multi-asset models (Module 4) |
# | scaling $W_{ct}/\sqrt c$ | zoom in and the path looks the same | why $dW \sim \sqrt{dt}$ |
# | no derivative | slopes blow up like $1/\sqrt h$ | why ordinary calculus fails → Ito |
# | reflection principle | $P(\max \ge m) = 2P(W_T \ge m)$ | barrier options, first-passage times |
#
# Every `assert` below is a claim. If the notebook runs to the end, every claim held.

# %%
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom, norm

from stochcalc import brownian, canonical, discrete, montecarlo, rng

g = rng(202)
est = montecarlo.estimate

# %% [markdown]
# ## 1. From coin walk to Brownian motion
#
# Take the coin walk of Module 1 and speed it up: $n$ tosses per unit time, each step of size $\sqrt{1/n}$:
# $$ W^{(n)}_t = \sqrt{\tfrac1n}\,\big(X_1 + \dots + X_{\lfloor nt \rfloor}\big). $$
# **Why $\sqrt{1/n}$ and not $1/n$?** The variance of a sum of $nt$ independent $\pm1$ tosses is $nt$. To keep the
# variance at time $t$ equal to $t$ (not 0, not infinity) each step must have variance $1/n$, i.e. size $\sqrt{1/n}$.
#
# At $t = 1$ this is $(2B - n)/\sqrt n$ with $B \sim \text{Binomial}(n, \tfrac12)$ the number of ups (lesson 10), and the
# **central limit theorem** (lesson 19) says it becomes $N(0, 1)$. We can check that *exactly*, with binomial
# probabilities, no simulation: the largest gap between the two CDFs shrinks like $1/\sqrt n$.

# %%
def walk_cdf(n, x):
    """Exact P(W^(n)_1 <= x): W = (2B - n)/sqrt(n) <= x  <=>  B <= (n + x sqrt n)/2."""
    return binom.cdf(np.floor((n + x * np.sqrt(n)) / 2 + 1e-9), n, 0.5)


xs = np.linspace(-3, 3, 601)
gaps = {n: np.max(np.abs(walk_cdf(n, xs) - norm.cdf(xs))) for n in [16, 64, 256, 1024, 4096]}
for n, gap in gaps.items():
    print(f"n = {n:>5}   max |CDF gap| = {gap:.4f}   gap * sqrt(n) = {gap * np.sqrt(n):.3f}")
assert all(gaps[4 * n] < gaps[n] for n in [16, 64, 256, 1024])         # shrinking with n
assert gaps[4096] < 0.01
# at rate 1/sqrt(n): gap * sqrt(n) -> 1/sqrt(2 pi) = 0.399, half of the walk's jump 2 phi(0)/sqrt(n) at x = 0
assert all(abs(gap * np.sqrt(n) - 1 / np.sqrt(2 * np.pi)) < 0.01 for n, gap in gaps.items())

# %% [markdown]
# On simulated scaled walks, the two-time covariance comes out as $\min(s,t)$ — derived in §3 below:

# %%
t, Wn = brownian.scaled_walk(n_steps=400, T=1.0, n_paths=20_000, rng=g)
s_i, t_i = 120, 320                                   # s = 0.3, t = 0.8
assert est(Wn[:, s_i] * Wn[:, t_i]).contains(min(t[s_i], t[t_i]))
assert est(Wn[:, -1] ** 2).contains(1.0)               # variance t at t = 1

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.3))
for n_s, col in [(10, "C0"), (100, "C1"), (5000, "C2")]:
    tt, one = brownian.scaled_walk(n_s, 1.0, 1, g)
    ax1.step(tt, one[0], where="post", color=col, lw=1, label=f"n = {n_s}")
ax1.set_title("scaled coin walks: steps ±√(1/n)"); ax1.legend(); ax1.set_xlabel("t")
ax2.hist(Wn[:, -1], bins=np.arange(-4, 4.1, 0.1), density=True, alpha=0.5, label="$W^{(400)}_1$, 20,000 walks")
ax2.plot(xs, norm.pdf(xs), "k", label="N(0, 1) density")
ax2.set_title("CLT at t = 1"); ax2.legend()
plt.show()

# %% [markdown]
# ## 2. The definition, and checking it on simulated paths
#
# **Brownian motion** is a random function $t \mapsto W_t$ with
#
# (i) $W_0 = 0$;
# (ii) **Gaussian increments:** $W_t - W_s \sim N(0,\,t - s)$ for $s < t$;
# (iii) **independent increments:** moves over non-overlapping time intervals are independent;
# (iv) **continuous paths:** no jumps.
#
# On a computer we simulate $W$ on a grid by adding independent $N(0, \Delta t)$ steps (`brownian.brownian_paths`)
# — this builds (i)–(iii) in exactly; the point of the checks is to see that the *paths you get* have the
# properties, and to learn what each property looks like in data. For (ii) we check the mean, the variance, the
# fourth moment ($E[Z^4] = 3\sigma^4$ for a normal — a coin step would give $\sigma^4$) and one probability.
#
# For (iv): on a grid, "continuous" shows up as "the biggest single step shrinks as the grid gets finer".
# The largest of $n$ normal steps of size $\sqrt{\Delta t}$ is about $\sqrt{2\,\Delta t\,\ln n} \to 0$.

# %%
t, W = brownian.brownian_paths(n_steps=256, T=1.0, n_paths=20_000, rng=g)
s_i, t_i = 64, 192                                     # s = 0.25, t = 0.75
inc = W[:, t_i] - W[:, s_i]
h = t[t_i] - t[s_i]
assert np.all(W[:, 0] == 0)                                             # (i)
assert est(inc).contains(0.0)                                           # (ii) mean 0
assert est(inc**2).contains(h)                                          # (ii) variance t - s
assert est(inc**4).contains(3 * h**2)                                   # (ii) normal, not coin-like
assert est(inc <= 0.4).contains(norm.cdf(0.4 / np.sqrt(h)))             # (ii) a probability

max_step = {}
for n in [2**8, 2**12, 2**16]:
    _, one = brownian.brownian_paths(n, 1.0, 1, g)
    max_step[n] = np.max(np.abs(np.diff(one[0])))
    print(f"n = {n:>6}   largest |step| = {max_step[n]:.4f}   sqrt(2 dt ln n) = {np.sqrt(2 / n * np.log(n)):.4f}")
# (iv): a step of 12 standard deviations has probability ~1e-33 per step, so this is not luck
assert all(max_step[n] < 12 * np.sqrt(1 / n) for n in max_step)
assert max_step[2**16] < 0.05

# %% [markdown]
# ## 3. Independent increments and the covariance $\min(s, t)$
#
# Independent increments make every covariance computable. For $s < t$:
#
# (1) Split the later value into "the past" plus "the new move": $W_t = W_s + (W_t - W_s)$.
#
# (2) $E[W_sW_t] = E[W_s^2] + E[W_s\,(W_t - W_s)]$.
#
# (3) The new move is independent of $W_s$ and has mean 0, so the second term is $E[W_s]\,E[W_t - W_s] = 0$.
#
# (4) $E[W_sW_t] = E[W_s^2] = s = \min(s, t)$.
#
# In words: two times share exactly the history up to the earlier one, and only shared history correlates.

# %%
assert est(W[:, s_i] * inc).contains(0.0)                                      # Cov(past, new move) = 0
assert est(W[:, s_i] ** 2 * inc**2).contains(t[s_i] * h)                       # independent, not just uncorrelated
times = [64, 128, 192, 256]                                                    # t = 0.25, 0.5, 0.75, 1
assert all(est(W[:, i] * W[:, j]).contains(min(t[i], t[j])) for i in times for j in times)

# Module 1 link: W is a martingale. E[W_t | F_s] = W_s because the new move averages to 0. Check one
# consequence: the new move is uncorrelated with ANY function of the past, e.g. the running max so far.
assert est(W[:, : s_i + 1].max(axis=1) * inc).contains(0.0)

# %% [markdown]
# ## 4. Scaling: zoom in and it looks the same
#
# For any $c > 0$, $X_t = W_{ct}/\sqrt c$ is again a Brownian motion. Speed the clock up by $c$ and shrink the
# picture by $\sqrt c$, and you cannot tell the difference. Check: (1) $\mathrm{Var}(X_t) = \mathrm{Var}(W_{ct})/c = ct/c = t$;
# (2) $\mathrm{Cov}(X_s, X_t) = \min(cs, ct)/c = \min(s,t)$; (3) its increments are still independent and normal.
#
# This is *why* $dW$ is "of size $\sqrt{dt}$": over a time step $dt$, Brownian motion moves about $\sqrt{dt}$.

# %%
c = 16.0
t16, W16 = brownian.brownian_paths(n_steps=1024, T=c, n_paths=20_000, rng=g)    # dt = 1/64
X = lambda u: W16[:, int(round(c * u * 64))] / np.sqrt(c)
assert est(X(0.5) ** 2).contains(0.5)
assert est(X(0.25) * X(0.75)).contains(0.25)
assert est(np.abs(X(1.0))).contains(np.sqrt(2 / np.pi))                      # E|N(0,1)| = sqrt(2/pi)

tt, one = brownian.brownian_paths(2**14, 1.0, 1, g)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3))
ax1.plot(tt, one[0], lw=0.6); ax1.set_title("W on [0, 1]")
k = 2**14 // 16
ax2.plot(16 * tt[: k + 1], 4 * one[0, : k + 1], lw=0.6, color="C1")
ax2.set_title("W on [0, 1/16], time ×16, height ×4"); plt.show()

# %% [markdown]
# ## 5. No slope anywhere
#
# Try to take a derivative of a Brownian path as in M0 §1: the difference quotient
# $$ Q_h = \frac{W_{t+h} - W_t}{h} \sim N\!\left(0, \frac{h}{h^2}\right) = N\!\left(0, \frac1h\right). $$
# As $h \to 0$ its spread grows like $1/\sqrt h$ instead of settling on one number:
# $E|Q_h| = \sqrt{2/(\pi h)}$. A smooth function's quotient converges; a Brownian path's blows up — at every $t$.
# This is the deep reason ordinary calculus fails and Module 3 needs a new integral.
#
# On simulated paths: chop each path into non-overlapping windows of length $h$; each window gives one $|Q_h|$,
# and different windows are independent (property (iii)), so the estimate's standard error is honest.

# %%
n_fine = 2**12
tf, Wf = brownian.brownian_paths(n_fine, 1.0, 2_000, g)
hs, means = [], []
for j in [2, 4, 6, 8, 10, 12]:
    lag = n_fine // 2**j
    h = lag / n_fine
    Q = np.abs(np.diff(Wf[:, ::lag], axis=1)).ravel() / h
    e = est(Q)
    assert e.contains(np.sqrt(2 / (np.pi * h)))
    hs.append(h); means.append(e.mean)
slope = np.polyfit(np.log(hs), np.log(means), 1)[0]
print(f"log-log slope of E|Q_h| against h: {slope:.3f}  (theory -0.5)")
assert abs(slope + 0.5) < 0.02          # each mean is within ~1% of theory, so the fitted slope is tight

smooth = [abs((np.sin(0.3 + h) - np.sin(0.3)) / h) for h in hs]
assert abs(smooth[-1] - np.cos(0.3)) < 1e-3                          # a smooth function settles down

fig, ax = plt.subplots(figsize=(6, 3.5))
ax.loglog(hs, means, "o", label="Brownian path: average |Q_h|")
ax.loglog(hs, np.sqrt(2 / (np.pi * np.array(hs))), "k--", label=r"$\sqrt{2/(\pi h)}$")
ax.loglog(hs, smooth, "s-", label="sin: |slope| → cos(0.3)")
ax.set_xlabel("h"); ax.legend(); ax.set_title("Difference quotients: Brownian blows up, smooth settles")
plt.show()

# %% [markdown]
# ## 6. The running maximum and the reflection principle
#
# Let $M_T = \max_{t \le T} W_t$ and $\tau_m$ = the first time $W$ hits level $m > 0$. Then $\{M_T \ge m\} = \{\tau_m \le T\}$.
#
# (1) Split by where the path ends: $P(M_T \ge m) = P(M_T \ge m,\, W_T \ge m) + P(M_T \ge m,\, W_T < m)$.
#
# (2) The first term is just $P(W_T \ge m)$ — ending above $m$ means you passed it.
#
# (3) **Reflection:** take any path that hits $m$ and then ends *below* $m$, and flip everything after $\tau_m$
# upside down around $m$. You get a path that hits $m$ and ends *above* $m$. Brownian motion after $\tau_m$ is a fresh
# Brownian motion, symmetric about 0, so the flip is a one-to-one match of equally likely paths:
# $P(M_T \ge m,\, W_T < m) = P(W_T > m)$.
#
# (4) Add: $P(M_T \ge m) = 2P(W_T \ge m) = 2\,\Phi(-m/\sqrt T)$ (`brownian.max_hit_prob`). The max is as likely to be
# above $m$ as $|W_T|$ is.
#
# **Exact first, on the coin walk.** For the $\pm1$ walk the same flip is exact:
# $P(\max_{k \le n} S_k \ge m) = 2P(S_n > m) + P(S_n = m)$. Enumerate all $2^{12}$ paths:

# %%
n = 12
S = discrete.walk(discrete.coin_paths(n))
for m in [1, 2, 4, 7]:
    lhs = np.mean(S.max(axis=1) >= m)
    rhs = 2 * np.mean(S[:, -1] > m) + np.mean(S[:, -1] == m)
    assert lhs == rhs, (m, lhs, rhs)

# %% [markdown]
# **Now Brownian motion on a grid — and the bias.** A simulated path is only seen at grid times. If it pokes above
# $m$ *between* two grid points and comes back, the grid misses it, so the grid maximum **underestimates** the
# true maximum and the estimated $P(M_T \ge m)$ is too low — by far more than Monte Carlo noise.
#
# **The fix: Brownian-bridge correction.** Given the two grid values $a$ and $b$ (both below $m$), the path between
# them is a *Brownian bridge*, and the reflection argument applied to the bridge gives the chance that it crossed:
# $$ P(\text{cross } m \text{ in a step of length } \Delta t \mid a, b) = \exp\!\left(-\frac{2(m-a)(m-b)}{\Delta t}\right). $$
# Multiply the "did not cross" chances over all steps; one minus that is the probability the *continuous* path hit
# $m$, given the grid values (`brownian.brownian_bridge_max_correction`). Averaging it over paths is an unbiased
# estimate — on the same coarse grid.

# %%
m, T = 1.0, 1.0
theory = brownian.max_hit_prob(m, T)
gap = {}
for n_steps in [16, 64]:
    tg, Wg = brownian.brownian_paths(n_steps, T, 20_000, g)
    raw = est(Wg.max(axis=1) >= m)
    fixed = est(brownian.brownian_bridge_max_correction(Wg, m, T / n_steps))
    print(f"n = {n_steps:>3}: grid max {raw}   bridge-corrected {fixed}   theory {theory:.5f}")
    assert raw.mean < theory and not raw.contains(theory)         # grid monitoring is biased low
    assert fixed.contains(theory)                                 # the correction removes the bias
    gap[n_steps] = theory - raw.mean
assert gap[16] > gap[64]                                          # finer grid, smaller bias

# first-passage CDF P(tau_m <= t) at several t, from the same n = 64 paths
for k in [16, 32, 48]:
    e = est(brownian.brownian_bridge_max_correction(Wg[:, : k + 1], m, T / 64))
    assert e.contains(brownian.first_passage_cdf(m, tg[k]))

# %%
levels = np.linspace(0.25, 2.5, 10)
tg, Wg = brownian.brownian_paths(16, 1.0, 20_000, g)
raw = [est(Wg.max(axis=1) >= lv) for lv in levels]
fixed = [est(brownian.brownian_bridge_max_correction(Wg, lv, 1 / 16)) for lv in levels]
assert all(f.contains(brownian.max_hit_prob(lv, 1.0)) for f, lv in zip(fixed, levels))
fig, ax = plt.subplots(figsize=(6.5, 3.5))
ax.plot(levels, [brownian.max_hit_prob(lv, 1.0) for lv in levels], "k", label="theory 2Φ(−m)")
ax.plot(levels, [e.mean for e in raw], "o", label="grid max, 16 steps")
ax.plot(levels, [e.mean for e in fixed], "x", ms=8, label="bridge-corrected, 16 steps")
ax.set_xlabel("level m"); ax.set_ylabel("P(max W ≥ m)"); ax.legend()
ax.set_title("Discrete monitoring misses crossings; the bridge correction recovers them")
plt.show()

# %% [markdown]
# ## 7. Solved exercises
#
# **Exercise 1.** Find $\mathrm{Cov}(W_1 + W_3,\; W_2)$.
#
# (1) Covariance is linear: $= \mathrm{Cov}(W_1, W_2) + \mathrm{Cov}(W_3, W_2)$. (2) Each is $\min$ of the times:
# $\min(1,2) + \min(3,2) = 1 + 2$. (3) Answer: **3**.

# %%
t3, W3 = brownian.brownian_paths(12, 3.0, 20_000, g)             # dt = 0.25: indices 4, 8, 12 are t = 1, 2, 3
assert est((W3[:, 4] + W3[:, 12]) * W3[:, 8]).contains(3.0)

# %% [markdown]
# **Exercise 2.** Find $P(W_1 > 0 \text{ and } W_2 > 0)$.
#
# (1) Independent increments: $W_1 = Z_1$, $W_2 = Z_1 + Z_2$ with $Z_1, Z_2$ independent $N(0,1)$.
# (2) We need the chance that the point $(Z_1, Z_2)$ lies in $\{Z_1 > 0,\; Z_2 > -Z_1\}$. The standard normal in the plane
# is the same in every direction, so a probability of a wedge is its angle over $2\pi$.
# (3) The wedge runs from angle $-\pi/4$ (the line $Z_2 = -Z_1$) up to $\pi/2$ (the positive $Z_2$-axis): angle $3\pi/4$.
# (4) Answer: $\frac{3\pi/4}{2\pi} = \frac38$. (Not $\tfrac14$: $W_1$ and $W_2$ are positively correlated.)

# %%
assert est((W3[:, 4] > 0) & (W3[:, 8] > 0)).contains(3 / 8)

# %% [markdown]
# **Exercise 3.** A stock with no drift in its log, $S_t = 100\,e^{0.2W_t}$, has an up-and-out barrier at 120. What is
# the chance it touches 120 within one year? (Module 6 adds drift with Girsanov.)
#
# (1) $S_t \ge 120 \iff W_t \ge m = \ln(1.2)/0.2 \approx 0.912$. (2) Reflection: $P = 2\Phi(-m) \approx 0.362$.
# (3) A daily-monitored barrier (252 grid points) would see *fewer* touches; the bridge correction turns
# a 52-step simulation into the continuous answer.

# %%
m = np.log(1.2) / 0.2
P_touch = brownian.max_hit_prob(m, 1.0)
assert abs(P_touch - 2 * norm.cdf(-m)) < 1e-15
_, Wb = brownian.brownian_paths(52, 1.0, 20_000, g)
assert est(brownian.brownian_bridge_max_correction(Wb, m, 1 / 52)).contains(P_touch)
print(f"P(touch 120 within a year) = {P_touch:.4f}")

# %% [markdown]
# ## Canonical thread
#
# Under the pricing measure the canonical stock is $S_T = S_0\exp\big((r - \tfrac12\sigma^2)T + \sigma W_T\big)$ — Brownian
# motion at one time, $W_T \sim N(0, T)$, is all the randomness there is (Module 4 explains the $-\tfrac12\sigma^2$).
# Pricing by expectation is then an average over $W_T$. Simulate $W_T$ as the end point of Brownian paths and check
# the Monte Carlo price against `canonical.closed_form()`, and the exercise probability against $\Phi(d_2)$.

# %%
P = canonical.PARAMS
_, Wc = brownian.brownian_paths(4, P["T"], 400_000, g)
WT = Wc[:, -1]
ST = P["S0"] * np.exp((P["r"] - 0.5 * P["sigma"] ** 2) * P["T"] + P["sigma"] * WT)
mc = est(np.exp(-P["r"] * P["T"]) * np.maximum(ST - P["K"], 0))
d2 = (np.log(P["S0"] / P["K"]) + (P["r"] - 0.5 * P["sigma"] ** 2) * P["T"]) / (P["sigma"] * np.sqrt(P["T"]))
print(f"MC price {mc}   Black-Scholes {canonical.closed_form():.5f}")
assert mc.contains(canonical.closed_form())
assert est(ST > P["K"]).contains(norm.cdf(d2))

# %% [markdown]
# ## Summary
#
# * Brownian motion is the coin walk with steps $\pm\sqrt{\Delta t}$, in the limit; the CLT makes $W_t \sim N(0, t)$.
# * Definition: starts at 0, independent Gaussian increments with variance = elapsed time, continuous paths.
# * $\mathrm{Cov}(W_s, W_t) = \min(s,t)$ because only shared history correlates; $W$ is a martingale.
# * Scaling $W_{ct}/\sqrt c$: moves over time $dt$ are of size $\sqrt{dt}$ — so slopes $\sim 1/\sqrt{dt}$ blow up.
# * Reflection: $P(\max_{t\le T} W_t \ge m) = 2\Phi(-m/\sqrt T)$. Grid simulations miss crossings and are biased
#   low; the Brownian-bridge correction removes that bias.
#
# **Next:** `exercises/m02.py`, then Module 3.
