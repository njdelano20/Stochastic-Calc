# %% [markdown]
# # Module 7 — Black–Scholes, Three Ways
#
# **Read alongside:** textbook lessons 13 (expectation), 16 (continuous densities) and 19 (LLN and CLT: why a
# binomial tree turns into a lognormal). **Calculus needed:** M0 §1–3 (derivatives, partial derivatives — the
# Greeks *are* partial derivatives), §4 (Taylor, behind Ito's formula) and §5–6 (integrals of densities).
#
# **What this module is for.** This is where the course has been heading. One European call option is priced
# three completely different ways — by **building it** out of stock and bond (hedging), by **solving a
# differential equation** (the PDE), and by **averaging its payoff** under the risk-neutral measure
# (expectation) — and the three numbers agree with the Black–Scholes formula to four decimals. Each route needs
# an idea from an earlier module: replication (M1's martingales), Ito's formula (M4), Girsanov's change of drift
# (M6). Seeing three unrelated computations land on the same number is the strongest evidence that the theory
# is right.
#
# | Idea | Plain meaning | Route |
# |---|---|---|
# | replication | a mix of stock and bond with exactly the option's payoff | hedging |
# | no arbitrage | no free money: if two things pay the same, they cost the same | all three |
# | risk-neutral $q$ | the probability that makes the stock grow at the bank rate | expectation |
# | CRR tree | many tiny one-period models in a row | hedging |
# | delta hedging | hold $\Delta = \partial V/\partial S$ shares, rebalance often | hedging |
# | Black–Scholes PDE | the price as a function $V(t,S)$ must satisfy one equation | PDE |
# | Feynman–Kac | "the PDE solution *is* a discounted expectation" | PDE = expectation |
# | completeness | every payoff can be replicated: one stock per source of randomness | why it all works |
#
# Every `assert` below is a claim. If the notebook runs to the end, every claim held.

# %%
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

from stochcalc import rng, canonical, pricing, sde
from stochcalc import montecarlo as mc

g = rng(7)

# the canonical option: one-year at-the-money call
S0, K, r, sigma, T, MU = canonical.S0, canonical.K, canonical.r, canonical.sigma, canonical.T, canonical.MU
BS = canonical.closed_form()
print(f"Black-Scholes price of the canonical call: {BS:.6f}")

# %% [markdown]
# ## 1. One period, two states: replication and no arbitrage
#
# A stock costs $S_0 = 100$ today. Next period it is worth $S_u = 120$ or $S_d = 90$. Money in the bank grows by
# $R = 1.05$. A call with strike 100 pays $C_u = 20$ or $C_d = 0$.
#
# **Replicate it.** Buy $\Delta$ shares and put $B$ in the bank. We want the same payoff in both states:
#
# (1) up: $\Delta S_u + B R = C_u$, down: $\Delta S_d + B R = C_d$.
#
# (2) Subtract: $\Delta (S_u - S_d) = C_u - C_d$, so $\Delta = \dfrac{C_u - C_d}{S_u - S_d}$ — the **delta** is
# "change in option over change in stock", a slope.
#
# (3) Back-substitute: $B = (C_u - \Delta S_u)/R$.
#
# (4) The portfolio costs $\Delta S_0 + B$ today. Since it pays exactly what the call pays, **the call must cost
# the same**, or someone buys the cheap one, sells the dear one and pockets the difference with no risk.
#
# Nowhere did we use the *probability* of going up. Rewriting (4) gives
# $$ C_0 = \frac{q\,C_u + (1-q)\,C_d}{R}, \qquad q = \frac{R S_0 - S_d}{S_u - S_d}, $$
# which *looks* like a discounted expectation with probability $q$. That $q$ is the **risk-neutral
# probability**: under it the stock's expected growth is exactly $R$, the bank rate.

