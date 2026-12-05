# %% [markdown]
# # Module 1 — Information, Conditional Expectation and Martingales
#
# **Read alongside:** textbook lessons 6 (partitions and total probability), 10 (the binomial distribution),
# 13 (expectation and variance) and 18 (two-stage models). **Calculus needed:** almost none — M0 §1 for the
# derivative of the coin's moment generating function in exercise 1, and nothing else. This module is pure
# averaging on finite trees.
#
# **What this module is for.** A price today is a *best guess* of tomorrow's value given what we know today.
# To say that precisely we need three things: a way to describe "what we know at time $k$" (a
# **filtration**), a way to average over what we don't know yet (**conditional expectation**), and a name
# for a process whose best guess of its own future is its present value (a **martingale**). On a coin-toss
# tree every one of these is a finite sum, so every claim below is checked *exactly*, by enumerating all
# paths, before it is checked by simulation.
#
# | Idea | Plain meaning | Where it comes back |
# |---|---|---|
# | filtration $\mathcal F_k$ | what you know after $k$ tosses: the first $k$ results | every "adapted" process, Modules 3–8 |
# | atom of $\mathcal F_k$ | a group of paths you cannot tell apart yet | conditional expectation |
# | $E[X \mid \mathcal F_k]$ | average of $X$ over the paths you cannot rule out | pricing: price = conditional expectation |
# | martingale | a fair game: best guess of tomorrow = today | discounted prices under $Q$ (Modules 6–7) |
# | stopping time | a rule "stop now" that uses only the past | barrier options, American exercise |
# | optional stopping | a fair game stays fair when you stop by such a rule | gambler's ruin, first-passage results in Module 2 |
#
# Every `assert` below is a claim. If the notebook runs to the end, every claim held.

# %%
import numpy as np
import matplotlib.pyplot as plt

from stochcalc import canonical, discrete, montecarlo, pricing, rng

g = rng(101)

# %% [markdown]
# ## 1. Information as a filtration on the coin-toss tree
#
# Toss a coin $n$ times; each toss is $X_i = +1$ (up) or $-1$ (down). The sample space $\Omega$ is the
# set of all $2^n$ sequences, and the walk is $S_k = X_1 + \dots + X_k$ with $S_0 = 0$.
#
# After $k$ tosses you know the first $k$ results and nothing else. So the paths split into groups that
# share the same first $k$ tosses: you know *which group* you are in, but not which path inside it.
# These groups are the **atoms** of $\mathcal F_k$. There are $2^k$ of them, each holding $2^{n-k}$ paths.
# The sequence $\mathcal F_0 \subset \mathcal F_1 \subset \dots \subset \mathcal F_n$ is the **filtration**:
# information only ever grows.
#
# A random variable $Y$ is **$\mathcal F_k$-measurable** ("known at time $k$") when it is constant on
# every atom of $\mathcal F_k$ — paths you cannot tell apart must give the same value.

# %%
n = 4
paths = discrete.coin_paths(n)          # 16 rows of +1/-1
S = discrete.walk(paths)                # S[:, k] = S_k, shape (16, 5)


def atoms(paths, k):
    """Groups of path indices that share their first k tosses (the atoms of F_k)."""
    groups = {}
    for i, row in enumerate(paths):
        groups.setdefault(tuple(row[:k]), []).append(i)
    return list(groups.values())


def known_at(values, paths, k):
    """True if `values` is constant on every atom of F_k."""
    return all(np.allclose(values[idx], values[idx[0]]) for idx in atoms(paths, k))


assert paths.shape == (2**n, n)
assert [len(atoms(paths, k)) for k in range(n + 1)] == [1, 2, 4, 8, 16]      # 2^k atoms
assert all(len(a) == 2 ** (n - 2) for a in atoms(paths, 2))                  # each holds 2^(n-k) paths
assert known_at(S[:, 2], paths, 2) and not known_at(S[:, 2], paths, 1)       # S_2 is known at time 2, not 1
assert all(known_at(S[:, 1], paths, k) for k in range(1, n + 1))             # information is never lost
running_max = S[:, :3].max(axis=1)
assert known_at(running_max, paths, 2) and not known_at(S[:, 3], paths, 2)

