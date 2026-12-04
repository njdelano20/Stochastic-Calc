"""Module 0: the calculus the rest of the course leans on, done numerically.

A derivative is a limit of slopes; an integral is a limit of sums. Computing
both by brute force first makes the symbolic rules (product rule, power rule,
integration by parts) something you can *check* instead of memorise.
"""

from __future__ import annotations

import math
from typing import Callable

import numpy as np

Fn = Callable[[np.ndarray | float], np.ndarray | float]


def derivative(f: Fn, x: float, h: float = 1e-5) -> float:
    """Central difference (f(x+h) - f(x-h)) / 2h. Error shrinks like h^2."""
    return float((f(x + h) - f(x - h)) / (2 * h))


def second_derivative(f: Fn, x: float, h: float = 1e-4) -> float:
    """(f(x+h) - 2 f(x) + f(x-h)) / h^2: the curvature Ito's formula needs."""
    return float((f(x + h) - 2 * f(x) + f(x - h)) / h**2)


def partial(f: Callable[..., float], args: tuple[float, ...], i: int, h: float = 1e-5) -> float:
    """Partial derivative of f with respect to its i-th argument."""
    up = list(args)
    dn = list(args)
    up[i] += h
    dn[i] -= h
    return float((f(*up) - f(*dn)) / (2 * h))


def riemann_sum(f: Fn, a: float, b: float, n: int, rule: str = "left") -> float:
    """Sum of f(point) * width over n equal slices of [a, b].

    rule = "left", "right" or "mid". The left rule is the one the Ito integral
    insists on later: evaluate *before* you see the increment.
    """
    x = np.linspace(a, b, n + 1)
    dx = (b - a) / n
    if rule == "left":
        pts = x[:-1]
    elif rule == "right":
        pts = x[1:]
    elif rule == "mid":
        pts = 0.5 * (x[:-1] + x[1:])
    else:
        raise ValueError(f"unknown rule {rule!r}")
    return float(np.sum(f(pts)) * dx)


def trapezoid(f: Fn, a: float, b: float, n: int = 1000) -> float:
    """Trapezoid rule: average of left and right sums. Error shrinks like 1/n^2."""
    x = np.linspace(a, b, n + 1)
    return float(np.trapezoid(f(x), x))


def taylor_poly(derivs: list[float], x0: float, x: np.ndarray | float) -> np.ndarray | float:
    """sum_k derivs[k] / k! * (x - x0)^k, given f(x0), f'(x0), f''(x0), ..."""
    dx = np.asarray(x, dtype=float) - x0
    return sum(d / math.factorial(k) * dx**k for k, d in enumerate(derivs))
