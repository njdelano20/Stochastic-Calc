"""Unit tests for stochcalc: each function against a known closed form."""

import numpy as np
import pytest

from stochcalc import brownian, canonical, discrete, ito, measure, montecarlo, pricing, sde


def test_canonical_three_routes_agree():
    routes = canonical.all_routes()
    vals = np.array(list(routes.values()))
    assert vals.max() - vals.min() < canonical.TOL, routes
    assert abs(routes["closed form"] - 10.450583572185565) < 1e-9


def test_put_call_parity_and_pde_put():
    S, K, r, s, T = 105.0, 100.0, 0.03, 0.25, 0.75
    assert abs(pricing.bs_call(S, K, r, s, T) - pricing.bs_put(S, K, r, s, T) - (S - K * np.exp(-r * T))) < 1e-12
    put = pricing.pde_price(S, K, r, s, T, payoff=pricing.put_payoff(K), nx=3000, nt=1500)
    assert abs(put - pricing.bs_put(S, K, r, s, T)) < 1e-4


def test_greeks_match_finite_differences():
    S, K, r, s, T = 100.0, 95.0, 0.05, 0.2, 0.5
    g = pricing.bs_greeks(S, K, r, s, T)
    h = 1e-4
    assert abs(g["delta"] - (pricing.bs_call(S + h, K, r, s, T) - pricing.bs_call(S - h, K, r, s, T)) / (2 * h)) < 1e-6
    assert abs(g["vega"] - (pricing.bs_call(S, K, r, s + h, T) - pricing.bs_call(S, K, r, s - h, T)) / (2 * h)) < 1e-5
    assert abs(g["rho"] - (pricing.bs_call(S, K, r + h, s, T) - pricing.bs_call(S, K, r - h, s, T)) / (2 * h)) < 1e-5
    # theta is dV/dt (calendar time): minus the derivative in time-to-expiry
    assert abs(g["theta"] + (pricing.bs_call(S, K, r, s, T + h) - pricing.bs_call(S, K, r, s, T - h)) / (2 * h)) < 1e-5


def test_crr_replication_and_american_put():
    tree = pricing.crr_tree(100, 100, 0.05, 0.2, 1.0, 1)
    u = np.exp(0.2)
    # one step: Delta*S*u + B*e^r = payoff up, Delta*S/u + B*e^r = payoff down
    assert abs(tree["delta"] * 100 * u + tree["bond"] * np.exp(0.05) - (100 * u - 100)) < 1e-10
    assert abs(tree["delta"] * 100 / u + tree["bond"] * np.exp(0.05)) < 1e-10
    eu = pricing.crr_tree(100, 100, 0.05, 0.2, 1.0, 500, pricing.put_payoff(100))["price"]
    am = pricing.crr_tree(100, 100, 0.05, 0.2, 1.0, 500, pricing.put_payoff(100), american=True)["price"]
    assert am > eu + 0.2   # early exercise premium for a put with r > 0


def test_cond_expectation_martingale():
    paths = discrete.coin_paths(6)
    S = discrete.walk(paths)
    assert np.allclose(discrete.cond_expectation(S[:, 6], paths, 3), S[:, 3])
    M = S[:, 6] ** 2 - 6
    assert np.allclose(discrete.cond_expectation(M, paths, 2), S[:, 2] ** 2 - 2)


def test_ruin_formulas_vs_simulation():
    g = np.random.default_rng(1)
    low, steps = discrete.simulate_exit(3, 5, 20_000, g)
    assert montecarlo.estimate(low.astype(float)).contains(discrete.ruin_probability(3, 5))
    assert montecarlo.estimate(steps.astype(float)).contains(discrete.ruin_duration(3, 5))
    p = 0.45
    low, _ = discrete.simulate_exit(4, 4, 20_000, g, p=p)
    assert montecarlo.estimate(low.astype(float)).contains(discrete.ruin_probability(4, 4, p))


def test_brownian_reflection():
    g = np.random.default_rng(2)
    t, W = brownian.brownian_paths(400, 1.0, 20_000, g)
    hit = brownian.brownian_bridge_max_correction(W, 1.0, t[1])
    assert montecarlo.estimate(hit).contains(brownian.max_hit_prob(1.0, 1.0))
    raw = (W.max(axis=1) >= 1.0).mean()
    assert raw < brownian.max_hit_prob(1.0, 1.0)   # discrete monitoring misses crossings