# %% [markdown]
# The picture: all 16 walks of length 4 (slightly jittered so they don't overlap). The highlighted bundle
# is the atom "first two tosses were up, up". Standing at time 2 on that atom, you know you are somewhere
# in the bundle, and the four possible futures fan out to the right.

# %%
fig, ax = plt.subplots(figsize=(6.5, 3.5))
in_atom = (paths[:, 0] == 1) & (paths[:, 1] == 1)
for i, row in enumerate(S):
    jitter = 0.06 * (i - 7.5) / 7.5
    ax.plot(range(n + 1), row + jitter, color="C3" if in_atom[i] else "0.75", lw=2 if in_atom[i] else 1)
ax.axvline(2, color="k", ls=":", lw=1)
ax.set_xlabel("toss k"); ax.set_ylabel("$S_k$")
ax.set_title("16 coin walks; red = the atom {up, up} of $\\mathcal{F}_2$")
plt.show()

# %% [markdown]
# ## 2. Conditional expectation is averaging over an atom
#
# $E[X \mid \mathcal F_k]$ is a *random variable*: on each path, it is the probability-weighted average of $X$
# over that path's atom of $\mathcal F_k$:
# $$ E[X \mid \mathcal F_k](\omega) = \frac{\sum_{\omega' \in A(\omega)} P(\omega')\,X(\omega')}{\sum_{\omega' \in A(\omega)} P(\omega')}, $$
# where $A(\omega)$ is the atom containing $\omega$. This is lesson 18's two-stage model: first-stage outcome
# known, second-stage averaged out. `discrete.cond_expectation` does exactly this.
#
# **By hand on one atom.** Fair coin, atom "first toss up" (8 paths). $S_4$ on those paths is
# $1 + (X_2 + X_3 + X_4)$, and the last three tosses average to 0, so the average is $1 = S_1$.

# %%
up_first = paths[:, 0] == 1
assert S[up_first, n].mean() == 1.0                                          # by hand: average over the atom
ce = discrete.cond_expectation(S[:, n].astype(float), paths, 1)
assert np.allclose(ce[up_first], 1.0) and np.allclose(ce[~up_first], -1.0)  # the library agrees

# fair coin: E[S_n | F_k] = S_k for every k (the future tosses average to zero)
for k in range(n + 1):
    assert np.allclose(discrete.cond_expectation(S[:, n].astype(float), paths, k), S[:, k])

# biased coin, P(up) = p: each future toss adds 2p - 1 on average
p = 0.6
for k in range(n + 1):
    assert np.allclose(discrete.cond_expectation(S[:, n].astype(float), paths, k, p), S[:, k] + (n - k) * (2 * p - 1))

# %% [markdown]
# **The rules, each checked by enumeration** (biased coin $p = 0.6$, and a deliberately non-linear
# $X = S_4^2 + S_3$ so nothing is trivially true):
#
# (1) **Averaging out:** $E\big[E[X\mid\mathcal F_k]\big] = E[X]$ — the best guess is right on average.
#
# (2) **Tower property:** for $j \ge k$, $E\big[E[X\mid\mathcal F_j]\,\big|\,\mathcal F_k\big] = E[X\mid\mathcal F_k]$ —
# guessing today what you will guess tomorrow is the same as guessing today. The *smaller* information wins.
#
# (3) **Taking out what is known:** if $Y$ is $\mathcal F_k$-measurable, $E[YX\mid\mathcal F_k] = Y\,E[X\mid\mathcal F_k]$ —
# a known factor is a constant on each atom, so it comes out of the average.
#
# (4) **Independence:** a toss after time $k$ tells you nothing new: $E[X_{k+1}\mid\mathcal F_k] = E[X_{k+1}] = 2p-1$.
#
# (5) **Best guess:** among everything known at time $k$, $E[X\mid\mathcal F_k]$ has the smallest mean squared error.

# %%
w = discrete.path_probs(paths, p)
CE = lambda vals, k: discrete.cond_expectation(np.asarray(vals, float), paths, k, p)
X = S[:, 4] ** 2 + S[:, 3]
E = lambda vals: float(np.dot(w, vals))                      # plain expectation

