"""Grades exercises/m04.py (Module 4: Ito's formula)."""

import numpy as np
import pytest

from conftest import attempt, exercise
from stochcalc import brownian, ito

ex = exercise("m04")


def test_taylor_increment():
    dx = np.array([0.1, -0.2, 0.0])
    got = attempt(ex.taylor_increment, 2.0, 3.0, dx)
    assert np.allclose(got, [0.215, -0.34, 0.0])
    # e^x around 0: increment ~ e^dx - 1 to third order
    assert abs(attempt(ex.taylor_increment, 1.0, 1.0, 0.01) - (np.exp(0.01) - 1)) < 2e-7


@pytest.mark.parametrize("fp,fpp,mu,sigma", [(2.0, 2.0, 0.0, 1.0), (1.0, -1.0, 0.1, 0.3), (0.5, 4.0, -0.2, 2.0)])
def test_ito_coefficients(fp, fpp, mu, sigma):
    a, b = attempt(ex.ito_coefficients, fp, fpp, mu, sigma)
    assert abs(b - fp * sigma) < 1e-12
    # cross-check the drift against a simulated one-step expectation of the Taylor increment
    g = np.random.default_rng(11)
    dt = 1e-3
    dX = mu * dt + sigma * np.sqrt(dt) * g.standard_normal(400_000)
    inc = fp * dX + 0.5 * fpp * dX**2
    se = inc.std() / np.sqrt(len(inc))
    assert abs(inc.mean() - a * dt) < 4 * se + 1e-9


def test_w_cubed_via_ito(rng):
    t, W = brownian.brownian_paths(20_000, 1.0, 20, rng)
    got = attempt(ex.w_cubed_via_ito, t, W)
    assert np.shape(got) == (20,)
    assert np.allclose(got, W[:, -1] ** 3, atol=0.1)
    naive = ito.ito_integral(3 * W**2, W)[:, -1]          # forgetting the 3 W dt term
    assert np.abs(naive - W[:, -1] ** 3).mean() > 5 * np.abs(got - W[:, -1] ** 3).mean()


@pytest.mark.parametrize("rho", [-0.7, 0.0, 0.5])
def test_correlated_brownian(rho, rng):
    t, W1, W2 = attempt(ex.correlated_brownian, rho, 1000, 1.0, 2000, rng)
    assert W1.shape == W2.shape == (2000, 1001) and t.shape == (1001,)
    assert np.all(W1[:, 0] == 0) and np.all(W2[:, 0] == 0)
    assert abs(ito.quadratic_variation(W1).mean() - 1) < 0.01
    assert abs(ito.quadratic_variation(W2).mean() - 1) < 0.01
    assert abs(ito.cross_variation(W1, W2).mean() - rho) < 0.01


def test_log_price_mean():
    assert abs(attempt(ex.log_price_mean, 0.1, 0.3, 2.0) - 2 * (0.1 - 0.045)) < 1e-12
    assert attempt(ex.log_price_mean, 0.05, 0.5, 1.0) < 0     # positive drift, negative log mean
