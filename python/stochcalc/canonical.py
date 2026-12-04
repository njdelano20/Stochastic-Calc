"""The canonical thread: ONE option, priced three independent ways.

A one-year at-the-money European call on a non-dividend stock. Each module
adds a piece of the machinery; Module 7 puts the three routes side by side
and checks they agree to four decimal places.

    route 1  hedging      replicate it with stock + bond on a binomial tree
    route 2  PDE          Feynman-Kac -> Black-Scholes PDE -> Crank-Nicolson
    route 3  expectation  discounted risk-neutral average, by exact quadrature
"""

from __future__ import annotations

from . import pricing

S0 = 100.0     # spot price
K = 100.0      # strike
r = 0.05       # risk-free rate (continuous)
sigma = 0.20   # volatility
T = 1.0        # years to expiry
MU = 0.12      # real-world drift: used only to show the price does NOT depend on it

PARAMS = dict(S0=S0, K=K, r=r, sigma=sigma, T=T)
TOL = 1e-4     # "agree to the fourth decimal place"


def closed_form() -> float:
    return float(pricing.bs_call(S0, K, r, sigma, T))


def by_hedging(N: int = 4000) -> float:
    return pricing.crr_price(S0, K, r, sigma, T, N)


def by_pde(nx: int = 3000, nt: int = 1500) -> float:
    return pricing.pde_price(S0, K, r, sigma, T, nx=nx, nt=nt)


def by_expectation() -> float:
    return pricing.risk_neutral_price(S0, K, r, sigma, T)


def all_routes() -> dict[str, float]:
    return {
        "closed form": closed_form(),
        "hedging": by_hedging(),
        "pde": by_pde(),
        "expectation": by_expectation(),
    }
