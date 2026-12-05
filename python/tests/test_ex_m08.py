"""Grades exercises/m08.py (Module 8: Monte Carlo, done honestly)."""

import numpy as np
import pytest

from conftest import attempt, exercise
from stochcalc import pricing, sde

ex = exercise("m08")
BS = float(pricing.bs_call(100.0, 100.0, 0.05, 0.2, 1.0))


@pytest.mark.parametrize("p", [0.5, 1.0, 2.0])
def test_loglog_slope(p):
    h = np.array([0.1, 0.05, 0.025, 0.0125])
    assert abs(attempt(ex.loglog_slope, h, 3.0 * h**p) - p) < 1e-10
    noisy = 3.0 * h**p * np.array([1.02, 0.99, 1.01, 0.98])
    assert abs(attempt(ex.loglog_slope, h, noisy) - p) < 0.05


def test_mc_estimate():
    m, se = attempt(ex.mc_estimate, np.array([1.0, 2.0, 3.0, 4.0]))
    assert abs(m - 2.5) < 1e-12
    assert abs(se - np.sqrt(5 / 3) / 2) < 1e-12


@pytest.mark.parametrize("std,target", [(15.0, 0.02), (1.0, 0.1), (2.0, 0.3)])
def test_paths_needed(std, target):
    n = attempt(ex.paths_needed, std, target)
    assert isinstance(n, (int, np.integer))
    assert std / np.sqrt(n) <= target + 1e-15
    assert std / np.sqrt(n - 1) > target, "should be the SMALLEST such n"


def test_milstein_gbm_step(rng):
    dW = rng.standard_normal((50, 8)) * np.sqrt(1 / 8)
    _, X = sde.milstein(lambda t, x: 0.1 * x, lambda t, x: 0.4 * x, lambda t, x: 0.4 + 0 * x,
                        2.0, 1.0, 8, dW=dW)
    x = np.full(50, 2.0)
    for k in range(8):
        x = attempt(ex.milstein_gbm_step, x, 0.1, 0.4, 1 / 8, dW[:, k])
    assert np.allclose(x, X[:, -1], rtol=1e-12)


def test_antithetic_call(rng):
    m, se = attempt(ex.antithetic_call, 100.0, 100.0, 0.05, 0.2, 1.0, 100_000, rng)
    assert abs(m - BS) < 4 * se
    assert 0.015 < se < 0.03, "100k antithetic pairs: stderr about 0.023"


def test_control_variate_call(rng):
    m, se, b = attempt(ex.control_variate_call, 100.0, 100.0, 0.05, 0.2, 1.0, 100_000, rng)
    assert abs(m - BS) < 4 * se
    assert 0.6 < b < 0.7
    assert se < 0.02, "the control should cut the plain stderr (about 0.047) by more than half"