# %%
S_0, Su, Sd, R, Kc = 100.0, 120.0, 90.0, 1.05, 100.0
Cu, Cd = max(Su - Kc, 0), max(Sd - Kc, 0)
Delta = (Cu - Cd) / (Su - Sd)
Bank = (Cu - Delta * Su) / R
price_replication = Delta * S_0 + Bank
q = (R * S_0 - Sd) / (Su - Sd)
price_q = (q * Cu + (1 - q) * Cd) / R
print(f"Delta = {Delta:.4f}, B = {Bank:.4f}, price = {price_replication:.4f}, q = {q:.3f}")

assert abs(Delta * Su + Bank * R - Cu) < 1e-12 and abs(Delta * Sd + Bank * R - Cd) < 1e-12  # step (1)
assert abs(price_replication - price_q) < 1e-12           # replication cost = discounted q-expectation
assert abs((q * Su + (1 - q) * Sd) / R - S_0) < 1e-12      # under q the stock earns exactly the bank rate
assert 0 < q < 1

# %% [markdown]
# **When does $q$ fail to be a probability?** If the bank beats the stock in *both* states ($R \ge S_u/S_0$),
# there is free money: short a share, bank the cash. The **fundamental theorem of asset pricing** (FTAP) in
# one line: *no arbitrage* $\iff$ *a risk-neutral probability strictly between 0 and 1 exists*.

# %%
R_bad = 1.25                                              # the bank pays 25%, the stock at best 20%
q_bad = (R_bad * S_0 - Sd) / (Su - Sd)
profit = np.array([R_bad * S_0 - Su, R_bad * S_0 - Sd])  # short 1 share, deposit 100: payoff in up / down state
print(f"q = {q_bad:.3f}, arbitrage payoff (up, down) = {profit}")
assert not (0 < q_bad < 1)
assert np.all(profit > 0)                                 # costs 0 today, pays > 0 in every state: arbitrage

# %% [markdown]
# ## 2. Many periods: the CRR tree and its march to Black–Scholes
#
# Chop $[0, T]$ into $N$ steps of $dt = T/N$. In each step the stock goes up by $u = e^{\sigma\sqrt{dt}}$ or down by
# $d = 1/u$; the bank grows by $e^{r\,dt}$. Replicate backwards from expiry one step at a time — each step is the
# one-period problem of §1. That is the Cox–Ross–Rubinstein tree (`pricing.crr_tree`).
#
# Why does it converge to Black–Scholes? $\log S_N$ is a sum of $N$ independent $\pm\sigma\sqrt{dt}$ steps, so by
# the CLT (lesson 19) it becomes normal: $S_T$ becomes lognormal, which is the Black–Scholes model.
#
# **The zig-zag.** With $N$ even the strike sits on a node, with $N$ odd it falls between two; the error flips sign
# from one to the next. Averaging an $N$ and an $N+1$ tree (`pricing.crr_price`) cancels most of it.

# %%
one = pricing.crr_tree(S0, K, r, sigma, T, 1)
u1 = np.exp(sigma * np.sqrt(T))
q1 = (np.exp(r * T) - 1 / u1) / (u1 - 1 / u1)
assert abs(one["q"] - q1) < 1e-12                          # a 1-step tree is exactly §1 with u = e^{σ√T}

Ns = np.arange(20, 301)
raw = np.array([pricing.crr_tree(S0, K, r, sigma, T, N)["price"] for N in Ns]) - BS
avg = 0.5 * (raw[:-1] + raw[1:])                           # = crr_price(N) - BS
for N in [100, 101, 200, 201]:
    print(f"N = {N}:  tree error = {raw[Ns == N][0]:+.5f}")

assert raw[Ns == 100][0] < 0 < raw[Ns == 101][0] and raw[Ns == 200][0] < 0 < raw[Ns == 201][0]  # zig-zag
e100 = abs(pricing.crr_price(S0, K, r, sigma, T, 100) - BS)
e400 = abs(pricing.crr_price(S0, K, r, sigma, T, 400) - BS)
assert e100 < 2e-3 and 3 < e100 / e400 < 5                # averaged error ~ 1/N: 4x the steps, 1/4 the error
tree = pricing.crr_tree(S0, K, r, sigma, T, 2000)
assert abs(tree["delta"] - pricing.bs_greeks(S0, K, r, sigma, T)["delta"]) < 1e-3  # tree's first hedge -> N(d1)