def test_ito_integral_W_dW():
    g = np.random.default_rng(3)
    t, W = brownian.brownian_paths(20_000, 1.0, 50, g)
    I = ito.ito_integral(W, W)[:, -1]
    S = ito.stratonovich_integral(W, W)[:, -1]
    assert np.allclose(I, 0.5 * (W[:, -1] ** 2 - 1.0), atol=0.05)
    assert np.allclose(S, 0.5 * W[:, -1] ** 2, atol=1e-10)   # exact: telescoping
    assert np.allclose(ito.quadratic_variation(W), 1.0, atol=0.06)


def test_sde_schemes_and_closed_forms():
    g = np.random.default_rng(4)
    mu, s = 0.1, 0.3
    dW = g.standard_normal((2000, 2 ** 10)) * np.sqrt(1 / 2 ** 10)
    W_T = dW.sum(axis=1)
    exact = sde.gbm_exact(1.0, mu, s, 1.0, W_T)
    _, E = sde.euler_maruyama(lambda t, x: mu * x, lambda t, x: s * x, 1.0, 1.0, 2 ** 10, dW=dW)
    _, M = sde.milstein(lambda t, x: mu * x, lambda t, x: s * x, lambda t, x: s + 0 * x, 1.0, 1.0, 2 ** 10, dW=dW)
    assert np.abs(M[:, -1] - exact).mean() < np.abs(E[:, -1] - exact).mean() / 5
    _, X = sde.ou_exact(1.0, 2.0, 0.5, 0.3, 1.0, 50, 40_000, g)
    assert montecarlo.estimate(X[:, -1]).contains(sde.ou_mean(1.0, 2.0, 0.5, 1.0))
    assert abs(X[:, -1].var() - sde.ou_var(2.0, 0.3, 1.0)) < 0.002
    _, r = sde.cir_euler(0.03, 1.5, 0.04, 0.1, 1.0, 200, 20_000, g)
    assert montecarlo.estimate(r[:, -1]).contains(sde.cir_mean(0.03, 1.5, 0.04, 1.0))
    disc = np.exp(-r[:, :-1].sum(axis=1) * (1 / 200))
    assert montecarlo.estimate(disc).contains(sde.cir_bond(0.03, 1.5, 0.04, 0.1, 1.0), z=5)
    _, v = sde.ou_exact(0.03, 1.5, 0.04, 0.01, 1.0, 400, 20_000, g)
    disc = np.exp(-0.5 * (v[:, :-1] + v[:, 1:]).sum(axis=1) / 400)
    assert montecarlo.estimate(disc).contains(sde.vasicek_bond(0.03, 1.5, 0.04, 0.01, 1.0), z=5)


def test_girsanov_removes_drift():
    g = np.random.default_rng(5)
    theta, T = 0.7, 1.0
    W_T = g.standard_normal(200_000) * np.sqrt(T)
    Z = measure.girsanov_density(theta, W_T, T)
    assert montecarlo.estimate(Z).contains(1.0)
    m, se = measure.weighted_mean(W_T + theta * T, Z)
    assert abs(m) < 4 * se
    # stochastic_exponential with constant theta agrees with the closed form
    t, W = brownian.brownian_paths(100, T, 10, g)
    Zp = measure.stochastic_exponential(np.full_like(W, theta), W, t)
    assert np.allclose(Zp[:, -1], measure.girsanov_density(theta, W[:, -1], T))


def test_asian_control_variate_consistent():
    g = np.random.default_rng(6)
    args = (100.0, 100.0, 0.05, 0.2, 1.0, 12)
    plain = montecarlo.asian_call_mc(*args, 40_000, g, "plain")
    cv = montecarlo.asian_call_mc(*args, 40_000, g, "control")
    assert cv.stderr < plain.stderr / 10
    assert abs(plain.mean - cv.mean) < 4 * np.hypot(plain.stderr, cv.stderr)
    # geometric closed form vs its own MC
    S = montecarlo.gbm_fixings(*args[:1], 0.05, 0.2, 1.0, 12, 100_000, g)
    geo = np.exp(-0.05) * np.maximum(np.exp(np.log(S).mean(axis=1)) - 100, 0)
    assert montecarlo.estimate(geo).contains(montecarlo.geometric_asian_call(*args))


@pytest.mark.parametrize("fn", [montecarlo.delta_pathwise, montecarlo.delta_likelihood_ratio, montecarlo.delta_bump])
def test_mc_deltas(fn):
    g = np.random.default_rng(7)
    est = fn(100.0, 100.0, 0.05, 0.2, 1.0, 200_000, g)
    assert est.contains(pricing.bs_greeks(100.0, 100.0, 0.05, 0.2, 1.0)["delta"])
