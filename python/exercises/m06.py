"""Module 6 exercises: change of measure and Girsanov.

Replace each `raise NotImplementedError` with your code. Use numpy (and the
`stochcalc` helpers where it says so). Check yourself with:

    uv run pytest tests/test_ex_m06.py -v

A test is SKIPPED until you attempt the function, then it passes or fails.
"""

import numpy as np


def normal_mgf_numeric(theta):
    """Return E[e^{theta Z}] for Z ~ N(0, 1), computed by INTEGRATION:
    the integral of e^{theta x} * phi(x) over x, phi the standard normal density.

    Use stochcalc.calculus.trapezoid on a wide enough interval. (This is the
    calculus-flavoured one. The answer e^{theta^2/2} is why the Girsanov density
    has the -1/2 theta^2 T term: it makes E[Z_T] = 1.)
    """
    raise NotImplementedError


def density_ratio(p, q):
    """p and q are probability vectors on the same finite outcomes, all entries > 0.
    Return the Radon-Nikodym derivative Z = dQ/dP as an array, one value per outcome."""
    raise NotImplementedError


def expectation_under_q(x, p, q):
    """Return E_Q[x] computed ONLY as a P-expectation: sum over outcomes of p * Z * x."""
    raise NotImplementedError


def girsanov_weights(theta, W_T, T):
    """Return Z_T = exp(-theta W_T - theta^2 T / 2) for each sample in W_T.
    Under the reweighted measure, W_t + theta t is a driftless Brownian motion."""
    raise NotImplementedError


def tail_prob_importance(a, n, rng):
    """Estimate P(X > a) for X ~ N(0, 1) by IMPORTANCE SAMPLING.

    Draw Y ~ N(a, 1) (shift the mean to the rare region), and average
    1{Y > a} * w(Y), where w(y) = phi(y) / phi(y - a) is the density ratio.
    Simplify w first. Return (estimate, standard_error).
    """
    raise NotImplementedError
