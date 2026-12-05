"""Module 5 exercises: stochastic differential equations.

Replace each `raise NotImplementedError` with your code. Use numpy (and the
`stochcalc` helpers where it says so). Check yourself with:

    uv run pytest tests/test_ex_m05.py -v

A test is SKIPPED until you attempt the function, then it passes or fails.
"""

import numpy as np


def leave_zero_at(t, a):
    """One of the many solutions of dx = 3 x^(2/3) dt with x_0 = 0 (notebook §3).

    Return the solution that sits at 0 until time a and then leaves, evaluated
    at the time(s) t (a float or a numpy array). It must be 0 for t <= a,
    positive for t > a, and satisfy x'(t) = 3 x(t)^(2/3) everywhere.
    """
    raise NotImplementedError


def generator(mu, sigma, f, x):
    """Return (L f)(x) = mu(x) f'(x) + 1/2 sigma(x)^2 f''(x).

    mu, sigma, f are functions of one variable. Compute f' and f'' NUMERICALLY
    with stochcalc.calculus.derivative and stochcalc.calculus.second_derivative
    (Module 0). This is the calculus-flavoured one: it is the chain rule plus
    the Ito curvature term.
    """
    raise NotImplementedError


def euler_ou(x0, theta, mean, sigma, T, dW):
    """Euler-Maruyama for dX = theta (mean - X) dt + sigma dW, written by hand.

    dW has shape (n_paths, n_steps): the Brownian increments to use (so
    dt = T / n_steps). Do NOT call stochcalc.sde.euler_maruyama: loop over the
    steps yourself. Return X with shape (n_paths, n_steps + 1), X[:, 0] = x0.
    """
    raise NotImplementedError


def ou_stationary(theta, mean, sigma):
    """Return (mean, variance) of the long-run (stationary) distribution of
    dX = theta (mean - X) dt + sigma dW, as a tuple of two floats.

    Hint: let t -> infinity in the mean and variance formulas of notebook §5.
    """
    raise NotImplementedError


def vasicek_bond_mc(r0, a, b, sigma, T, n_steps, n_paths, rng):
    """Monte Carlo price of the Vasicek zero-coupon bond E[exp(-int_0^T r dt)].

    Sample exact rate paths with stochcalc.sde.ou_exact (dr = a (b - r) dt + sigma dW),
    integrate each path over time with the trapezoid rule (np.trapezoid), and
    return stochcalc.montecarlo.estimate(...) of the discount factors (an
    Estimate with .mean and .stderr).
    """
    raise NotImplementedError
