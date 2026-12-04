"""Module 7: Black-Scholes and the three independent ways to reach it.

1. Hedging      - build the option out of stock and bond, step by step (binomial tree).
2. PDE          - Feynman-Kac turns the price into the solution of a PDE (Crank-Nicolson).
3. Expectation  - the price is a discounted average under the risk-neutral measure (quadrature).
"""

from __future__ import annotations

from typing import Callable

import numpy as np
from scipy import integrate
from scipy.linalg import solve_banded
from scipy.stats import norm

Payoff = Callable[[np.ndarray], np.ndarray]


def call_payoff(K: float) -> Payoff:
    return lambda S: np.maximum(np.asarray(S) - K, 0.0)


def put_payoff(K: float) -> Payoff:
    return lambda S: np.maximum(K - np.asarray(S), 0.0)


# ---------------------------------------------------------------- closed form

def _d1d2(S, K, r, sigma, T):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return d1, d1 - sigma * np.sqrt(T)


def bs_call(S, K, r, sigma, T):
    d1, d2 = _d1d2(S, K, r, sigma, T)
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)


def bs_put(S, K, r, sigma, T):
    d1, d2 = _d1d2(S, K, r, sigma, T)
    return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)


def bs_greeks(S, K, r, sigma, T) -> dict[str, float]:
    """Call Greeks: sensitivities of the price to S, S again, sigma, time and r."""
    d1, d2 = _d1d2(S, K, r, sigma, T)
    disc = K * np.exp(-r * T)
    return {
        "delta": norm.cdf(d1),
        "gamma": norm.pdf(d1) / (S * sigma * np.sqrt(T)),
        "vega": S * norm.pdf(d1) * np.sqrt(T),
        # theta = dV/dt with calendar time running forward (usually negative)
        "theta": -S * norm.pdf(d1) * sigma / (2 * np.sqrt(T)) - r * disc * norm.cdf(d2),
        "rho": T * disc * norm.cdf(d2),
    }


# ---------------------------------------------------------------- route 1: hedging

def crr_tree(S0, K, r, sigma, T, N, payoff: Payoff | None = None, american: bool = False):
    """Cox-Ross-Rubinstein tree priced by replication.

    At every node the option is copied by Delta shares plus B in the bank;
    the cost of that copy is the price. Returns dict(price, delta, bond).
    """
    payoff = payoff or call_payoff(K)
    dt = T / N
    u = np.exp(sigma * np.sqrt(dt))
    d = 1 / u
    growth = np.exp(r * dt)
    q = (growth - d) / (u - d)  # risk-neutral up-probability, forced by no arbitrage
    j = np.arange(N + 1)
    S = S0 * u ** (N - 2 * j)
    V = payoff(S)
    delta = bond = np.nan
    for n in range(N - 1, -1, -1):
        S = S0 * u ** (n - 2 * np.arange(n + 1))
        Vu, Vd = V[:-1], V[1:]
        if n == 0:
            delta = (Vu[0] - Vd[0]) / (S[0] * (u - d))
            bond = (u * Vd[0] - d * Vu[0]) / ((u - d) * growth)
        V = (q * Vu + (1 - q) * Vd) / growth
        if american:
            V = np.maximum(V, payoff(S))
    return {"price": float(V[0]), "delta": float(delta), "bond": float(bond), "q": float(q)}


def crr_price(S0, K, r, sigma, T, N, payoff: Payoff | None = None) -> float:
    """Average of the N- and (N+1)-step trees: cancels the odd/even zig-zag."""
    a = crr_tree(S0, K, r, sigma, T, N, payoff)["price"]
    b = crr_tree(S0, K, r, sigma, T, N + 1, payoff)["price"]
    return 0.5 * (a + b)