fig, ax = plt.subplots(figsize=(6.5, 3.5))
ax.plot(Ns, raw, lw=0.8, label="one tree with N steps")
ax.plot(Ns[:-1], avg, "k", lw=2, label="average of N and N+1")
ax.axhline(0, color="grey", lw=0.5)
ax.set_xlabel("N"); ax.set_ylabel("tree price − Black–Scholes"); ax.legend()
ax.set_title("CRR tree converges to Black–Scholes, zig-zagging")
plt.show()

# %% [markdown]
# ## 3. Continuous delta hedging: the hedge works, and the real drift does not matter
#
# Sell the call for its Black–Scholes price, then hold $\Delta_t = N(d_1)$ shares, rebalancing $n$ times
# (`pricing.delta_hedge`). The stock moves with its **real** drift $\mu = 12\%$, not $r$. At expiry compare the
# portfolio with the payoff you owe.
#
# * Each rebalance leaves a small mismatch, roughly $\tfrac12\Gamma S^2\big[\sigma^2 dt - (\Delta S/S)^2\big]$: the
#   squared move of the stock against its expected size (that is Ito's $dW^2 = dt$ in disguise). These mismatches
#   are independent with mean about 0, so with $n$ of them, each of size $\sim dt = T/n$, the total has standard
#   deviation $\sim \sqrt{n}\cdot T/n \propto 1/\sqrt n$.
# * The mean error is about 0 **whatever $\mu$ is**: the hedge removes the exposure to the stock's direction.
#   (A discrete hedge leaves a tiny mean of order $1/n$, far below the sampling noise here.)

# %%
ns = np.array([13, 52, 208])                               # quarterly-ish, weekly, ~daily
stds = []
for n in ns:
    err = pricing.delta_hedge(S0, K, r, sigma, T, MU, n, 10_000, g)
    stds.append(err.std())
    print(f"n = {n:>3}: hedge error mean {err.mean():+.4f}, std {err.std():.4f}")
slope = np.polyfit(np.log(ns), np.log(stds), 1)[0]
print(f"log-log slope of std vs n: {slope:.3f}  (theory -0.5)")
assert abs(slope + 0.5) < 0.05                             # std ∝ 1/√n

err_mu = pricing.delta_hedge(S0, K, r, sigma, T, MU, 52, 20_000, g)    # real-world drift 12%
err_r = pricing.delta_hedge(S0, K, r, sigma, T, r, 52, 20_000, g)      # drift = bank rate
print("mean error, mu = 12%:", mc.estimate(err_mu), "  mu = r:", mc.estimate(err_r))
assert mc.estimate(err_mu).contains(0.0)                   # no profit or loss on average ...
assert mc.estimate(err_r).contains(0.0)                    # ... whichever drift the stock really has
assert np.std(err_mu) < 0.1 * BS                           # weekly hedging: error std under 10% of the price

err13 = pricing.delta_hedge(S0, K, r, sigma, T, MU, 13, 10_000, g)
err208 = pricing.delta_hedge(S0, K, r, sigma, T, MU, 208, 10_000, g)
fig, ax = plt.subplots(figsize=(6.5, 3.2))
bins = np.linspace(-6, 6, 81)
ax.hist(err13, bins=bins, alpha=0.5, density=True, label="13 rebalances")
ax.hist(err208, bins=bins, alpha=0.5, density=True, label="208 rebalances")
ax.set_xlabel("hedge portfolio − payoff at expiry"); ax.legend()
ax.set_title(r"Hedging error: 16× more rebalancing, 4× narrower")
plt.show()

