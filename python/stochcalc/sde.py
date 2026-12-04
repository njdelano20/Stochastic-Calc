"""Modules 5 and 8: stochastic differential equations and how to simulate them.

An SDE  dX = mu(t, X) dt + sigma(t, X) dW  is a recipe: over a short step,
move by the drift times dt plus the volatility times a fresh N(0, dt) shock.
Euler-Maruyama follows that recipe literally; Milstein adds the next term of
the Ito-Taylor expansion and converges faster path by path.
"""

from __future__ import annotations

from typing import Callable

import numpy as np

Coef = Callable[[float, np.ndarray], np.ndarray]


def _shocks(n_paths: int, n_steps: int, dt: float, rng, dW: np.ndarray | None) -> np.ndarray:
    if dW is not None:
        return dW
    return rng.standard_normal((n_paths, n_steps)) * np.sqrt(dt)


def euler_maruyama(mu: Coef, sigma: Coef, x0: float, T: float, n_steps: int,
                   n_paths: int = 1, rng=None, dW: np.ndarray | None = None):
    """X_{k+1} = X_k + mu dt + sigma dW. Returns (t, X) with X shape (n_paths, n_steps+1).

    Pass dW (shape (n_paths, n_steps)) to drive several schemes with the SAME
    Brownian path, which is how strong error is measured.
    """
    dt = T / n_steps
    dW = _shocks(n_paths, n_steps, dt, rng, dW)
    n_paths = dW.shape[0]
    t = np.linspace(0.0, T, n_steps + 1)
    X = np.empty((n_paths, n_steps + 1))
    X[:, 0] = x0
    for k in range(n_steps):
        x = X[:, k]
        X[:, k + 1] = x + mu(t[k], x) * dt + sigma(t[k], x) * dW[:, k]
    return t, X


def milstein(mu: Coef, sigma: Coef, dsigma_dx: Coef, x0: float, T: float, n_steps: int,
             n_paths: int = 1, rng=None, dW: np.ndarray | None = None):
    """Euler-Maruyama plus 1/2 sigma sigma' (dW^2 - dt), the Ito correction term."""
    dt = T / n_steps
    dW = _shocks(n_paths, n_steps, dt, rng, dW)
    n_paths = dW.shape[0]
    t = np.linspace(0.0, T, n_steps + 1)
    X = np.empty((n_paths, n_steps + 1))
    X[:, 0] = x0
    for k in range(n_steps):
        x = X[:, k]
        s = sigma(t[k], x)
        X[:, k + 1] = (x + mu(t[k], x) * dt + s * dW[:, k]
                       + 0.5 * s * dsigma_dx(t[k], x) * (dW[:, k] ** 2 - dt))
    return t, X


def coarsen(dW: np.ndarray, factor: int) -> np.ndarray:
    """Add up groups of `factor` fine increments: the same path on a coarser grid."""
    n_paths, n = dW.shape
    return dW.reshape(n_paths, n // factor, factor).sum(axis=2)


# ---------------------------------------------------------------- GBM

def gbm_exact(S0: float, mu: float, sigma: float, t: np.ndarray, W: np.ndarray) -> np.ndarray:
    """S_t = S0 exp((mu - sigma^2/2) t + sigma W_t): the solution of dS = mu S dt + sigma S dW."""
    return S0 * np.exp((mu - 0.5 * sigma**2) * t + sigma * W)


def gbm_terminal(S0: float, mu: float, sigma: float, T: float, n_paths: int, rng) -> np.ndarray:
    """Sample S_T directly (no time stepping needed: it is lognormal)."""
    Z = rng.standard_normal(n_paths)
    return S0 * np.exp((mu - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)


# ---------------------------------------------------------------- OU / Vasicek

def ou_exact(x0: float, theta: float, mean: float, sigma: float, T: float, n_steps: int,
             n_paths: int, rng) -> tuple[np.ndarray, np.ndarray]:
    """Exact sampling of dX = theta (mean - X) dt + sigma dW (no discretisation bias)."""
    dt = T / n_steps
    e = np.exp(-theta * dt)
    sd = sigma * np.sqrt((1 - e**2) / (2 * theta))
    t = np.linspace(0.0, T, n_steps + 1)
    X = np.empty((n_paths, n_steps + 1))
    X[:, 0] = x0
    for k in range(n_steps):
        X[:, k + 1] = X[:, k] * e + mean * (1 - e) + sd * rng.standard_normal(n_paths)
    return t, X


def ou_mean(x0: float, theta: float, mean: float, t):
    return mean + (x0 - mean) * np.exp(-theta * np.asarray(t))


def ou_var(theta: float, sigma: float, t):
    return sigma**2 / (2 * theta) * (1 - np.exp(-2 * theta * np.asarray(t)))


def vasicek_bond(r0: float, a: float, b: float, sigma: float, T: float) -> float:
    """Zero-coupon bond price E[exp(-int_0^T r dt)] for dr = a (b - r) dt + sigma dW."""
    B = (1 - np.exp(-a * T)) / a
    lnA = (b - sigma**2 / (2 * a**2)) * (B - T) - sigma**2 * B**2 / (4 * a)
    return float(np.exp(lnA - B * r0))


# ---------------------------------------------------------------- CIR

def cir_euler(r0: float, a: float, b: float, sigma: float, T: float, n_steps: int,
              n_paths: int, rng) -> tuple[np.ndarray, np.ndarray]:
    """Full-truncation Euler for dr = a (b - r) dt + sigma sqrt(r) dW.

    sqrt(r) is undefined for r < 0, which a plain Euler step can produce; full
    truncation uses max(r, 0) inside the drift and the square root.
    """
    dt = T / n_steps
    t = np.linspace(0.0, T, n_steps + 1)
    r = np.empty((n_paths, n_steps + 1))
    r[:, 0] = r0
    for k in range(n_steps):
        rp = np.maximum(r[:, k], 0.0)
        r[:, k + 1] = (r[:, k] + a * (b - rp) * dt
                       + sigma * np.sqrt(rp * dt) * rng.standard_normal(n_paths))
    return t, r


def cir_mean(r0: float, a: float, b: float, t):
    return b + (r0 - b) * np.exp(-a * np.asarray(t))


def cir_bond(r0: float, a: float, b: float, sigma: float, T: float) -> float:
    """Closed-form CIR zero-coupon bond price."""
    h = np.sqrt(a**2 + 2 * sigma**2)
    eh = np.exp(h * T) - 1
    den = 2 * h + (a + h) * eh
    B = 2 * eh / den
    A = (2 * h * np.exp((a + h) * T / 2) / den) ** (2 * a * b / sigma**2)
    return float(A * np.exp(-B * r0))


def feller_ok(a: float, b: float, sigma: float) -> bool:
    """2ab >= sigma^2: the CIR rate never touches zero."""
    return 2 * a * b >= sigma**2
