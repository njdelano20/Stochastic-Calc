"""Module 1: information, conditioning and martingales in discrete time.

Everything here lives on finite coin-toss spaces, so every conditional
expectation can be computed *exactly* by enumeration and compared to theory.
"""

from __future__ import annotations

import itertools

import numpy as np


def coin_paths(n: int) -> np.ndarray:
    """All 2^n sequences of +1/-1 tosses, one row each (row order is binary)."""
    return np.array(list(itertools.product([1, -1], repeat=n)), dtype=int)


def walk(steps: np.ndarray) -> np.ndarray:
    """Running sum with a leading 0: S_0 = 0, S_k = X_1 + ... + X_k (row-wise)."""
    steps = np.atleast_2d(steps)
    zeros = np.zeros((steps.shape[0], 1), dtype=steps.dtype)
    return np.concatenate([zeros, np.cumsum(steps, axis=1)], axis=1)


def path_probs(paths: np.ndarray, p: float = 0.5) -> np.ndarray:
    """Probability of each +1/-1 path when P(+1) = p."""
    ups = (paths == 1).sum(axis=1)
    downs = paths.shape[1] - ups
    return p**ups * (1 - p) ** downs


def cond_expectation(values: np.ndarray, paths: np.ndarray, k: int, p: float = 0.5) -> np.ndarray:
    """E[values | F_k] on every path, where F_k = 'the first k tosses are known'.

    Paths that agree on their first k tosses are in the same atom of F_k; the
    conditional expectation is the probability-weighted average over that atom.
    Returns an array aligned with `paths`.
    """
    probs = path_probs(paths, p)
    out = np.empty(len(paths), dtype=float)
    keys = [tuple(row[:k]) for row in paths]
    groups: dict[tuple, list[int]] = {}
    for i, key in enumerate(keys):
        groups.setdefault(key, []).append(i)
    for idx in groups.values():
        w = probs[idx]
        out[idx] = np.dot(w, values[idx]) / w.sum()
    return out


def ruin_probability(a: int, b: int, p: float = 0.5) -> float:
    """P(walk from 0 hits -a before +b). Fair case: b / (a + b)."""
    if p == 0.5:
        return b / (a + b)
    r = (1 - p) / p
    # P(hit +b first) = (1 - r^a) / (1 - r^(a+b))
    return 1 - (1 - r**a) / (1 - r ** (a + b))


def ruin_duration(a: int, b: int) -> float:
    """Expected number of fair steps to leave (-a, b): a * b (via S_n^2 - n)."""
    return float(a * b)


def simulate_exit(a: int, b: int, n_paths: int, rng, p: float = 0.5, max_steps: int = 100_000):
    """Simulate fair/biased walks until they hit -a or +b.

    Returns (hit_low: bool array, steps: int array).
    """
    pos = np.zeros(n_paths, dtype=int)
    steps = np.zeros(n_paths, dtype=int)
    alive = np.ones(n_paths, dtype=bool)
    for _ in range(max_steps):
        if not alive.any():
            break
        k = alive.sum()
        pos[alive] += np.where(rng.random(k) < p, 1, -1)
        steps[alive] += 1
        alive &= (pos > -a) & (pos < b)
    return pos <= -a, steps