# %% [markdown]
# ## 4. The Black–Scholes PDE, and Feynman–Kac
#
# Let $V(t, S)$ be the option's price when the stock is at $S$ at time $t$, and let the stock follow
# $dS = \mu S\,dt + \sigma S\,dW$. **Derivation**, the continuous version of §1:
#
# (1) Ito's formula (M4): $dV = \big(V_t + \mu S V_S + \tfrac12\sigma^2 S^2 V_{SS}\big)dt + \sigma S V_S\,dW$.
#
# (2) Hold the option and short $\Delta = V_S$ shares: $\Pi = V - V_S S$. Over $dt$,
# $d\Pi = dV - V_S\,dS = \big(V_t + \tfrac12\sigma^2 S^2 V_{SS}\big)dt$. The $dW$ terms cancel — and so do the
# $\mu$ terms. The portfolio is riskless for an instant.
#
# (3) A riskless portfolio must earn the bank rate (else: arbitrage), so $d\Pi = r\Pi\,dt = r(V - S V_S)\,dt$.
#
# (4) Set (2) equal to (3):
# $$ V_t + \tfrac12 \sigma^2 S^2 V_{SS} + r S V_S - r V = 0, \qquad V(T, S) = \text{payoff}(S). $$
# $\mu$ is gone: that is §3's "real drift doesn't matter", proved.
#
# **Feynman–Kac** reads this equation the other way round: its solution is
# $$ V(t, S) = e^{-r(T-t)}\,E_Q\big[\text{payoff}(S_T)\mid S_t = S\big], \quad dS = rS\,dt + \sigma S\,dW^Q, $$
# a discounted average in a world where the stock grows at $r$ (M6's Girsanov shift). PDE and expectation
# are two descriptions of one number.
#
# **Check 1:** the Black–Scholes formula satisfies the PDE (derivatives by finite differences, M0 §1 and §3).

# %%
V = lambda t, S: pricing.bs_call(S, K, r, sigma, T - t)


def pde_residual(t, S, h=1e-2, ht=1e-5):
    Vt = (V(t + ht, S) - V(t - ht, S)) / (2 * ht)
    VS = (V(t, S + h) - V(t, S - h)) / (2 * h)
    VSS = (V(t, S + h) - 2 * V(t, S) + V(t, S - h)) / h**2
    return Vt + 0.5 * sigma**2 * S**2 * VSS + r * S * VS - r * V(t, S)


for t0, s0 in [(0.0, 100.0), (0.5, 80.0), (0.3, 120.0)]:
    res = pde_residual(t0, s0)
    print(f"t={t0}, S={s0}: PDE residual {res:+.2e}")
    assert abs(res) < 1e-5

# the same identity in Greek letters, exactly: theta + ½σ²S²gamma + rS delta − rV = 0
G = pricing.bs_greeks(S0, K, r, sigma, T)
assert abs(G["theta"] + 0.5 * sigma**2 * S0**2 * G["gamma"] + r * S0 * G["delta"] - r * BS) < 1e-10

# %% [markdown]
# **Check 2 (Feynman–Kac):** for a payoff that is *not* a plain call — a call spread paying
# $\min(\max(S_T-90, 0), 20)$ — solve the PDE numerically (`pricing.pde_price`) and compute the expectation
# by quadrature (`pricing.risk_neutral_price`). They agree, and both equal the exact answer
# $C(90) - C(110)$ (the spread is a long 90-call and a short 110-call).

# %%
spread = lambda S: np.minimum(np.maximum(np.asarray(S) - 90.0, 0.0), 20.0)
exact_spread = pricing.bs_call(S0, 90, r, sigma, T) - pricing.bs_call(S0, 110, r, sigma, T)
pde_spread = pricing.pde_price(S0, K, r, sigma, T, payoff=spread)
exp_spread = pricing.risk_neutral_price(S0, K, r, sigma, T, payoff=spread)
print(f"call spread: PDE {pde_spread:.6f}  expectation {exp_spread:.6f}  exact {exact_spread:.6f}")
assert abs(pde_spread - exp_spread) < 1e-4                # PDE solution = discounted expectation
assert abs(exp_spread - exact_spread) < 1e-10

