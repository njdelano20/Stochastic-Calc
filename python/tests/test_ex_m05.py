"""Grades exercises/m05.py (Module 5: stochastic differential equations)."""

import numpy as np
import pytest

from conftest import attempt, exercise
from stochcalc import calculus as calc
from stochcalc import sde

ex = exercise("m05")


@pytest.mark.parametrize("a", [0.0, 0.4, 1.0])
def test_leave_zero_at(a):
    x = lambda t: attempt(ex.leave_zero_at, t, a)
    assert x(a) == 0 and x(max(a - 0.3, 0.0)) == 0
    assert x(a + 0.5) > 0
    for t in [a + 0.2, a + 1.0, a + 2.5]:
        assert abs(calc.derivative(x, t, 1e-6) - 3 * x(t) ** (2 / 3)) < 1e-5 * (1 + x(t))
    ts = np.array([a - 0.1, a + 0.1, a + 1.0])
    assert np.shape(x(ts)) == (3,)


def test_generator():
    # GBM and log: the Ito correction makes L log = mu - sigma^2 / 2
    L = attempt(ex.generator, lambda x: 0.1 * x, lambda x: 0.2 * x, np.log, 2.0)
    assert abs(L - 0.08) < 1e-5
    # OU and x^2
    L = attempt(ex.generator, lambda x: 2.0 * (1.0 - x), lambda x: 0.5 + 0 * x, lambda y: y**2, 3.0)
    assert abs(L - (2 * 3.0 * 2.0 * (1.0 - 3.0) + 0.25)) < 1e-4
    # pure drift, no curvature: L f = mu f'
    L = attempt(ex.generator, lambda x: 1.5 + 0 * x, lambda x: 0 * x, np.sin, 0.7)
    assert abs(L - 1.5 * np.cos(0.7)) < 1e-6


def test_euler_ou(rng):
    dW = rng.standard_normal((50, 80)) * np.sqrt(2.0 / 80)
    X = attempt(ex.euler_ou, 0.1, 1.2, 0.04, 0.02, 2.0, dW)
    _, ref = sde.euler_maruyama(lambda t, x: 1.2 * (0.04 - x), lambda t, x: 0.02 + 0 * x,
                                0.1, 2.0, 80, dW=dW)
    assert np.shape(X) == (50, 81)
    assert np.allclose(X, ref, atol=1e-12)


@pytest.mark.parametrize("theta,mean,sigma", [(1.5, 0.05, 0.03), (0.2, -1.0, 2.0)])
def test_ou_stationary(theta, mean, sigma):
    m, v = attempt(ex.ou_stationary, theta, mean, sigma)
    far = 200 / theta
    assert abs(m - sde.ou_mean(0.0, theta, mean, far)) < 1e-12
    assert abs(v - sde.ou_var(theta, sigma, far)) < 1e-12 * (1 + v)


def test_vasicek_bond_mc(rng):
    est = attempt(ex.vasicek_bond_mc, 0.03, 0.5, 0.05, 0.02, 5.0, 200, 20_000, rng)
    assert 0 < est.stderr < 0.001
    assert est.contains(sde.vasicek_bond(0.03, 0.5, 0.05, 0.02, 5.0))
