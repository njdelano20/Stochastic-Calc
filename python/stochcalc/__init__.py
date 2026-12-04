"""stochcalc: stochastic calculus for finance, verified numerically.

Companion code to the Stochastic-Calc textbook. Every module is small and
readable on purpose: the notebooks import from here so that the same function
that is explained once can be reused (and tested) everywhere after.

Modules
-------
calculus    numerical derivatives, integrals and Taylor polynomials (Module 0)
discrete    coin walks, filtrations, martingales, gambler's ruin   (Module 1)
brownian    Brownian paths, scaled walks, reflection principle     (Module 2)
ito         variation, Ito and Stratonovich sums                   (Module 3-4)
sde         Euler-Maruyama, Milstein, GBM / OU / Vasicek / CIR     (Module 5, 8)
measure     Radon-Nikodym weights and Girsanov reweighting         (Module 6)
pricing     Black-Scholes, Greeks, binomial tree, PDE, quadrature  (Module 7)
montecarlo  estimators with standard errors, variance reduction    (Module 8)
canonical   the one option priced three independent ways           (thread)
"""

from . import (  # noqa: F401
    brownian,
    calculus,
    canonical,
    discrete,
    ito,
    measure,
    montecarlo,
    pricing,
    sde,
)

__version__ = "0.1.0"


def rng(seed: int = 2026):
    """The one random generator every notebook uses, so results reproduce."""
    import numpy as np

    return np.random.default_rng(seed)