# %% [markdown]
# ## 5. Crank–Nicolson and grid convergence
#
# `pricing.pde_price` writes the PDE in $x = \log S$ (constant coefficients), runs time *backwards* from the
# payoff, and replaces derivatives by differences on a grid: $V_{xx} \approx (V_{i+1} - 2V_i + V_{i-1})/dx^2$
# (M0 §3). **Crank–Nicolson** averages the "now" and "next" time levels, so its error shrinks like
# $dx^2 + dt^2$: **double both grids and the error drops by 4**. A few fully implicit first steps
# ("Rannacher") smooth the kink of the payoff at the strike, which otherwise spoils the order.

# %%
grids = [(200, 100), (400, 200), (800, 400), (1600, 800)]
pde_err = np.array([abs(pricing.pde_price(S0, K, r, sigma, T, nx=nx, nt=nt) - BS) for nx, nt in grids])
ratios = pde_err[:-1] / pde_err[1:]
for (nx, nt), e in zip(grids, pde_err):
    print(f"nx = {nx:>4}, nt = {nt:>3}: error {e:.2e}")
print("error ratios when the grid doubles:", np.round(ratios, 2))
assert np.all((ratios > 3.5) & (ratios < 4.5))             # second order in the grid
assert pde_err[-1] < 1e-4

fig, ax = plt.subplots(figsize=(5, 3.2))
nxs = np.array([nx for nx, _ in grids])
ax.loglog(nxs, pde_err, "o-", label="Crank–Nicolson error")
ax.loglog(nxs, pde_err[0] * (nxs[0] / nxs) ** 2, "k--", lw=0.8, label="slope −2")
ax.set_xlabel("space points nx (nt = nx/2)"); ax.legend(); ax.set_title("PDE route: error ∝ grid²")
plt.show()

# %% [markdown]
# ## 6. The expectation route: quadrature and Monte Carlo
#
# Under $Q$, $S_T = S_0\exp\big((r - \tfrac12\sigma^2)T + \sigma\sqrt{T}Z\big)$ with $Z\sim N(0,1)$. The price is
# $e^{-rT}E_Q[(S_T - K)^+]$, an integral against the normal density (lesson 16). **Where the formula comes from**:
#
# (1) $(S_T - K)^+ = S_T\,\mathbf 1\{S_T > K\} - K\,\mathbf 1\{S_T > K\}$, so the price splits in two.
#
# (2) $Q(S_T > K) = Q\big(Z > -d_2\big) = N(d_2)$ with $d_2 = \dfrac{\log(S_0/K) + (r - \frac12\sigma^2)T}{\sigma\sqrt T}$:
# the risk-neutral probability of finishing in the money.
#
# (3) $e^{-rT}E_Q[S_T\mathbf 1\{S_T>K\}] = S_0 N(d_1)$, $d_1 = d_2 + \sigma\sqrt T$ (complete the square in the
# exponent — the same trick as Girsanov in M6).
#
# (4) Together: $C = S_0 N(d_1) - K e^{-rT} N(d_2)$.
#
# Check each piece by Monte Carlo, and see what happens if you average under the *real* drift instead.