assert abs(w.sum() - 1) < 1e-12
assert abs(E(CE(X, 2)) - E(X)) < 1e-12                                           # (1)
assert all(np.allclose(CE(CE(X, j), k), CE(X, k)) for k in range(5) for j in range(k, 5))   # (2)
Y = S[:, 2] * np.exp(S[:, 1])                                                     # known at time 2
assert np.allclose(CE(Y * X, 2), Y * CE(X, 2))                                    # (3)
assert np.allclose(CE(paths[:, 2], 2), 2 * p - 1)                                 # (4): X_3 given F_2
mse = lambda guess: E((X - guess) ** 2)
best = CE(X, 2)
assert all(mse(best + c * S[:, 2]) > mse(best) for c in [-0.3, 0.1, 0.5])         # (5)

# %% [markdown]
# ## 3. Martingales: fair games
#
# A process $M_0, M_1, \dots$ that is known at each time ("adapted") is a **martingale** if
# $$ E[M_{k+1} \mid \mathcal F_k] = M_k \quad\text{for every } k. $$
# In words: given everything so far, the expected next value is the current value. A consequence (take
# $E$ of both sides and use rule (1)): $E[M_k] = M_0$ for all $k$ — a fair game has a flat expected value.
#
# Three martingales from the coin, with the one-step derivation of each:
#
# * **Fair walk $S_k$:** $E[S_k + X_{k+1}\mid\mathcal F_k] = S_k + 0$.
# * **$S_k^2 - k$ (fair coin):** (1) $(S_k + X)^2 = S_k^2 + 2S_kX + X^2$; (2) $X^2 = 1$ always and $E[X]=0$, so
#   $E[S_{k+1}^2\mid\mathcal F_k] = S_k^2 + 1$; (3) subtract $k+1$: $E[S_{k+1}^2 - (k+1)\mid\mathcal F_k] = S_k^2 - k$.
#   The "$-k$" removes the steady upward drift of $S_k^2$ — the first appearance of the idea that becomes
#   quadratic variation in Module 3.
# * **Exponential martingale (biased coin):** with $q = 1-p$, $Z_k = (q/p)^{S_k}$.
#   (1) $E[(q/p)^{X}] = p\cdot\frac qp + q\cdot\frac pq = q + p = 1$; (2) so
#   $E[Z_{k+1}\mid\mathcal F_k] = Z_k\,E[(q/p)^{X_{k+1}}] = Z_k$ (taking out what is known, then independence).
#   More generally $e^{\theta S_k}/\varphi(\theta)^k$ is a martingale where $\varphi(\theta) = pe^\theta + qe^{-\theta}$;
#   $\theta = \log(q/p)$ is the choice that makes $\varphi = 1$.
#
# A biased walk is **not** a martingale, but subtracting its drift fixes it: $S_k - k(2p-1)$ is.

# %%
n = 6
paths = discrete.coin_paths(n)
S = discrete.walk(paths).astype(float)
k_idx = np.arange(n + 1)


def one_step_fair(M, p):
    """Max over k of |E[M_{k+1} | F_k] - M_k|: zero exactly when M is a martingale."""
    return max(np.max(np.abs(discrete.cond_expectation(M[:, k + 1], paths, k, p) - M[:, k])) for k in range(n))


p, q = 0.6, 0.4
theta = 0.7
phi = p * np.exp(theta) + q * np.exp(-theta)
assert one_step_fair(S, 0.5) < 1e-12                                   # fair walk
assert one_step_fair(S**2 - k_idx, 0.5) < 1e-12                        # S^2 - k
assert abs(one_step_fair(S**2, 0.5) - 1.0) < 1e-12                     # S^2 alone drifts up by exactly 1
assert one_step_fair((q / p) ** S, p) < 1e-12                          # (q/p)^S, biased coin
assert one_step_fair(np.exp(theta * S) / phi**k_idx, p) < 1e-12        # e^{θS}/φ(θ)^k
assert abs(one_step_fair(S, p) - (2 * p - 1)) < 1e-12                  # biased walk is not fair ...
assert one_step_fair(S - k_idx * (2 * p - 1), p) < 1e-12               # ... until its drift is removed

