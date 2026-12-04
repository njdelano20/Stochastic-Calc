"""Module 2: Brownian motion, built from coin tosses and then from normals."""

from __future__ import annotations

import numpy as np
from scipy.stats import norm


def time_grid(T: float, n: int) -> np.ndarray:
    """n equal steps from 0 to T (n + 1 points)."""
    return np.linspace(0.0, T, n + 1)


def scaled_walk(n_steps: int, T: float, n_paths: int, rng) -> tuple[np.ndarray, np.ndarray]:
    """Coin walk with step size sqrt(dt): W^(n)_t. Converges to Brownian motion.

    Returns (t, paths) with paths of shape (n_paths, n_steps + 1).
    """
    dt = T / n_steps
    steps = rng.choice([-1.0, 1.0], size=(n_paths, n_steps)) * np.sqrt(dt)
    paths = np.concatenate([np.zeros((n_paths, 1)), np.cumsum(steps, axis=1)], axis=1)
    return time_grid(T, n_steps), paths


def brownian_paths(n_steps: int, T: float, n_paths: int, rng) -> tuple[np.ndarray, np.ndarray]:
    """Brownian motion: independent N(0, dt) increments, cumulatively summed."""
    dt = T / n_steps
    dW = rng.standard_normal((n_paths, n_steps)) * np.sqrt(dt)
    W = np.concatenate([np.zeros((n_paths, 1)), np.cumsum(dW, axis=1)], axis=1)
    return time_grid(T, n_steps), W


def increments(paths: np.ndarray) -> np.ndarray:
    """Differences along time: dW_k = W_{k+1} - W_k."""
    return np.diff(paths, axis=-1)


def max_hit_prob(m: float, T: float) -> float:
    """P(max_{t<=T} W_t >= m) = 2 P(W_T >= m) for m > 0 (reflection principle)."""
    return float(2 * norm.sf(m / np.sqrt(T)))


def first_passage_cdf(m: float, t: float) -> float:
    """P(tau_m <= t), tau_m = first time W hits level m > 0. Same as max_hit_prob."""
    return max_hit_prob(m, t)


def brownian_bridge_max_correction(W: np.ndarray, m: float, dt: float) -> np.ndarray:
    """Probability each discretely-sampled path crossed m between grid points.

    A grid only sees W at the sample times, so it misses crossings in between
    and *underestimates* the max. Between two points the path is a Brownian
    bridge, which crosses m with probability exp(-2 (m - a)(m - b) / dt).
    Returns, per path, P(crossed m somewhere on [0, T]).
    """
    a = W[:, :-1]
    b = W[:, 1:]
    p_cross = np.where((a < m) & (b < m), np.exp(-2 * (m - a) * (m - b) / dt), 1.0)
    return 1.0 - np.prod(1.0 - p_cross, axis=1)
