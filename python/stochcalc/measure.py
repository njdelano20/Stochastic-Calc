"""Module 6: changing the probability measure.

A new measure Q is the old one P with every outcome re-weighted by a positive
density Z = dQ/dP with E_P[Z] = 1. In code that is literally a weighted
average: E_Q[X] = E_P[Z X]. Girsanov says the right Z turns a Brownian motion
with drift into one without.
"""

from __future__ import annotations

import numpy as np


def girsanov_density(theta: float, W_T: np.ndarray, T: float) -> np.ndarray:
    """Z_T = exp(-theta W_T - theta^2 T / 2) for constant theta.

    Under Q = Z_T dP, the process W~_t = W_t + theta t is a Brownian motion.
    """
    return np.exp(-theta * W_T - 0.5 * theta**2 * T)


def stochastic_exponential(theta: np.ndarray, W: np.ndarray, t: np.ndarray) -> np.ndarray:
    """Z_t = exp(-int theta dW - 1/2 int theta^2 dt) along each path (left-point sums).

    theta and W share the grid t; returns the running density, shape like W.
    """
    dW = np.diff(W, axis=-1)
    dt = np.diff(t)
    th = theta[..., :-1]
    log_incr = -th * dW - 0.5 * th**2 * dt
    zero = np.zeros(log_incr.shape[:-1] + (1,))
    return np.exp(np.concatenate([zero, np.cumsum(log_incr, axis=-1)], axis=-1))


def weighted_mean(x: np.ndarray, z: np.ndarray) -> tuple[float, float]:
    """E_Q[x] estimated as mean(z * x), with its standard error."""
    y = z * x
    return float(y.mean()), float(y.std(ddof=1) / np.sqrt(len(y)))


def market_price_of_risk(mu: float, r: float, sigma: float) -> float:
    """theta = (mu - r) / sigma: the drift Girsanov removes to reach risk neutrality."""
    return (mu - r) / sigma