# flat expectation: E[M_k] = M_0 for every k
wp = discrete.path_probs(paths, p)
assert np.allclose(wp @ ((q / p) ** S), 1.0)

# %% [markdown]
# ## 4. Stopping times: "stop now" using only the past
#
# A **stopping time** $\tau$ is a random time such that the event $\{\tau \le k\}$ is known at time $k$:
# looking at the first $k$ tosses, you can say whether you have already stopped. "Stop the first time the
# walk hits $\pm 2$" is one. "Stop at the time the walk reaches its highest point over the whole game" is
# **not** — at that moment you do not yet know the walk won't go higher later.
#
# **Optional stopping, the bounded case.** If $M$ is a martingale and $\tau \le n$ is a bounded stopping time,
# then $E[M_\tau] = M_0$. You cannot turn a fair game into a favourable one by a clever stopping rule that
# looks only at the past. Checked here exactly, on the 64 paths of the $n = 6$ tree.

# %%
def first_hit(S, levels, cap):
    """First k with S_k in `levels`, or `cap` if that never happens (rows = paths)."""
    hit = np.isin(S, levels)
    return np.where(hit.any(axis=1), hit.argmax(axis=1), cap)


def is_stopping_time(tau, paths):
    return all(known_at((tau <= k).astype(float), paths, k) for k in range(paths.shape[1] + 1))


tau = first_hit(S, [-2, 2], n)
peak = S.argmax(axis=1)                       # first time the path is at its overall maximum
assert is_stopping_time(tau, paths)
assert not is_stopping_time(peak, paths)

rows = np.arange(len(S))
S_tau = S[rows, tau]
w_fair = discrete.path_probs(paths, 0.5)
assert abs(w_fair @ S_tau) < 1e-12                              # E[S_τ] = 0
assert abs(w_fair @ (S_tau**2 - tau)) < 1e-12                   # E[S_τ² − τ] = 0
assert w_fair @ S[rows, peak] > 1                               # peeking at the future "beats" a fair game

# Wald's identity for a biased coin: E[S_τ] = (2p − 1) E[τ]  (optional stopping for S_k − k(2p−1))
assert abs(wp @ S[rows, tau] - (2 * p - 1) * (wp @ tau)) < 1e-12

# %% [markdown]
# ## 5. Gambler's ruin: optional stopping does the algebra
#
# You start at 0 and bet 1 on each toss until you are up $b$ or down $a$. Let $\tau$ be that exit time.
# It is not bounded, but the walk stays between $-a$ and $b$ before $\tau$, which is enough for optional stopping.
#
# **Fair coin, probability of ruin.** (1) $E[S_\tau] = S_0 = 0$. (2) $S_\tau$ is $-a$ with probability $P_{\text{ruin}}$
# and $b$ otherwise, so $-a\,P_{\text{ruin}} + b\,(1 - P_{\text{ruin}}) = 0$. (3) Solve: $P_{\text{ruin}} = \dfrac{b}{a+b}$.
#
# **Fair coin, expected duration.** (1) $E[S_\tau^2 - \tau] = 0$. (2) $E[\tau] = E[S_\tau^2] = a^2 \frac{b}{a+b} + b^2 \frac{a}{a+b}$.
# (3) $= \frac{ab(a+b)}{a+b} = ab$.
#
# **Biased coin.** Use $Z = (q/p)^S$ and write $r = q/p$: (1) $E[r^{S_\tau}] = 1$; (2)
# $P_{\text{ruin}} r^{-a} + (1 - P_{\text{ruin}}) r^{b} = 1$; (3) $P_{\text{ruin}} = \dfrac{1 - r^b}{r^{-a} - r^b}$.
# For the duration use Wald: $E[\tau] = E[S_\tau]/(2p-1)$.

