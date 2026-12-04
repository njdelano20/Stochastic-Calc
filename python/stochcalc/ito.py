"""Modules 3-4: variation, and the Ito integral as a limit of sums.

The one rule that makes stochastic calculus different from ordinary calculus:
the integrand is evaluated at the LEFT end of each interval, before the
increment dW is revealed. Change that choice and you get a different answer.
"""

from __future__ import annotations

import numpy as np


def total_variation(paths: np.ndarray) -> np.ndarray:
    """sum |X_{k+1} - X_k| along each path. Blows up for Brownian motion."""
    return np.abs(np.diff(paths, axis=-1)).sum(axis=-1)


def quadratic_variation(paths: np.ndarray) -> np.ndarray:
    """sum (X_{k+1} - X_k)^2 along each path. For Brownian motion -> T."""
    return (np.diff(paths, axis=-1) ** 2).sum(axis=-1)


def cross_variation(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """sum dX dY along each path. For independent BMs -> 0."""
    return (np.diff(x, axis=-1) * np.diff(y, axis=-1)).sum(axis=-1)


def ito_integral(H: np.ndarray, W: np.ndarray) -> np.ndarray:
    """sum_k H_k (W_{k+1} - W_k): integrand at the LEFT point.

    H and W share a time grid; H[..., -1] is never used (nothing comes after T).
    Returns the running integral I_0 = 0, I_1, ..., I_n along the last axis.
    """
    dW = np.diff(W, axis=-1)
    terms = H[..., :-1] * dW
    zero = np.zeros(terms.shape[:-1] + (1,))
    return np.concatenate([zero, np.cumsum(terms, axis=-1)], axis=-1)


def stratonovich_integral(H: np.ndarray, W: np.ndarray) -> np.ndarray:
    """sum_k (H_k + H_{k+1}) / 2 * dW_k: the midpoint (trapezoid) choice."""
    dW = np.diff(W, axis=-1)
    terms = 0.5 * (H[..., :-1] + H[..., 1:]) * dW
    zero = np.zeros(terms.shape[:-1] + (1,))
    return np.concatenate([zero, np.cumsum(terms, axis=-1)], axis=-1)


def riemann_dt(H: np.ndarray, t: np.ndarray) -> np.ndarray:
    """Running integral of H dt (left point), same shape conventions as ito_integral."""
    dt = np.diff(t)
    terms = H[..., :-1] * dt
    zero = np.zeros(terms.shape[:-1] + (1,))
    return np.concatenate([zero, np.cumsum(terms, axis=-1)], axis=-1)
