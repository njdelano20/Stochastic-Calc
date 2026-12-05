"""Grades exercises/m06.py (Module 6: change of measure and Girsanov)."""

import numpy as np
import pytest
from scipy.stats import norm

from conftest import attempt, exercise

ex = exercise("m06")


@pytest.mark.parametrize("theta", [0.0, 0.5, 1.5])
def test_normal_mgf_numeric(theta):
    assert abs(attempt(ex.normal_mgf_numeric, theta) - np.exp(theta**2 / 2)) < 1e-6


def test_density_ratio_and_expectation():
    p = np.array([0.5, 0.3, 0.2])
    q = np.array([0.2, 0.3, 0.5])
    Z = attempt(ex.density_ratio, p, q)
    assert np.allclose(Z * p, q) and abs(np.dot(p, Z) - 1) < 1e-12
    x = np.array([1.0, 2.0, 10.0])
    assert abs(attempt(ex.expectation_under_q, x, p, q) - np.dot(q, x)) < 1e-12


def test_girsanov_weights(rng):
    theta, T = 0.8, 2.0
    W_T = rng.standard_normal(400_000) * np.sqrt(T)
    Z = attempt(ex.girsanov_weights, theta, W_T, T)
    assert abs(Z.mean() - 1) < 4 * Z.std() / np.sqrt(len(Z))
    y = Z * (W_T + theta * T)                 # shifted BM has mean 0 under Q
    assert abs(y.mean()) < 4 * y.std() / np.sqrt(len(y))
    y2 = Z * (W_T + theta * T) ** 2           # ... and variance T
    assert abs(y2.mean() - T) < 4 * y2.std() / np.sqrt(len(y2))


@pytest.mark.parametrize("a", [3.0, 5.0])
def test_tail_prob_importance(a, rng):
    est, se = attempt(ex.tail_prob_importance, a, 50_000, rng)
    exact = norm.sf(a)
    assert abs(est - exact) < 4 * se
    assert se < exact / 50                     # plain MC could not even see these events