# %%
a, b = 3, 5
hit_low, steps = discrete.simulate_exit(a, b, 20_000, g)
ruin = montecarlo.estimate(hit_low)
dur = montecarlo.estimate(steps)
print("fair:   P(ruin)", ruin, " theory", b / (a + b), "|  E[tau]", dur, " theory", a * b)
assert discrete.ruin_probability(a, b) == b / (a + b) and discrete.ruin_duration(a, b) == a * b
assert ruin.contains(b / (a + b))
assert dur.contains(a * b)

a, b, p = 10, 10, 0.47
q = 1 - p
r = q / p
P_ruin = (1 - r**b) / (r ** (-a) - r**b)
E_tau = (b * (1 - P_ruin) - a * P_ruin) / (2 * p - 1)
assert abs(P_ruin - discrete.ruin_probability(a, b, p)) < 1e-12    # same formula, rearranged
hit_low, steps = discrete.simulate_exit(a, b, 20_000, g, p=p)
ruin, dur = montecarlo.estimate(hit_low), montecarlo.estimate(steps)
print(f"biased: P(ruin) {ruin}  theory {P_ruin:.5f} |  E[tau] {dur}  theory {E_tau:.3f}")
assert ruin.contains(P_ruin) and dur.contains(E_tau)
assert P_ruin > 0.6        # a 3% edge against you over a 10-vs-10 game: ruin is likely, not 50/50

# %% [markdown]
# The whole curve: ruin probability against starting capital $a$ with $a + b = 10$, fair and with $p = 0.47$.
# The fair curve is a straight line; a small bias bends it hard.

# %%
fig, ax = plt.subplots(figsize=(6.5, 3.5))
aa = np.arange(1, 10)
for pp, col in [(0.5, "C0"), (0.47, "C3")]:
    theory = np.array([discrete.ruin_probability(ai, 10 - ai, pp) for ai in aa])
    sims = [montecarlo.estimate(discrete.simulate_exit(ai, 10 - ai, 2_000, g, p=pp)[0]) for ai in aa]
    assert all(est.contains(th) for est, th in zip(sims, theory))
    ax.plot(aa, theory, color=col, label=f"theory, p = {pp}")
    ax.errorbar(aa, [s.mean for s in sims], yerr=[2 * s.stderr for s in sims], fmt="o", color=col, ms=4)
ax.set_xlabel("starting capital a (target is a + b = 10)"); ax.set_ylabel("P(ruin)")
ax.set_title("Gambler's ruin: theory (lines) vs 2,000 simulated gamblers (dots ± 2 SE)")
ax.legend(); plt.show()

# %% [markdown]
# ## 6. A stopping time that is NOT allowed: the doubling strategy
#
# Bet 1 on a fair coin. Each time you lose, double the stake. Stop at the first win. If the first win
# comes on toss $\tau$, you have lost $1 + 2 + \dots + 2^{\tau-2} = 2^{\tau-1} - 1$ and then won $2^{\tau-1}$:
# your gain is **always exactly +1**. $\tau$ is a perfectly good stopping time and it is finite with
# probability 1 ($E[\tau] = 2$). So $E[\text{gain at }\tau] = 1 \ne 0$ — optional stopping fails. Why?
#
# The fine print of optional stopping needs *something* to be bounded: $\tau$ itself, or the game's value
# before $\tau$, or the bet sizes together with $E[\tau]$. Here the stakes $2^{k-1}$ grow without bound, and the
# loss you must survive before the win has expected value
# $$ \sum_{k\ge1} 2^{-k}\,(2^{k-1} - 1) = \sum_{k \ge 1} \big(\tfrac12 - 2^{-k}\big) = \infty. $$
# Any real gambler has a limit. With room for at most $N$ bets, $\tau \wedge N$ is bounded, the game is
# fair again, and the gain is $+1$ with probability $1 - 2^{-N}$ and $-(2^N - 1)$ with probability $2^{-N}$.
#
# The strategy is a **martingale transform**: gain $= \sum_k H_k X_k$ with a stake $H_k$ that is decided before
# toss $k$ (it depends only on tosses $1..k-1$). Such a sum of a fair game with "predictable" stakes is a
# martingale — exactly the discrete version of the Ito integral in Module 3.

