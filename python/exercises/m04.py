"""Module 4 exercises: Ito's formula.

Replace each `raise NotImplementedError` with your code. Use numpy (and the
`stochcalc` helpers where it says so). Check yourself with:

    uv run pytest tests/test_ex_m04.py -v

A test is SKIPPED until you attempt the function, then it passes or fails.
"""

import numpy as np


def taylor_increment(fp, fpp, dx):
    """Return the second-order Taylor increment f'(x) dx + 1/2 f''(x) dx^2.

    fp, fpp are the NUMBERS f'(x) and f''(x) (not functions); dx may be a numpy
    array. This is the calculus-flavoured one: Module 0 section 4, and the first
    line of the derivation of Ito's formula.
    """
    raise NotImplementedError


def ito_coefficients(fp, fpp, mu, sigma):
    """X follows dX = mu dt + sigma dW. Ito's formula writes df(X) = a dt + b dW.

    Given the numbers f'(X), f''(X), mu and sigma, return the tuple (a, b).
    (Hint: which terms of (dX)^2 survive? dt*dt = 0, dt*dW = 0, dW*dW = dt.)
    """
    raise NotImplementedError


def w_cubed_via_ito(t, W):
    """Rebuild W_T^3 from Ito's formula, path by path.

    d(W^3) = 3 W^2 dW + 3 W dt. Return the array of W_T^3 values built from
    those two integrals (use stochcalc.ito.ito_integral and
    stochcalc.ito.riemann_dt; take the last column). t has shape (n+1,),
    W has shape (n_paths, n+1).
    """
    raise NotImplementedError


def correlated_brownian(rho, n_steps, T, n_paths, rng):
    """Return (t, W1, W2): two Brownian motions with dW1 dW2 = rho dt.

    Build them from two INDEPENDENT standard-normal increment arrays with the
    Cholesky factor of [[1, rho], [rho, 1]]. Shapes: t (n_steps+1,), W1 and W2
    (n_paths, n_steps+1), both starting at 0.
    """
    raise NotImplementedError


def log_price_mean(mu, sigma, T):
    """S is a GBM: dS = mu S dt + sigma S dW. Return E[log(S_T / S_0)].

    Use Ito's formula on f(S) = log S. (It is NOT mu * T.)
    """
    raise NotImplementedError