def delta_hedge(S0, K, r, sigma, T, mu, n_rebalance, n_paths, rng):
    """Sell a call for its BS price, hedge with BS delta under the REAL drift mu.

    Returns the terminal hedging error per path (portfolio - payoff). It does
    not depend on mu on average, and shrinks like 1/sqrt(n_rebalance).
    """
    dt = T / n_rebalance
    S = np.full(n_paths, float(S0))
    cash = np.full(n_paths, float(bs_call(S0, K, r, sigma, T)))
    delta = np.zeros(n_paths)
    for k in range(n_rebalance):
        tau = T - k * dt
        new_delta = bs_greeks(S, K, r, sigma, tau)["delta"]
        cash -= (new_delta - delta) * S
        delta = new_delta
        Z = rng.standard_normal(n_paths)
        S = S * np.exp((mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z)
        cash *= np.exp(r * dt)
    return cash + delta * S - np.maximum(S - K, 0.0)


# ---------------------------------------------------------------- route 2: PDE

def pde_price(S0, K, r, sigma, T, payoff: Payoff | None = None, nx: int = 1200,
              nt: int = 800, width: float = 6.0, rannacher: int = 4) -> float:
    """Feynman-Kac: solve V_tau = 1/2 s^2 V_xx + (r - s^2/2) V_x - r V in x = log S.

    Crank-Nicolson in time (second order), with a few fully implicit
    'Rannacher' steps first to damp the oscillation from the payoff kink.
    The grid is centred so that log S0 sits exactly on a node.
    """
    payoff = payoff or call_payoff(K)
    x0 = np.log(S0)
    half = width * sigma * np.sqrt(T)
    x = np.linspace(x0 - half, x0 + half, 2 * (nx // 2) + 1)
    dx = x[1] - x[0]
    dt = T / nt
    S = np.exp(x)
    V = payoff(S).astype(float)

    a = 0.5 * sigma**2 / dx**2
    b = (r - 0.5 * sigma**2) / (2 * dx)
    lo, di, up = a - b, -2 * a - r, a + b  # L V_i = lo V_{i-1} + di V_i + up V_{i+1}
    m = len(x) - 2  # interior points

    # Far from the strike a payoff is a straight line alpha + beta S, and a
    # straight-line payoff is worth exactly alpha e^{-r tau} + beta S today.
    def linear_fit(s_end):
        s2 = s_end * 1.001
        p1, p2 = (float(payoff(np.array([v]))[0]) for v in (s_end, s2))
        beta = (p2 - p1) / (s2 - s_end)
        return p1 - beta * s_end, beta

    (al_lo, be_lo), (al_hi, be_hi) = linear_fit(S[0]), linear_fit(S[-1])

    def boundary(tau):
        disc = np.exp(-r * tau)
        return al_lo * disc + be_lo * S[0], al_hi * disc + be_hi * S[-1]

    def step(V, tau_new, theta):
        # (I - theta dt L) V_new = (I + (1-theta) dt L) V_old
        rhs = V[1:-1] + (1 - theta) * dt * (lo * V[:-2] + di * V[1:-1] + up * V[2:])
        lo_b, hi_b = boundary(tau_new)
        rhs[0] += theta * dt * lo * lo_b
        rhs[-1] += theta * dt * up * hi_b
        ab = np.zeros((3, m))
        ab[0, 1:] = -theta * dt * up
        ab[1, :] = 1 - theta * dt * di
        ab[2, :-1] = -theta * dt * lo
        out = np.empty_like(V)
        out[1:-1] = solve_banded((1, 1), ab, rhs)
        out[0], out[-1] = lo_b, hi_b
        return out

    for n in range(nt):
        theta = 1.0 if n < rannacher else 0.5
        V = step(V, (n + 1) * dt, theta)
    return float(V[len(x) // 2])


# ---------------------------------------------------------------- route 3: expectation

def risk_neutral_price(S0, K, r, sigma, T, payoff: Payoff | None = None) -> float:
    """e^{-rT} E_Q[payoff(S_T)], integrating against the normal density exactly.

    Under Q, S_T = S0 exp((r - s^2/2) T + s sqrt(T) Z) with Z ~ N(0, 1). The
    integral is split at the strike, where the payoff has its kink.
    """
    payoff = payoff or call_payoff(K)
    m = (r - 0.5 * sigma**2) * T
    v = sigma * np.sqrt(T)

    def f(z):
        return float(payoff(np.array([S0 * np.exp(m + v * z)]))[0]) * norm.pdf(z)

    z_k = (np.log(K / S0) - m) / v
    total = 0.0
    # beyond 12 standard deviations the normal density is below 1e-31: nothing left to add
    for lo, hi in [(-12.0, z_k), (z_k, 12.0)]:
        val, _ = integrate.quad(f, lo, hi, epsabs=1e-12, epsrel=1e-12, limit=200)
        total += val
    return float(np.exp(-r * T) * total)
