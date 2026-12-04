"""Module 8: Monte Carlo done honestly - every estimate carries its standard error.

A Monte Carlo price is a sample mean, so it has a sampling error of
std / sqrt(n). Variance reduction makes the std smaller for the same n;
it never changes what is being estimated.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.stats import norm


@dataclass
class Estimate:
    mean: float
    stderr: float
    n: int

    def ci(self, z: float = 1.96) -> tuple[float, float]:
        return self.mean - z * self.stderr, self.mean + z * self.stderr

    def contains(self, value: float, z: float = 4.0) -> bool:
        """True if value is within z standard errors (default 4: a 1-in-15,000 miss)."""
        return abs(self.mean - value) <= z * self.stderr

    def __str__(self) -> str:
        return f"{self.mean:.5f} +/- {self.stderr:.5f} (n={self.n})"


def estimate(samples: np.ndarray) -> Estimate:
    samples = np.asarray(samples, dtype=float)
    return Estimate(float(samples.mean()), float(samples.std(ddof=1) / np.sqrt(len(samples))), len(samples))


def antithetic(f_plus: np.ndarray, f_minus: np.ndarray) -> Estimate:
    """Average each pair (f(Z) + f(-Z)) / 2 FIRST, then treat pairs as the samples."""
    return estimate(0.5 * (np.asarray(f_plus) + np.asarray(f_minus)))


def control_variate(y: np.ndarray, x: np.ndarray, x_mean: float) -> tuple[Estimate, float]:
    """Y - b (X - E[X]) with the variance-minimising b = Cov(Y, X) / Var(X).

    Returns (estimate, b). Correlation rho between Y and X cuts the variance
    by a factor (1 - rho^2).
    """
    y = np.asarray(y, dtype=float)
    x = np.asarray(x, dtype=float)
    c = np.cov(y, x)
    b = c[0, 1] / c[1, 1]
    return estimate(y - b * (x - x_mean)), float(b)


# ---------------------------------------------------------------- Asian options

def gbm_fixings(S0, r, sigma, T, n_fix, n_paths, rng, Z: np.ndarray | None = None) -> np.ndarray:
    """Risk-neutral GBM sampled at T/n, 2T/n, ..., T (shape (n_paths, n_fix))."""
    dt = T / n_fix
    if Z is None:
        Z = rng.standard_normal((n_paths, n_fix))
    logS = np.log(S0) + np.cumsum((r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z, axis=1)
    return np.exp(logS)


def geometric_asian_call(S0, K, r, sigma, T, n_fix) -> float:
    """Exact price of a call on the GEOMETRIC average of n equally spaced fixings.

    log of the geometric average is normal (a sum of normals), so this is a
    Black-Scholes-type formula. It is the control variate for the arithmetic Asian.
    """
    n = n_fix
    mu_g = np.log(S0) + (r - 0.5 * sigma**2) * T * (n + 1) / (2 * n)
    var_g = sigma**2 * T * (n + 1) * (2 * n + 1) / (6 * n**2)
    sd = np.sqrt(var_g)
    d2 = (mu_g - np.log(K)) / sd
    d1 = d2 + sd
    return float(np.exp(-r * T) * (np.exp(mu_g + 0.5 * var_g) * norm.cdf(d1) - K * norm.cdf(d2)))


def asian_call_mc(S0, K, r, sigma, T, n_fix, n_paths, rng, method: str = "plain") -> Estimate:
    """Arithmetic-average Asian call. method: plain | antithetic | control."""
    disc = np.exp(-r * T)
    Z = rng.standard_normal((n_paths, n_fix))
    S = gbm_fixings(S0, r, sigma, T, n_fix, n_paths, rng, Z)
    pay = disc * np.maximum(S.mean(axis=1) - K, 0.0)
    if method == "plain":
        return estimate(pay)
    if method == "antithetic":
        Sm = gbm_fixings(S0, r, sigma, T, n_fix, n_paths, rng, -Z)
        return antithetic(pay, disc * np.maximum(Sm.mean(axis=1) - K, 0.0))
    if method == "control":
        geo = disc * np.maximum(np.exp(np.log(S).mean(axis=1)) - K, 0.0)
        est, _ = control_variate(pay, geo, geometric_asian_call(S0, K, r, sigma, T, n_fix))
        return est
    raise ValueError(f"unknown method {method!r}")


# ---------------------------------------------------------------- Greeks

def delta_pathwise(S0, K, r, sigma, T, n_paths, rng) -> Estimate:
    """d/dS0 of e^{-rT}(S_T - K)^+ = e^{-rT} 1{S_T > K} S_T / S0, averaged."""
    Z = rng.standard_normal(n_paths)
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
    return estimate(np.exp(-r * T) * (ST > K) * ST / S0)


def delta_likelihood_ratio(S0, K, r, sigma, T, n_paths, rng) -> Estimate:
    """Differentiate the DENSITY instead of the payoff: payoff * Z / (S0 sigma sqrt T)."""
    Z = rng.standard_normal(n_paths)
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
    return estimate(np.exp(-r * T) * np.maximum(ST - K, 0.0) * Z / (S0 * sigma * np.sqrt(T)))


def delta_bump(S0, K, r, sigma, T, n_paths, rng, h: float = 0.01, common: bool = True) -> Estimate:
    """Finite difference (V(S0+h) - V(S0-h)) / 2h, with common random numbers or not."""
    Z1 = rng.standard_normal(n_paths)
    Z2 = Z1 if common else rng.standard_normal(n_paths)
    g = np.exp((r - 0.5 * sigma**2) * T)
    up = np.maximum((S0 + h) * g * np.exp(sigma * np.sqrt(T) * Z1) - K, 0.0)
    dn = np.maximum((S0 - h) * g * np.exp(sigma * np.sqrt(T) * Z2) - K, 0.0)
    return estimate(np.exp(-r * T) * (up - dn) / (2 * h))
