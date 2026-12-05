"""Grades exercises/m03.py (Module 3: the Ito integral)."""

import numpy as np
import pytest

from conftest import attempt, exercise
from stochcalc import montecarlo as mc

ex = exercise("m03")


def test_left_sum_of_x():
    assert abs(attempt(ex.left_sum_of_x, 2.0, 4) - 0.5 * (0 + 0.5 + 1.0 + 1.5)) < 1e-12
    T = 3.0
    gaps = [abs(attempt(ex.left_sum_of_x, T, n) - T**2 / 2) for n in (10, 20, 1000)]
    assert 1.9 < gaps[0] / gaps[1] < 2.1, "the gap of a left sum of a smooth function halves with n"
    assert gaps[2] < 1e-2


def test_quadratic_variation_small_cases():
    assert abs(attempt(ex.quadratic_variation, np.array([0.0, 1.0, -1.0, 2.0])) - 14.0) < 1e-12
    assert attempt(ex.quadratic_variation, np.linspace(0, 1, 10_001)) < 1e-3   # smooth: -> 0


def test_quadratic_variation_brownian(rng):
    n = 2**14
    W = np.concatenate([[0.0], np.cumsum(rng.standard_normal(n) * np.sqrt(2.0 / n))])  # T = 2
    qv = attempt(ex.quadratic_variation, W)
    assert abs(qv - 2.0) < 8 * np.sqrt(2 / n) * 2.0


def test_ito_sum_w_dw(rng):
    W = np.array([0.0, 1.0, 3.0, 2.0])
    assert abs(attempt(ex.ito_sum_w_dw, W) - (0 * 1 + 1 * 2 + 3 * (-1))) < 1e-12
    n = 4096
    W = np.concatenate([[0.0], np.cumsum(rng.standard_normal(n) * np.sqrt(1.0 / n))])
    got = attempt(ex.ito_sum_w_dw, W)
    assert abs(2 * got + np.sum(np.diff(W) ** 2) - W[-1] ** 2) < 1e-9   # an exact identity on the grid


@pytest.mark.parametrize("H", [lambda t, w: w, lambda t, w: np.sin(w) + t])
def test_ito_integral_samples(H, rng):
    T, n_steps, n_paths = 1.0, 200, 20_000
    I = np.asarray(attempt(ex.ito_integral_samples, H, T, n_steps, n_paths, rng))
    assert I.shape == (n_paths,)
    assert mc.estimate(I).contains(0.0), "an Ito integral has mean zero"
    # isometry: compare with E[int H^2 dt] estimated on independent paths
    dt = T / n_steps
    t = np.linspace(0, T, n_steps + 1)[:-1]
    W = np.concatenate([np.zeros((n_paths, 1)),
                        np.cumsum(rng.standard_normal((n_paths, n_steps - 1)) * np.sqrt(dt), axis=1)], axis=1)
    rhs = mc.estimate(np.sum(H(t, W) ** 2, axis=1) * dt)
    lhs = mc.estimate(I**2)
    assert abs(lhs.mean - rhs.mean) < 4 * np.hypot(lhs.stderr, rhs.stderr)


def test_isometry_t_dw(rng):
    for T in (0.5, 2.0):
        n_steps, n_paths = 400, 20_000
        t = np.linspace(0, T, n_steps + 1)[:-1]
        dW = rng.standard_normal((n_paths, n_steps)) * np.sqrt(T / n_steps)
        I = dW @ t
        est = mc.estimate(I**2)
        got = attempt(ex.isometry_t_dw, T)
        assert abs(est.mean - got) < 4 * est.stderr + 2 * T**3 / n_steps