# %%
d2 = (np.log(S0 / K) + (r - 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
d1 = d2 + sigma * np.sqrt(T)
assert abs(S0 * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2) - BS) < 1e-12   # step (4)
assert abs(pricing.risk_neutral_price(S0, K, r, sigma, T) - BS) < 1e-10           # quadrature

n = 400_000
ST_Q = sde.gbm_terminal(S0, r, sigma, T, n, g)              # risk-neutral world
itm = ST_Q > K
assert mc.estimate(itm).contains(norm.cdf(d2))                                   # step (2)
assert mc.estimate(np.exp(-r * T) * ST_Q * itm).contains(S0 * norm.cdf(d1))      # step (3)
mc_Q = mc.estimate(np.exp(-r * T) * np.maximum(ST_Q - K, 0))
ST_P = sde.gbm_terminal(S0, MU, sigma, T, n, g)             # real world, drift 12%
mc_P = mc.estimate(np.exp(-r * T) * np.maximum(ST_P - K, 0))
print("MC under Q:", mc_Q, "   MC under real-world P:", mc_P, f"   BS {BS:.5f}")
assert mc_Q.contains(BS)
assert not mc_P.contains(BS)                               # averaging under P gives the WRONG price

fig, ax = plt.subplots(figsize=(6.5, 3.2))
s = np.linspace(30, 250, 400)
for drift, lab in [(r, "Q (drift r)"), (MU, "P (drift μ)")]:
    m_, v_ = np.log(S0) + (drift - 0.5 * sigma**2) * T, sigma * np.sqrt(T)
    ax.plot(s, norm.pdf((np.log(s) - m_) / v_) / (s * v_), label=f"density of $S_T$ under {lab}")
ax2 = ax.twinx(); ax2.plot(s, np.maximum(s - K, 0), "k--", lw=0.8); ax2.set_ylabel("payoff (dashed)")
ax.set_xlabel("$S_T$"); ax.legend(loc="upper right"); ax.set_title("Price = discounted payoff averaged under Q")
plt.show()

# %% [markdown]
# ## 7. Put–call parity, and a word on early exercise
#
# $(S_T - K)^+ - (K - S_T)^+ = S_T - K$ for every $S_T$ (draw both hockey sticks). A portfolio "long call, short
# put" therefore pays the same as "one share, owe $K$": so today
# $$ C - P = S_0 - K e^{-rT}. $$
# This needs **no model** — only no arbitrage — so every route must respect it.

# %%
parity = S0 - K * np.exp(-r * T)
put = pricing.put_payoff(K)
routes_put = {
    "closed form": (BS, pricing.bs_put(S0, K, r, sigma, T)),
    "tree": (pricing.crr_price(S0, K, r, sigma, T, 1000), pricing.crr_price(S0, K, r, sigma, T, 1000, put)),
    "pde": (pricing.pde_price(S0, K, r, sigma, T), pricing.pde_price(S0, K, r, sigma, T, payoff=put)),
    "expectation": (pricing.risk_neutral_price(S0, K, r, sigma, T),
                    pricing.risk_neutral_price(S0, K, r, sigma, T, payoff=put)),
}
for name, (c, p_) in routes_put.items():
    print(f"{name:>12}: C - P = {c - p_:.6f}   (S0 - K e^(-rT) = {parity:.6f})")
    assert abs((c - p_) - parity) < 1e-5     # (the PDE grid adds ~1e-6 of its own error)

# American options: the tree checks "exercise now?" at every node
am_call = pricing.crr_tree(S0, K, r, sigma, T, 500, american=True)["price"]
eu_call = pricing.crr_tree(S0, K, r, sigma, T, 500)["price"]
am_put = pricing.crr_tree(S0, K, r, sigma, T, 500, payoff=put, american=True)["price"]
eu_put = pricing.crr_tree(S0, K, r, sigma, T, 500, payoff=put)["price"]
assert abs(am_call - eu_call) < 1e-12   # never exercise a call early on a non-dividend stock
assert am_put > eu_put + 0.3            # but an American put is worth more than a European one

# %% [markdown]
# ## 8. Completeness: one stock hedges one source of randomness
#
# Replication worked because there was **one** random shock (up/down, or one Brownian motion $W$) and **one**
# risky asset to cancel it. Count equations against unknowns.
#
# **Three states, one stock.** Let the stock go to 120, 100 or 90. Replicating needs three equations in two
# unknowns $(\Delta, B)$: usually impossible. And the risk-neutral $q$ is no longer unique — two equations
# (probabilities add to 1, stock grows at $R$) for three unknowns — so no-arbitrage only gives a *range* of
# prices. That market is **incomplete**.

# %%
states = np.array([120.0, 100.0, 90.0])
payoff3 = np.maximum(states - Kc, 0)
A = np.column_stack([states, np.full(3, R)])               # rows: Δ S_state + B R
coef, resid, *_ = np.linalg.lstsq(A, payoff3, rcond=None)
assert resid[0] > 1e-3                                       # best stock+bond copy still misses

# q_m = t is free; q_u, q_d follow from Σq = 1 and Σ q S = R S0; all must be > 0  =>  0 < t < 0.75
ts = np.linspace(0.001, 0.749, 200)
qu = (R * S_0 - 90 - 10 * ts) / 30
qd = 1 - ts - qu
assert np.all(qu > 0) and np.all(qd > 0)
prices3 = (qu * payoff3[0] + ts * payoff3[1] + qd * payoff3[2]) / R
print(f"no-arbitrage prices range from {prices3.min():.3f} to {prices3.max():.3f}")
assert prices3.max() - prices3.min() > 4                    # not one price but an interval

# %% [markdown]
# **The continuous picture.** Take a "stock" whose price is a Brownian motion $W^1$ (and $r = 0$). The claim
# $(W^1_T)^2$ is replicable: by Ito, $(W^1_T)^2 = T + \int_0^T 2W^1_t\,dW^1_t$ — start with $T$ in cash and hold
# $2W^1_t$ shares. With $n$ rebalances the leftover is $\sum\big((\Delta W)^2 - dt\big)$, of variance $2T^2/n \to 0$.
# A claim on an **independent** $W^2_T$ is different: no trading in $W^1$ can touch it, and the leftover keeps
# variance $T$ however often you trade.

# %%
n_steps, n_paths = 500, 20_000
dt = T / n_steps
dW1 = g.standard_normal((n_paths, n_steps)) * np.sqrt(dt)
W2_T = g.standard_normal(n_paths) * np.sqrt(T)
W1 = np.cumsum(dW1, axis=1)
W1_left = np.hstack([np.zeros((n_paths, 1)), W1[:, :-1]])
hedge_gain = np.sum(2 * W1_left * dW1, axis=1)             # holding 2W shares, left-point (M3)
left1 = W1[:, -1] ** 2 - (T + hedge_gain)
assert mc.estimate(left1**2).contains(2 * T**2 / n_steps)   # leftover variance 2T²/n: shrinks with n
assert mc.estimate(W2_T**2).contains(T)                     # the W² claim: leftover variance stays T

# %% [markdown]
# ## Solved exercises
#
# **Exercise 1.** Price a one-year at-the-money **put** on a 2-step CRR tree by hand
# ($S_0 = K = 100$, $r = 5\%$, $\sigma = 20\%$).
#
# *Solution.* (1) $dt = 0.5$, $u = e^{0.2\sqrt{0.5}} = 1.1519$, $d = 1/u$, $q = (e^{0.025} - d)/(u - d)$.
# (2) Expiry nodes $S u^2, S, S d^2$ with put payoffs $0, 0, K - S d^2$.
# (3) One step back: discount the $q$-average of the two children, twice.

# %%
dt2 = T / 2
u2, d2_ = np.exp(sigma * np.sqrt(dt2)), np.exp(-sigma * np.sqrt(dt2))
q2 = (np.exp(r * dt2) - d2_) / (u2 - d2_)
disc = np.exp(-r * dt2)
leaves = np.maximum(K - S0 * np.array([u2**2, 1.0, d2_**2]), 0)          # up-up, up-down, down-down
mid = disc * (q2 * leaves[:-1] + (1 - q2) * leaves[1:])                 # time dt: up node, down node
put_hand = disc * (q2 * mid[0] + (1 - q2) * mid[1])
print(f"u = {u2:.4f}, q = {q2:.4f}, 2-step put = {put_hand:.4f}")
assert abs(put_hand - pricing.crr_tree(S0, K, r, sigma, T, 2, payoff=put)["price"]) < 1e-12
assert leaves[0] == 0 and leaves[1] == 0 and leaves[2] > 0

# %% [markdown]
# **Exercise 2.** The market quotes the canonical call at 12.00. What volatility does that imply?
#
# *Solution.* The call price rises with $\sigma$ (vega $> 0$), so there is exactly one $\sigma$ with
# $C(\sigma) = 12$. Bisection: keep an interval $[\text{lo}, \text{hi}]$ with $C(\text{lo}) < 12 < C(\text{hi})$
# and halve it.

# %%
assert G["vega"] > 0
lo, hi = 0.01, 2.0
for _ in range(60):
    midv = 0.5 * (lo + hi)
    lo, hi = (midv, hi) if pricing.bs_call(S0, K, r, midv, T) < 12.0 else (lo, midv)
iv = 0.5 * (lo + hi)
print(f"implied volatility = {iv:.6f}")
assert abs(pricing.bs_call(S0, K, r, iv, T) - 12.0) < 1e-9
assert iv > sigma                                            # dearer than BS at 20% ⇒ higher implied vol

# %% [markdown]
# **Exercise 3.** A **digital** call pays 1 if $S_T > K$. Price it three ways.
#
# *Solution.* By §6 step (2), the price is $e^{-rT}N(d_2)$. Quadrature and Monte Carlo use the payoff directly.
# The PDE route still works, but the payoff *jumps* at $K$, so Crank–Nicolson drops to order 1: doubling the
# grid only **halves** the error. Smooth payoffs are a gift.

# %%
digital = lambda S: (np.asarray(S) > K).astype(float)
dig_exact = np.exp(-r * T) * norm.cdf(d2)
assert abs(pricing.risk_neutral_price(S0, K, r, sigma, T, payoff=digital) - dig_exact) < 1e-10
assert mc.estimate(np.exp(-r * T) * digital(ST_Q)).contains(dig_exact)
dig_err = [abs(pricing.pde_price(S0, K, r, sigma, T, payoff=digital, nx=nx, nt=nt) - dig_exact)
           for nx, nt in [(400, 200), (800, 400), (1600, 800)]]
print("digital PDE errors:", [f"{e:.1e}" for e in dig_err])
assert all(1.7 < dig_err[i] / dig_err[i + 1] < 2.3 for i in range(2))   # order 1, not 2
assert dig_err[-1] < 2e-3

# %% [markdown]
# ## Summary
#
# * One period: replication gives a price that ignores the real probabilities; $q \in (0,1)$ ⟺ no arbitrage.
# * The CRR tree is many one-period models; by the CLT it converges to Black–Scholes, zig-zagging, error $\sim 1/N$.
# * Delta hedging works: error std $\propto 1/\sqrt n$, mean $\approx 0$ for any real drift $\mu$.
# * Ito + a riskless portfolio give the Black–Scholes PDE; Feynman–Kac says its solution is a discounted
#   $Q$-expectation. Crank–Nicolson solves it with error $\propto$ grid² (for a smooth enough payoff).
# * Put–call parity holds on every route; completeness (one asset per source of risk) is why the price is unique.
#
# **Next:** `exercises/m07.py`, then Module 8 (Monte Carlo done carefully).
#
# ## Canonical thread — the finale
#
# Three independent routes to the one-year ATM call of `stochcalc/canonical.py`: **hedging** (a 4000-step
# replication tree, odd/even averaged), the **PDE** (Crank–Nicolson on a fine grid) and the **expectation**
# (exact quadrature). Each must match the closed form and each other to `canonical.TOL` = 1e-4.

# %%
routes = canonical.all_routes()
for name, v in routes.items():
    print(f"{name:>12}: {v:.6f}")
vals = list(routes.values())
for i in range(len(vals)):
    for j in range(i + 1, len(vals)):
        assert abs(vals[i] - vals[j]) < canonical.TOL, (list(routes)[i], list(routes)[j])
print(f"all four agree to {canonical.TOL}")
