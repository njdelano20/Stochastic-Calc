"""Module 0 exercises: the calculus toolkit.

Replace each `raise NotImplementedError` with your code. Use numpy only (and
`stochcalc.calculus` where it says so). Check yourself with:

    uv run pytest tests/test_ex_m00.py -v

A test is SKIPPED until you attempt the function, then it passes or fails.
"""

import numpy as np


def forward_difference(f, x, h):
    """Return the one-sided slope (f(x + h) - f(x)) / h.

    Unlike the central difference in the notebook, its error shrinks only like h
    (order 1). The test checks that.
    """
    raise NotImplementedError


def product_rule(u, du, v, dv, x):
    """Return the derivative of u(x) * v(x) at x using the product rule.

    u, v are functions; du, dv are their derivatives (also functions).
    """
    raise NotImplementedError


def left_riemann(f, a, b, n):
    """Left Riemann sum of f over [a, b] with n equal slices. No stochcalc allowed:
    build the grid with np.linspace and add up f(left end) * width yourself."""
    raise NotImplementedError


def exponential_variance(lam):
    """Return Var(X) for X ~ Exponential(lam), computed NUMERICALLY:
    integrate x^2 * lam e^{-lam x} to get E[X^2], then subtract E[X]^2.

    You may use stochcalc.calculus.trapezoid. (The formula answer is 1/lam^2;
    integrating by parts twice proves it — try that on paper too.)
    """
    raise NotImplementedError


def taylor_sqrt(x0, x):
    """Second-order Taylor polynomial of sqrt around x0, evaluated at x.

    You need sqrt(x0), its first derivative 1/(2 sqrt(x0)) and its second
    derivative -1/(4 x0^(3/2)).
    """
    raise NotImplementedError