# %%
N = 6
paths = discrete.coin_paths(N)
won_before = np.concatenate([np.zeros((len(paths), 1), bool), np.cumsum(paths == 1, axis=1)[:, :-1] > 0], axis=1)
losses_before = np.concatenate([np.zeros((len(paths), 1)), np.cumsum(paths == -1, axis=1)[:, :-1]], axis=1)
H = np.where(won_before, 0.0, 2.0**losses_before)            # stake: 2^(losses so far) until the first win
G = discrete.walk(H * paths)                                  # G_k = sum_{i<=k} H_i X_i
w6 = discrete.path_probs(paths, 0.5)
assert all(np.allclose(discrete.cond_expectation(G[:, k + 1], paths, k), G[:, k]) for k in range(N))  # martingale
assert abs(w6 @ G[:, N]) < 1e-12                                       # capped game: E[gain] = 0 exactly
assert set(np.unique(G[:, N])) == {1.0, -(2.0**N - 1)}                 # +1, or one catastrophic loss
assert abs(np.mean(G[:, N] == -(2**N - 1)) - 2.0**-N) < 1e-15          # ... with probability 2^-N

# expected loss suffered before the win (counting only rounds that end in a win), as the cap N grows
pre_win_loss = lambda N: sum(2.0**-k * (2 ** (k - 1) - 1) for k in range(1, N + 1))
for N in [5, 10, 20, 40]:
    assert abs(pre_win_loss(N) - (N / 2 - (1 - 2.0**-N))) < 1e-9       # grows like N/2: no finite limit

# simulate uncapped doublers: every one ends +1, but the bankroll they needed is wild
tau = g.geometric(0.5, size=20_000)
gain = 2.0 ** (tau - 1) - (2.0 ** (tau - 1) - 1)
needed = 2.0 ** (tau - 1) - 1
assert np.all(gain == 1.0)
print("largest bankroll needed by one of 20,000 doublers:", f"{needed.max():,.0f}")

fig, ax = plt.subplots(figsize=(6.5, 3.2))
ax.plot([5, 10, 20, 40], [pre_win_loss(N) for N in [5, 10, 20, 40]], "o-")
ax.set_xlabel("maximum number of bets N"); ax.set_ylabel("expected loss before the win")
ax.set_title("Doubling: the loss you must survive grows without bound as N grows")
plt.show()

# %% [markdown]
# ## 7. Solved exercises
#
# **Exercise 1.** Fair coin. Find $E[S_4^2 \mid \mathcal F_2]$.
#
# (1) Split the future off: $S_4 = S_2 + Y$ with $Y = X_3 + X_4$, independent of $\mathcal F_2$, $E[Y] = 0$, $E[Y^2] = 2$.
# (2) Expand: $E[(S_2+Y)^2\mid\mathcal F_2] = S_2^2 + 2S_2E[Y] + E[Y^2]$ (taking out what is known, then independence).
# (3) Answer: $S_2^2 + 2$. (Same as the martingale $S_k^2 - k$ says: $E[S_4^2 - 4\mid\mathcal F_2] = S_2^2 - 2$.)

# %%
P4 = discrete.coin_paths(4); S4 = discrete.walk(P4).astype(float)
assert np.allclose(discrete.cond_expectation(S4[:, 4] ** 2, P4, 2), S4[:, 2] ** 2 + 2)

# %% [markdown]
# **Exercise 2.** At roulette a bet on red wins with probability $p = 18/38$. You have \$30, bet \$1 at a time,
# and quit when you reach \$40 or go broke. Find the probability you reach \$40 and the expected number of bets.
#
# (1) In walk terms $a = 30$ (down 30 is broke), $b = 10$. (2) $r = q/p = 20/18$.
# (3) $P(\text{reach }40) = 1 - P_{\text{ruin}} = \dfrac{1 - r^{a}}{1 - r^{a+b}}$ (the library's form) $\approx 0.339$.
# (4) Wald: $E[\tau] = \dfrac{10\,P(\text{reach}) - 30\,P_{\text{ruin}}}{2p - 1} \approx 312$ bets.
# Compare with a fair coin: you would reach \$40 with probability $3/4$, after $300$ bets on average.

