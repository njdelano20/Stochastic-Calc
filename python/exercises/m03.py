"""Module 3 exercises: the Ito integral.

Replace each `raise NotImplementedError` with your code. Use numpy only (and
`stochcalc.brownian.brownian_paths` where it says so). Check yourself with:

    uv run pytest tests/test_ex_m03.py -v

A test is SKIPPED until you attempt the function, then it passes or fails.
"""

import numpy as np


def left_sum_of_x(T, n):
    """Left Riemann sum of the smooth integral  int_0^T x dx  with n equal slices.

    Build the grid with np.linspace, add up (left end) * width. Compare your
    answer by hand with the exact integral: the gap shrinks to 0 as n grows,
    unlike the Brownian sum  sum W_k dW_k  in the notebook, whose gap from the
    ordinary-calculus answer never closes.
    """
    raise NotImplementedError


def quadratic_variation(path):
    """Sum of squared steps  sum_k (X_{k+1} - X_k)^2  of ONE path (a 1-D array).

    No stochcalc: use np.diff yourself.
    """
    raise NotImplementedError


def ito_sum_w_dw(W):
    """Left-point sum  sum_k W_k (W_{k+1} - W_k)  for ONE path W (a 1-D array, W[0] = 0).

    This is the Ito integral of W against itself on the grid. No stochcalc.
    """
    raise NotImplementedError


def ito_integral_samples(H, T, n_steps, n_paths, rng):
    """Monte Carlo samples of  int_0^T H(t, W_t) dW_t.

    H is a function H(t, w) that works on numpy arrays. Simulate n_paths
    Brownian paths with stochcalc.brownian.brownian_paths(n_steps, T, n_paths, rng),
    evaluate H at the LEFT end of every step, and return a 1-D array of the
    n_paths left-point sums.
    """
    raise NotImplementedError


def isometry_t_dw(T):
    """Return E[(int_0^T t dW_t)^2] as an exact number, using the Ito isometry.

    (The integrand t is not random, so E[int t^2 dt] is an ordinary integral.)
    """
    raise NotImplementedError
