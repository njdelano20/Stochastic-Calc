"""Grades exercises/m07.py (Module 7: Black-Scholes, three ways)."""

import numpy as np
import pytest

from conftest import attempt, exercise
from stochcalc import pricing

ex = exercise("m07")
P = dict(K=100.0, r=0.05, sigma=0.2, T=1.0)


@pytest.mark.parametrize("S", [80.0, 100.0, 125.0])
def test_call_gamma_numeric(S):
    got = attempt(ex.call_gamma_numeric, S, **P)
    assert abs(got - pricing.bs_greeks(S, **P)["gamma"]) < 1e-6
    assert got > 0, "a call is convex in S"


def test_one_period_replication():
    delta, bond, price = attempt(ex.one_period_replication, 50.0, 60.0, 40.0, 1.1, 5.0, 0.0)
    assert abs(delta * 60 + bond * 1.1 - 5.0) < 1e-12 and abs(delta * 40 + bond * 1.1 - 0.0) < 1e-12
    assert abs(price - (delta * 50 + bond)) < 1e-12
    # a put: delta must be negative, bond positive
    delta, bond, price = attempt(ex.one_period_replication, 50.0, 60.0, 40.0, 1.1, 0.0, 10.0)
    assert delta < 0 < bond and 0 < price < 10
    # a claim paying 1 in both states is a bond: worth 1/R, no shares
    delta, bond, price = attempt(ex.one_period_replication, 50.0, 60.0, 40.0, 1.1, 1.0, 1.0)
    assert abs(delta) < 1e-12 and abs(price - 1 / 1.1) < 1e-12


@pytest.mark.parametrize("N", [1, 2, 7, 100])
def test_binomial_put_european(N):
    got = attempt(ex.binomial_put, 100.0, 100.0, 0.05, 0.2, 1.0, N)
    want = pricing.crr_tree(100.0, 100.0, 0.05, 0.2, 1.0, N, payoff=pricing.put_payoff(100.0))["price"]
    assert abs(got - want) < 1e-10


def test_binomial_put_american():
    am = attempt(ex.binomial_put, 100.0, 110.0, 0.05, 0.3, 1.0, 200, american=True)
    eu = attempt(ex.binomial_put, 100.0, 110.0, 0.05, 0.3, 1.0, 200)
    want = pricing.crr_tree(100.0, 110.0, 0.05, 0.3, 1.0, 200, payoff=pricing.put_payoff(110.0),
                            american=True)["price"]
    assert abs(am - want) < 1e-10 and am > eu
    assert abs(eu - pricing.bs_put(100.0, 110.0, 0.05, 0.3, 1.0)) < 0.05


@pytest.mark.parametrize("vol", [0.1, 0.25, 0.6])
def test_implied_vol_round_trip(vol):
    price = pricing.bs_call(100.0, 105.0, 0.03, vol, 0.5)
    got = attempt(ex.implied_vol, price, 100.0, 105.0, 0.03, 0.5)
    assert abs(got - vol) < 1e-7


def test_mc_call(rng):
    mean, se = attempt(ex.mc_call, 100.0, 100.0, 0.05, 0.2, 1.0, 200_000, rng)
    assert 0.02 < se < 0.05, "stderr of the canonical call with 200k paths is about 0.033"
    assert abs(mean - pricing.bs_call(100.0, **P)) < 4 * se
    _, se4 = attempt(ex.mc_call, 100.0, 100.0, 0.05, 0.2, 1.0, 50_000, rng)
    assert 1.8 < se4 / se < 2.2, "a quarter of the paths should double the stderr"
