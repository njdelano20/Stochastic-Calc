"""Module 2 exercises: Brownian motion.

Replace each `raise NotImplementedError` with your code. Use numpy and
scipy.stats (norm, binom). Check yourself with:

    uv run pytest tests/test_ex_m02.py -v

A test is SKIPPED until you attempt the function, then it passes or fails.
"""

import numpy as np
from scipy.stats import binom, norm


def max_density(m, T):
    """Density of the running maximum M_T = max_{t<=T} W_t at level m > 0.

    The reflection principle gives the CDF P(M_T <= m) = 2 Phi(m / sqrt(T)) - 1.
    Differentiate it in m (chain rule: Phi' is the normal density norm.pdf) and
    return the derivative. Works for a numpy array m too.
    """
    raise NotImplementedError


def scaled_walk_cdf(n, x):
    """EXACT P(W^(n)_1 <= x) for the scaled coin walk with n fair steps of size 1/sqrt(n).

    W^(n)_1 = (2B - n) / sqrt(n) with B ~ Binomial(n, 1/2) the number of ups.
    Turn "W <= x" into "B <= something" and use binom.cdf. Careful at the
    points W can actually take: P(W <= x) includes P(W = x).
    """
    raise NotImplementedError


def sample_brownian_at(times, n_paths, rng):
    """Sample Brownian motion at the increasing times t_1 < t_2 < ... (all > 0).

    Return an array of shape (n_paths, len(times)); column j holds W_{t_j}.
    Use independent increments: W_{t_j} - W_{t_{j-1}} ~ N(0, t_j - t_{j-1}),
    drawn with rng.standard_normal. The times need not be equally spaced.
    """
    raise NotImplementedError


def bridge_cross_prob(a, b, m, dt):
    """Probability that Brownian motion, known to be at a at time 0 and at b at
    time dt, reaches level m somewhere in between.

    If a >= m or b >= m it certainly did (return 1.0). Otherwise use the
    Brownian-bridge formula from notebook section 6. Return a float.
    """
    raise NotImplementedError


def first_passage_median(m):
    """Median of the first time tau_m that Brownian motion hits level m > 0:
    the t with P(tau_m <= t) = 1/2.

    Set the reflection-principle CDF equal to 1/2 and solve for t
    (norm.ppf undoes norm.cdf).
    """
    raise NotImplementedError
