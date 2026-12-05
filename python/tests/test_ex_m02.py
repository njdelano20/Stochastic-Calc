"""Grades exercises/m02.py (Module 2: Brownian motion)."""

import numpy as np
import pytest
from scipy.stats import norm

from conftest import attempt, exercise
from stochcalc import brownian, montecarlo
from stochcalc import calculus as calc

ex = exercise("m02")


@pytest.mark.parametrize("T", [0.5, 1.0, 4.0])
def test_max_density(T):
    dens = lambda m: attempt(ex.max_density, m, T)
    cdf = lambda m: 1.0 - brownian.max_hit_prob(m, T)
    for m in [0.1, 0.7, 2.0]:
        assert abs(dens(m) - calc.derivative(cdf, m)) < 1e-6          # it is the slope of the CDF
    assert abs(calc.trapezoid(dens, 0.0, 12 * np.sqrt(T), 20_000) - 1.0) < 1e-6   # total area 1


def test_scaled_walk_cdf_small_cases():
    f = lambda n, x: attempt(ex.scaled_walk_cdf, n, x)
    assert abs(f(1, -1.01)) < 1e-12          # one step: W is -1 or +1
    assert abs(f(1, -1.0) - 0.5) < 1e-12     # includes the atom at -1
    assert abs(f(1, 0.0) - 0.5) < 1e-12
    assert abs(f(1, 1.0) - 1.0) < 1e-12
    assert abs(f(4, 0.0) - 11 / 16) < 1e-12  # n = 4: W = 0 means 2 ups of 4


def test_scaled_walk_cdf_clt():
    for x in [-1.5, -0.3, 0.8, 2.0]:
        assert abs(attempt(ex.scaled_walk_cdf, 10_000, x) - norm.cdf(x)) < 0.005


def test_sample_brownian_at(rng):
    times = [0.1, 0.5, 0.6, 2.0]
    W = np.asarray(attempt(ex.sample_brownian_at, times, 100_000, rng))
    assert W.shape == (100_000, 4)
    for i, s in enumerate(times):
        for j, t in enumerate(times):
            assert montecarlo.estimate(W[:, i] * W[:, j]).contains(min(s, t))
    inc = W[:, 3] - W[:, 2]
    assert montecarlo.estimate(inc * W[:, 0]).contains(0.0)
    assert montecarlo.estimate(inc**4).contains(3 * 1.4**2)            # Gaussian, not coin-like


def test_bridge_cross_prob():
    f = lambda a, b, m, dt: attempt(ex.bridge_cross_prob, a, b, m, dt)
    assert f(1.2, 0.0, 1.0, 0.1) == 1.0 and f(0.0, 1.0, 1.0, 0.1) == 1.0
    assert abs(f(0.2, 0.5, 1.0, 0.3) - f(0.5, 0.2, 1.0, 0.3)) < 1e-15   # time-reversal symmetric
    assert f(0.0, 0.0, 1.0, 0.1) < f(0.0, 0.0, 1.0, 1.0) < f(0.0, 0.0, 1.0, 10.0) < 1.0
    assert f(0.9, 0.9, 1.0, 1e-4) < 1e-6                               # tiny step: almost no time to cross
    W = np.array([[0.0, 0.3, 0.1]])
    lib = brownian.brownian_bridge_max_correction(W, 0.8, 0.25)[0]
    mine = 1 - (1 - f(0.0, 0.3, 0.8, 0.25)) * (1 - f(0.3, 0.1, 0.8, 0.25))
    assert abs(lib - mine) < 1e-12


@pytest.mark.parametrize("m", [0.5, 1.0, 3.0])
def test_first_passage_median(m):
    t = attempt(ex.first_passage_median, m)
    assert abs(brownian.first_passage_cdf(m, t) - 0.5) < 1e-12
    assert abs(attempt(ex.first_passage_median, 2 * m) - 4 * t) < 1e-9 * t     # scaling: twice as far, 4x as long
