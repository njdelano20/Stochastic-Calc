"""Grades chapter02/lab.py (Loan Book Risk Engine). Failure messages name the property that broke, not the answer."""

import re

import numpy as np
import pytest
from scipy import stats
from scipy.integrate import quad

from common import ROOT
from conftest import attempt, lab

L = lab(2)


def test_lab_does_not_use_scipy():
    src = (ROOT / "chapter02" / "lab.py").read_text(encoding="utf-8")
    assert not re.search(r"^\s*(import|from)\s+scipy", src, re.M), "build these yourself: numpy, math, statistics only"


# ---------------------------------------------------------------- stage 1

def test_stage1_empirical_pmf(rng):
    x = rng.poisson(3, 5000)
    v, p = attempt(L.empirical_pmf, x)
    v, p = np.asarray(v), np.asarray(p)
    assert np.all(np.diff(v) > 0), "values distinct and ascending"
    assert p.sum() == pytest.approx(1), "probabilities sum to 1"
    for val in (0, 3, 7):
        assert p[v == val][0] == pytest.approx(np.mean(x == val)), "each probability is that value's frequency"


def test_stage1_cdf():
    v, p = np.array([0, 1, 2, 5]), np.array([0.5, 0.25, 0.15, 0.10])
    assert attempt(L.cdf_at, v, p, 1) == pytest.approx(0.75), "P(X <= x) includes x itself"
    assert L.cdf_at(v, p, 4) == pytest.approx(0.90), "x between values: count everything at or below it"
    assert L.cdf_at(v, p, -1) == 0 and L.cdf_at(v, p, 9) == pytest.approx(1)


# ---------------------------------------------------------------- stage 2

@pytest.mark.parametrize("n,p", [(10, 0.3), (500, 0.022), (40, 0.5)])
def test_stage2_binom_pmf(n, p):
    k = np.arange(0, n + 1)
    got = np.asarray(attempt(L.binom_pmf, n, p, k), float)
    assert got.shape == k.shape, "array k in, array out"
    assert np.allclose(got, stats.binom.pmf(k, n, p), rtol=1e-9, atol=1e-15)
    assert float(L.binom_pmf(n, p, 3)) == pytest.approx(stats.binom.pmf(3, n, p)), "int k works too"


@pytest.mark.parametrize("n,p,k", [(500, 0.022, 20), (20, 0.5, 10), (10, 0.1, 0)])
def test_stage2_binom_tail(n, p, k):
    assert attempt(L.binom_tail, n, p, k) == pytest.approx(stats.binom.sf(k, n, p), rel=1e-8, abs=1e-12), \
        "P(K > k): strictly more than k"


# ---------------------------------------------------------------- stage 3

@pytest.mark.parametrize("lam", [0.5, 11.0, 40.0])
def test_stage3_poisson_pmf(lam):
    k = np.arange(0, 120)
    got = np.asarray(attempt(L.poisson_pmf, lam, k), float)
    assert np.allclose(got, stats.poisson.pmf(k, lam), rtol=1e-9, atol=1e-15)


def test_stage3_dispersion(rng):
    assert attempt(L.dispersion, [1, 3, 2, 6]) == pytest.approx(np.var([1, 3, 2, 6], ddof=1) / 3), \
        "sample variance (divide by n - 1) over the mean"
    assert abs(L.dispersion(rng.poisson(5, 100_000)) - 1) < 0.02, "Poisson counts: about 1"


# ---------------------------------------------------------------- stage 4

def test_stage4_fit_rate(rng):
    w = rng.exponential(1 / 0.25, 200_000)
    assert attempt(L.fit_rate, w) == pytest.approx(1 / np.mean(w)), "the fitted rate's mean must equal the sample mean"


def test_stage4_conditional_survival(rng):
    w = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10.0])
    assert attempt(L.conditional_survival, w, 4, 3) == pytest.approx(3 / 6), \
        "condition on W > s (6 waits), then count W > s + t among them (3)"
    e = rng.exponential(2.0, 400_000)
    assert abs(L.conditional_survival(e, 3, 1) - np.mean(e > 1)) < 0.01, "exponential waits are memoryless"


# ---------------------------------------------------------------- stage 5

def test_stage5_mean_var():
    m, v = attempt(L.mean_var, [0, 450_000], [0.98, 0.02])
    assert m == pytest.approx(9000) and v == pytest.approx(450_000**2 * 0.02 * 0.98)
    m, v = L.mean_var([1, 2, 3, 4, 5, 6], [1 / 6] * 6)
    assert (m, v) == (pytest.approx(3.5), pytest.approx(35 / 12))


def test_stage5_linear_moments():
    assert attempt(L.linear_moments, 9000, 4e9, -1, 20_000) == (pytest.approx(11_000), pytest.approx(4e9)), \
        "Y = 20,000 - X: the shift moves the mean only; a sign flip doesn't change the variance"
    assert L.linear_moments(2, 3, 5, 1) == (pytest.approx(11), pytest.approx(75))


# ---------------------------------------------------------------- stage 6

def test_stage6_var_of_sum(rng):
    X = rng.multivariate_normal([0, 0, 0], [[1, 0.5, 0.2], [0.5, 2, -0.3], [0.2, -0.3, 1.5]], 50_000)
    C = np.cov(X.T)
    assert attempt(L.var_of_sum, C) == pytest.approx(np.var(X.sum(axis=1), ddof=1), rel=1e-9), \
        "every pair counts: the off-diagonal covariances, both ways round"
    assert L.var_of_sum(np.diag([1.0, 2.0, 3.0])) == pytest.approx(6), "uncorrelated: variances just add"


