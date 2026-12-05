"""Module 1 exercises: information, conditional expectation and martingales.

Replace each `raise NotImplementedError` with your code. Use numpy (and
`stochcalc.discrete` for coin_paths / walk / path_probs where it helps).
Check yourself with:

    uv run pytest tests/test_ex_m01.py -v

A test is SKIPPED until you attempt the function, then it passes or fails.
"""

import numpy as np


def coin_mgf(theta, p):
    """Return E[e^(theta X)] for one coin toss X = +1 with probability p, -1 otherwise.

    Calculus check (do it on paper, the test does it numerically): the first
    derivative in theta at theta = 0 is E[X], the second derivative at 0 is E[X^2].
    """
    raise NotImplementedError


def cond_expectation_by_hand(values, paths, k, p):
    """Return E[values | F_k] on every path, WITHOUT stochcalc.discrete.cond_expectation.

    paths: (2^n, n) array of +1/-1 tosses; values: one number per path;
    F_k = "the first k tosses are known"; P(+1) = p.
    Group the paths that agree on their first k tosses, and on each group put the
    probability-weighted average of `values`. Return a float array aligned with `paths`.
    """
    raise NotImplementedError


def is_martingale(M, paths, p, tol=1e-9):
    """Return True if the process M is a martingale on the coin-toss tree, else False.

    M: (2^n, n+1) array, M[:, k] = value at time k on each path (assume it is
    already known at time k). Check E[M_{k+1} | F_k] = M_k for every k = 0..n-1,
    up to `tol`. You may use stochcalc.discrete.cond_expectation (or your own).
    """
    raise NotImplementedError


def is_stopping_time(tau, paths):
    """Return True if tau (one integer time 0..n per path) is a stopping time, else False.

    tau is a stopping time when, for every k = 0..n, the event {tau <= k} is the
    same for all paths that share their first k tosses.
    """
    raise NotImplementedError


def biased_duration(a, b, p):
    """Expected number of tosses until a walk from 0 hits -a or +b, with P(+1) = p.

    Use optional stopping: Wald's identity E[S_tau] = (2p - 1) E[tau], and
    stochcalc.discrete.ruin_probability for the exit probabilities. For p = 0.5
    that division is 0/0: return the fair answer from the notebook instead.
    """
    raise NotImplementedError
