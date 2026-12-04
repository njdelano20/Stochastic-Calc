"""Grades exercises/m00.py (Module 0: calculus toolkit)."""

import numpy as np
import pytest

from conftest import attempt, exercise

ex = exercise("m00")


def test_forward_difference_is_order_one():
    d = lambda h: attempt(ex.forward_difference, np.exp, 1.0, h)
    assert abs(d(1e-6) - np.e) < 1e-5
    e1, e2 = abs(d(0.01) - np.e), abs(d(0.005) - np.e)
    assert 1.9 < e1 / e2 < 2.1, "halving h should halve the error (order 1)"


@pytest.mark.parametrize("x", [0.2, 1.3, 2.7])
def test_product_rule(x):
    got = attempt(ex.product_rule, np.exp, np.exp, np.cos, lambda t: -np.sin(t), x)
    assert abs(got - (np.exp(x) * np.cos(x) - np.exp(x) * np.sin(x))) < 1e-12


def test_left_riemann():
    got = attempt(ex.left_riemann, lambda x: x**2, 0.0, 2.0, 4)
    assert abs(got - 0.5 * (0 + 0.25 + 1 + 2.25)) < 1e-12   # four slices of width 0.5
    assert abs(attempt(ex.left_riemann, np.cos, 0.0, np.pi / 2, 100_000) - 1.0) < 1e-4


@pytest.mark.parametrize("lam", [0.5, 2.0, 5.0])
def test_exponential_variance(lam):
    assert abs(attempt(ex.exponential_variance, lam) - 1 / lam**2) < 1e-4 / lam**2 + 1e-8


def test_taylor_sqrt():
    assert abs(attempt(ex.taylor_sqrt, 4.0, 4.0) - 2.0) < 1e-12
    approx = attempt(ex.taylor_sqrt, 4.0, 4.1)
    assert abs(approx - (2 + 0.1 / 4 - 0.01 / 64)) < 1e-12
    assert abs(approx - np.sqrt(4.1)) < 1e-5