# ---------------------------------------------------------------- stage 7

JOINT = np.array([[0.90, 0.04], [0.03, 0.03]])  # rows: A defaults 0/1; cols: B defaults 0/1


def test_stage7_marginals():
    px, py = attempt(L.marginals, JOINT)
    assert np.allclose(px, [0.94, 0.06]), "P(X = x_i): add across row i"
    assert np.allclose(py, [0.93, 0.07]), "P(Y = y_j): add down column j"


def test_stage7_cov_from_joint():
    assert attempt(L.cov_from_joint, JOINT, [0, 1], [0, 1]) == pytest.approx(0.03 - 0.06 * 0.07)
    xs, ys = np.array([-1.0, 2.0, 5.0]), np.array([0.0, 10.0])
    J = np.outer([0.2, 0.5, 0.3], [0.6, 0.4])
    assert L.cov_from_joint(J, xs, ys) == pytest.approx(0, abs=1e-12), "independent joint: covariance 0"


# ---------------------------------------------------------------- stage 8

def test_stage8_density_prob():
    beta22 = lambda x: 6 * x * (1 - x)
    assert attempt(L.density_prob, beta22, 0.7, 1.0) == pytest.approx(quad(beta22, 0.7, 1)[0], abs=1e-6)
    assert L.density_prob(beta22, 0.0, 1.0) == pytest.approx(1, abs=1e-6), "a density has total area 1"
    expo = lambda x: 0.5 * np.exp(-0.5 * x)
    assert L.density_prob(expo, 1, 4) == pytest.approx(np.exp(-0.5) - np.exp(-2), abs=1e-6)


@pytest.mark.parametrize("k", [1.0, 2.0, 3.0, 4.5])
def test_stage8_normal_tail(k):
    assert attempt(L.normal_tail, k) == pytest.approx(2 * stats.norm.sf(k), rel=1e-7), "both tails: |Z| > k"


# ---------------------------------------------------------------- stage 9

def joint3(f):
    p = np.zeros((2, 2, 2))
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                p[a, b, c] = f(a, b, c)
    return p


def test_stage9_independence_checks():
    indep = joint3(lambda a, b, c: (0.3 if a else 0.7) * (0.5) * (0.1 if c else 0.9))
    xor = joint3(lambda a, b, c: 0.25 if c == (a ^ b) else 0.0)          # C happens iff exactly one of A, B
    linked = joint3(lambda a, b, c: 0.5 if a == b == c else 0.0)          # all three move together
    assert tuple(attempt(L.independence_checks, indep)) == (True, True)
    assert tuple(L.independence_checks(xor)) == (True, False), "pairwise independent, yet C is fixed by A and B together"
    assert tuple(L.independence_checks(linked)) == (False, False)


# ---------------------------------------------------------------- stage 10

def test_stage10_mixture_and_posterior():
    k = np.arange(0, 60)
    pmfs = np.array([stats.binom.pmf(k, 500, 0.015), stats.binom.pmf(k, 500, 0.05)])
    w = np.array([0.8, 0.2])
    mix = np.asarray(attempt(L.mixture_pmf, w, pmfs))
    assert np.allclose(mix, 0.8 * pmfs[0] + 0.2 * pmfs[1]), "weight each stage's pmf by the stage's probability"
    post = np.asarray(attempt(L.posterior_stage, w, pmfs[:, 15]))
    assert post.sum() == pytest.approx(1), "the posterior is a distribution over stages"
    assert post[1] == pytest.approx(0.2 * pmfs[1, 15] / mix[15]), "P(stage | k) = P(stage) P(k | stage) / P(k)"
    assert np.allclose(L.posterior_stage(w, [0.3, 0.3]), w), "an observation equally likely in every stage changes nothing"


# ---------------------------------------------------------------- stage 11

def test_stage11_standard_error(rng):
    x = rng.normal(0, 2, 10_000)
    assert attempt(L.standard_error, x) == pytest.approx(np.std(x, ddof=1) / 100), \
        "the spread of the MEAN of n samples, not of one sample"


def test_stage11_clt_quantile():
    q = attempt(L.clt_quantile, 9000, 4e8, 500, 0.99)
    assert q == pytest.approx(stats.norm.ppf(0.99, 500 * 9000, np.sqrt(500 * 4e8)), rel=1e-9), \
        "the sum has mean n*mean and standard deviation sqrt(n*var)"
    assert L.clt_quantile(1, 4, 100, 0.5) == pytest.approx(100), "the median of a normal is its mean"


# ---------------------------------------------------------------- stage 12

def test_stage12_compound_poisson(rng):
    lam, p, m, v = 600, 0.03, 300_000.0, 150_000.0**2
    E, V = attempt(L.compound_poisson_moments, lam, p, m, v)
    assert E == pytest.approx(lam * p * m), "E[total] = E[number kept] x E[cost each]"
    # simulate: thin a Poisson, add gamma-distributed costs
    years = 100_000
    kept = rng.binomial(rng.poisson(lam, years), p)
    shape = m**2 / v
    tot = np.array([rng.gamma(shape, m / shape, c).sum() for c in kept[:20_000]])
    se = tot.var(ddof=1) * np.sqrt(2 / (len(tot) - 1))
    assert abs(V - tot.var(ddof=1)) < 5 * se, "Var(total) must include the spread in the count AND in each cost"
