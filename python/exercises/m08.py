"""Module 8 exercises: Monte Carlo, done honestly.

Replace each `raise NotImplementedError` with your code. Use numpy only (no stochcalc).
Check yourself with:

    uv run pytest tests/test_ex_m08.py -v

A test is SKIPPED until you attempt the function, then it passes or fails.
"""

import numpy as np


def loglog_slope(h, err):
    """Return the slope of the least-squares straight line through the points
    (log h_i, log err_i). If err ~ C h^p, the slope is the order p.

    (A slope is rise over run, M0 section 1; np.polyfit(x, y, 1)[0] fits a line.)
    """
    raise NotImplementedError


def mc_estimate(samples):
    """Return the tuple (mean, stderr) of a 1-D array of samples,
    with stderr = sample standard deviation (ddof=1) / sqrt(n)."""
    raise NotImplementedError


def paths_needed(std, target_se):
    """Smallest whole number of paths n with std / sqrt(n) <= target_se. Return an int."""
    raise NotImplementedError


def milstein_gbm_step(x, mu, sigma, dt, dW):
    """One Milstein step for GBM dS = mu S dt + sigma S dW, starting from x
    (x and dW may be arrays). Return the new value:

        x + mu x dt + sigma x dW + 1/2 sigma^2 x (dW^2 - dt)
    """
    raise NotImplementedError


def antithetic_call(S0, K, r, sigma, T, n_pairs, rng):
    """Antithetic Monte Carlo price of a European call under the risk-neutral measure.

    Draw Z = rng.standard_normal(n_pairs). For each pair, average the discounted payoffs
    from Z and from -Z (S_T = S0 exp((r - sigma^2/2) T + sigma sqrt(T) (+/-Z))). Treat the
    n_pairs pair-averages as the samples and return (mean, stderr).
    """
    raise NotImplementedError


def control_variate_call(S0, K, r, sigma, T, n_paths, rng):
    """Call price with S_T as a control variate (E_Q[S_T] = S0 exp(rT)).

    Draw Z = rng.standard_normal(n_paths), make S_T and the discounted payoffs Y. Use
    b = Cov(Y, S_T) / Var(S_T) and return (mean, stderr, b) of the samples
    Y - b (S_T - S0 exp(rT)).
    """
    raise NotImplementedError