# %%
p = 18 / 38
P_win = 1 - discrete.ruin_probability(30, 10, p)
E_bets = (10 * P_win - 30 * (1 - P_win)) / (2 * p - 1)
print(f"P(reach $40) = {P_win:.4f},  E[bets] = {E_bets:.1f}")
assert abs(P_win - (1 - (20 / 18) ** 30) / (1 - (20 / 18) ** 40)) < 1e-12
hit_low, steps = discrete.simulate_exit(30, 10, 4_000, g, p=p)
assert montecarlo.estimate(~hit_low).contains(P_win) and montecarlo.estimate(steps).contains(E_bets)

# %% [markdown]
# **Exercise 3.** Show $M_k = S_k^3 - 3kS_k$ is a martingale for the fair coin.
#
# (1) $E[(S_k + X)^3\mid\mathcal F_k] = S_k^3 + 3S_k^2E[X] + 3S_kE[X^2] + E[X^3] = S_k^3 + 3S_k$ (since $E[X]=E[X^3]=0$, $X^2=1$).
# (2) $E[3(k+1)S_{k+1}\mid\mathcal F_k] = 3(k+1)S_k$.
# (3) Subtract: $E[M_{k+1}\mid\mathcal F_k] = S_k^3 + 3S_k - 3(k+1)S_k = S_k^3 - 3kS_k = M_k$. ∎

# %%
n = 6
paths = discrete.coin_paths(n)
S = discrete.walk(paths).astype(float)
assert one_step_fair(S**3 - 3 * k_idx * S, 0.5) < 1e-12

# %% [markdown]
# ## Canonical thread
#
# The option in `stochcalc/canonical.py` will be priced as "the discounted average payoff". On a
# Cox–Ross–Rubinstein tree (stock goes up by $u = e^{\sigma\sqrt{\Delta t}}$ or down by $1/u$ each step) the
# averaging probability is the risk-neutral $q = (e^{r\Delta t} - d)/(u - d)$, and the defining property of $q$ is
# that the **discounted stock price $e^{-rk\Delta t}S_k$ is a martingale**. Then the option price is
# $E_q[e^{-rT}(S_T - K)^+]$ — a plain enumeration over coin paths. With only 10 steps the tree is coarse
# (Module 7 refines it until it agrees with Black–Scholes to four decimals).

# %%
P = canonical.PARAMS
N = 10
dt = P["T"] / N
u = np.exp(P["sigma"] * np.sqrt(dt)); d = 1 / u
qrn = (np.exp(P["r"] * dt) - d) / (u - d)
paths = discrete.coin_paths(N)
stock = P["S0"] * u ** discrete.walk(paths).astype(float)            # S_k on every path
disc_stock = stock * np.exp(-P["r"] * dt * np.arange(N + 1))
assert all(np.allclose(discrete.cond_expectation(disc_stock[:, k + 1], paths, k, qrn), disc_stock[:, k]) for k in range(N))
price = np.exp(-P["r"] * P["T"]) * discrete.path_probs(paths, qrn) @ np.maximum(stock[:, N] - P["K"], 0)
assert abs(price - pricing.crr_tree(**P, N=N)["price"]) < 1e-10        # enumeration = the library's tree
print(f"10-step tree: {price:.4f}   Black-Scholes: {canonical.closed_form():.4f}")
assert abs(price - canonical.closed_form()) < 0.5                     # coarse, but already in the right place

# %% [markdown]
# ## Summary
#
# * A filtration is information growing toss by toss; its atoms are the groups of paths you cannot yet tell apart.
# * $E[X\mid\mathcal F_k]$ averages $X$ over the atom you are in. Tower property, taking out what is known and
#   independence are all just facts about averaging over groups.
# * A martingale is a fair game: $S_k$, $S_k^2 - k$, $(q/p)^{S_k}$, and any fair game with stakes chosen in advance.
# * Optional stopping turns martingales into answers: gambler's ruin probability $b/(a+b)$ and duration $ab$.
# * It needs fine print: the doubling strategy is a stopping time with unbounded stakes, and it "wins" only
#   because it ignores the infinite bankroll it would need.
#
# **Next:** `exercises/m01.py`, then Module 2.
