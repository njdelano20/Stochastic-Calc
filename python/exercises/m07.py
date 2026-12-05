"""Module 7 exercises: Black-Scholes, three ways.

Replace each `raise NotImplementedError` with your code. Use numpy (and scipy.stats.norm
where it helps). `stochcalc.pricing` is allowed only where a docstring says so. Check yourself with:

    uv run pytest tests/test_ex_m07.py -v

A test is SKIPPED until you attempt the function, then it passes or fails.
"""

import numpy as np


def call_gamma_numeric(S, K, r, sigma, T, h=0.01):
    """Return the Black-Scholes call's gamma (second derivative of price in S) at S,
    computed NUMERICALLY with the central second difference

        (C(S + h) - 2 C(S) + C(S - h)) / h^2.

    You may use stochcalc.pricing.bs_call for C. (M0 section 3.)
    """
    raise NotImplementedError


def one_period_replication(S0, Su, Sd, R, Vu, Vd):
    """One-period, two-state model. The stock goes from S0 to Su or Sd; the bank pays
    gross R per period; a claim pays Vu (up) or Vd (down).

    Return the tuple (delta, bond, price): delta shares plus `bond` in the bank today
    copy the claim in both states, and price = delta * S0 + bond.
    """
    raise NotImplementedError


def binomial_put(S0, K, r, sigma, T, N, american=False):
    """Price a put on an N-step Cox-Ross-Rubinstein tree, written by you (no stochcalc).

    u = exp(sigma sqrt(dt)), d = 1/u, q = (exp(r dt) - d) / (u - d), dt = T / N.
    Start from the payoffs max(K - S, 0) at expiry and step back: discounted q-average
    of the two children. If american=True, at every node take the larger of that and
    the payoff from exercising now. Return the price at time 0 as a float.
    """
    raise NotImplementedError


def implied_vol(price, S0, K, r, T, lo=1e-4, hi=3.0, tol=1e-10):
    """Return the volatility sigma at which the Black-Scholes call price equals `price`,
    found by bisection on [lo, hi] (the call price increases with sigma).
    You may use stochcalc.pricing.bs_call.
    """
    raise NotImplementedError


def mc_call(S0, K, r, sigma, T, n_paths, rng):
    """Monte Carlo price of a European call under the RISK-NEUTRAL measure.

    Draw Z = rng.standard_normal(n_paths), set S_T = S0 exp((r - sigma^2/2) T + sigma sqrt(T) Z),
    and return the tuple (mean, stderr) of the discounted payoffs exp(-rT) max(S_T - K, 0).
    stderr = sample std (ddof=1) / sqrt(n_paths).
    """
    raise NotImplementedError
