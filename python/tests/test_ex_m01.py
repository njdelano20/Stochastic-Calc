"""Grades exercises/m01.py (Module 1: information, conditional expectation, martingales)."""

import numpy as np
import pytest

from conftest import attempt, exercise
from stochcalc import calculus as calc
from stochcalc import discrete

ex = exercise("m01")


@pytest.mark.parametrize("p", [0.3, 0.5, 0.8])
def test_coin_mgf(p):
    mgf = lambda th: attempt(ex.coin_mgf, th, p)
    assert abs(mgf(0.0) - 1.0) < 1e-12                                  # e^0 = 1 whatever happens
    assert abs(calc.derivative(mgf, 0.0) - (2 * p - 1)) < 1e-8          # slope at 0 = mean step
    assert abs(calc.second_derivative(mgf, 0.0) - 1.0) < 1e-5           # curvature at 0 = E[X^2]
    assert abs(mgf(np.log((1 - p) / p)) - 1.0) < 1e-12                  # the exponential-martingale theta
    assert abs(mgf(0.9) - attempt(ex.coin_mgf, -0.9, 1 - p)) < 1e-12        # flip the coin and the sign
    assert mgf(1.0) + mgf(-1.0) > 2 * mgf(0.0)                             # convex


@pytest.mark.parametrize("k", [0, 1, 3, 5])
def test_cond_expectation_by_hand(k):
    paths = discrete.coin_paths(5)
    vals = np.random.default_rng(k).normal(size=len(paths))
    got = np.asarray(attempt(ex.cond_expectation_by_hand, vals, paths, k, 0.65), dtype=float)
    assert got.shape == (32,)
    assert np.allclose(got, discrete.cond_expectation(vals, paths, k, 0.65))


def test_is_martingale():
    paths = discrete.coin_paths(5)
    S = discrete.walk(paths).astype(float)
    k = np.arange(6)
    p = 0.7
    assert bool(attempt(ex.is_martingale, S, paths, 0.5))
    assert bool(attempt(ex.is_martingale, S**2 - k, paths, 0.5))
    assert not bool(attempt(ex.is_martingale, S**2, paths, 0.5))
    assert not bool(attempt(ex.is_martingale, S, paths, p))
    assert bool(attempt(ex.is_martingale, ((1 - p) / p) ** S, paths, p))
    assert bool(attempt(ex.is_martingale, S - k * (2 * p - 1), paths, p))


def test_is_stopping_time():
    paths = discrete.coin_paths(5)
    S = discrete.walk(paths)
    hit = np.abs(S) >= 2
    first = np.where(hit.any(axis=1), hit.argmax(axis=1), 5)
    assert bool(attempt(ex.is_stopping_time, first, paths))
    assert bool(attempt(ex.is_stopping_time, np.full(len(paths), 3), paths))     # a fixed time
    assert not bool(attempt(ex.is_stopping_time, S.argmax(axis=1), paths))        # time of the peak
    last_zero = 5 - np.argmax((S == 0)[:, ::-1], axis=1)                         # last visit to 0
    assert not bool(attempt(ex.is_stopping_time, last_zero, paths))


def _duration_by_linear_system(a, b, p):
    """First-step analysis: h(x) = 1 + p h(x+1) + (1-p) h(x-1), h(-a) = h(b) = 0."""
    xs = list(range(-a + 1, b))
    m = len(xs)
    A = np.eye(m)
    for i in range(m):
        if i + 1 < m:
            A[i, i + 1] -= p
        if i - 1 >= 0:
            A[i, i - 1] -= 1 - p
    h = np.linalg.solve(A, np.ones(m))
    return h[xs.index(0)]


@pytest.mark.parametrize("a,b,p", [(3, 5, 0.5), (4, 4, 0.45), (10, 3, 0.6), (30, 10, 18 / 38)])
def test_biased_duration(a, b, p):
    got = attempt(ex.biased_duration, a, b, p)
    assert abs(got - _duration_by_linear_system(a, b, p)) < 1e-8 * max(1.0, got)


def test_biased_duration_near_fair():
    got = attempt(ex.biased_duration, 6, 4, 0.5 + 1e-4)
    assert abs(got - attempt(ex.biased_duration, 6, 4, 0.5)) < 1e-2
