"""Grades chapter01/lab.py (Market Odds). Failure messages name the property that broke, not the answer."""

import itertools

import numpy as np
import pytest

from conftest import attempt, lab

L = lab(1)
def P(A):
    return float(np.mean(A))


def CP(A, B):
    return P(np.asarray(A) & np.asarray(B)) / P(B)


KEYS = {"A", "B", "A and B", "A or B", "not A", "A only", "neither"}


def masks(rng, n=4000, pa=0.55, pb=0.5):
    return rng.random(n) < pa, rng.random(n) < pb


# ---------------------------------------------------------------- stage 1

def test_stage1_events_on_a_hand_case():
    a = np.array([0.01, -0.02, 0.0, 0.03, -0.01])
    b = np.array([0.02, 0.01, -0.01, -0.02, 0.0])
    ev = attempt(L.events, a, b)
    assert set(ev) == KEYS, "keys must be exactly: " + ", ".join(sorted(KEYS))
    assert ev["A"].tolist() == [True, False, False, True, False], "'A' = a up (a return of exactly 0 is not up)"
    assert ev["A and B"].tolist() == [True, False, False, False, False]
    assert ev["neither"].tolist() == [False, False, True, False, True]


def test_stage1_set_identities(market):
    ev = attempt(L.events, market.spy, market.stock("AAPL"))
    A, B = ev["A"], ev["B"]
    assert all(np.asarray(v).dtype == bool and len(v) == len(A) for v in ev.values()), "every value is a boolean array, one per day"
    assert np.array_equal(ev["A or B"], ~ev["neither"]), "De Morgan: 'A or B' is the complement of 'neither'"
    assert not np.any(ev["A only"] & B), "'A only' days can't have B"
    assert np.array_equal(ev["A only"] | ev["A and B"], A), "'A only' and 'A and B' split A"
    assert np.array_equal(ev["not A"] ^ A, np.ones_like(A)), "A and 'not A' cover every day exactly once"


# ---------------------------------------------------------------- stage 2

def test_stage2_prob(rng):
    A, _ = masks(rng)
    assert attempt(L.prob, A) == pytest.approx(A.sum() / len(A))
    assert attempt(L.prob, np.zeros(10, bool)) == 0 and L.prob(np.ones(10, bool)) == 1


def test_stage2_atoms(rng, market):
    A, B = masks(rng)
    t = np.asarray(attempt(L.atoms, A, B))
    assert t.shape == (2, 2)
    assert t.sum() == pytest.approx(1), "the four atoms partition the sample: they sum to 1"
    assert t[0].sum() == pytest.approx(P(A)), "row 0 adds up to P(A)"
    assert t[:, 0].sum() == pytest.approx(P(B)), "column 0 adds up to P(B)"
    assert t[0, 0] == pytest.approx(P(A & B))
    # addition rule, on real data
    S, M = market.spy > 0, market.stock("MSFT") > 0
    u = L.atoms(S, M)
    assert 1 - u[1, 1] == pytest.approx(P(S) + P(M) - u[0, 0]), "P(A or B) = P(A) + P(B) - P(A and B)"


# ---------------------------------------------------------------- stage 3

def brute_has_winner(n, w, k):
    hits = [any(i < w for i in c) for c in itertools.combinations(range(n), k)]
    return sum(hits) / len(hits)


@pytest.mark.parametrize("n,w,k", [(6, 2, 3), (8, 3, 2), (10, 1, 4), (7, 4, 5), (9, 0, 3), (5, 3, 4)])
def test_stage3_matches_enumeration(n, w, k):
    assert attempt(L.p_basket_has_winner, n, w, k) == pytest.approx(brute_has_winner(n, w, k)), \
        "doesn't match listing every basket"


def test_stage3_large():
    assert attempt(L.p_basket_has_winner, 30, 12, 5) == pytest.approx(brute_has_winner(30, 12, 5))


# ---------------------------------------------------------------- stage 4

@pytest.mark.parametrize("n,k", [(5, 2), (7, 3), (6, 6), (8, 1), (6, 0)])
def test_stage4_counts_match_enumeration(n, k):
    assert attempt(L.podiums, n, k) == len(list(itertools.permutations(range(n), k))), \
        "podiums: doesn't match listing every ordered finish"
    assert attempt(L.baskets, n, k) == len(list(itertools.combinations(range(n), k))), \
        "baskets: doesn't match listing every unordered basket"


def test_stage4_exact_and_related():
    p, b = attempt(L.podiums, 30, 10), attempt(L.baskets, 30, 10)
    assert isinstance(p, int) and isinstance(b, int), "exact ints, not floats"
    assert p == 109027350432000 and b == 30045015
    assert p == b * 3628800, "every basket can be ordered k! ways"
    assert L.baskets(30, 7) == L.baskets(30, 23), "choosing who's in = choosing who's out"


# ---------------------------------------------------------------- stage 5

def test_stage5_cond_prob(rng, market):
    A, B = masks(rng)
    assert attempt(L.cond_prob, A, B) == pytest.approx((A & B).sum() / B.sum())
    S, X = market.spy > 0, market.stock("CVX") > 0
    assert L.cond_prob(S, X) * P(X) == pytest.approx(L.cond_prob(X, S) * P(S)), \
        "P(A|B)P(B) and P(B|A)P(A) are the same 'and'"


@pytest.mark.parametrize("n,w", [(10, 4), (30, 12), (5, 1), (6, 6)])
def test_stage5_two_picks(n, w):
    p1, p2, both = attempt(L.two_picks, n, w)
    pairs = list(itertools.permutations(range(n), 2))
    first = [c for c in pairs if c[0] < w]
    assert p1 == pytest.approx(len(first) / len(pairs))
    assert both == pytest.approx(sum(c[0] < w and c[1] < w for c in pairs) / len(pairs)), "doesn't match listing every ordered pair"
    if first:
        assert p2 == pytest.approx(sum(c[1] < w for c in first) / len(first))


# ---------------------------------------------------------------- stage 6

def test_stage6_regimes():
    vix = np.array([9.0, 15.0, 14.99, 25.0, 30.0, 20.0])
    r = attempt(L.regimes, vix, [15, 25])
    assert np.asarray(r).tolist() == [0, 1, 0, 2, 2, 1], "regime i = [cuts[i-1], cuts[i]); a level on a cut goes up"


def test_stage6_total_probability(market):
    reg = np.digitize(market.vix, [15, 25])     # reference regimes, so this grades total_probability alone
    up = market.spy > 0
    parts = [reg == i for i in range(3)]
    p_given = [CP(up, part) for part in parts]
    p_parts = [P(part) for part in parts]
    tot = attempt(L.total_probability, p_given, p_parts)
    assert tot == pytest.approx(P(up)), "weighting each regime's odds by its probability should recover P(up)"
    assert min(p_given) <= tot <= max(p_given), "a weighted average lies between the parts"
    assert abs(tot - np.mean(p_given)) > 1e-3, "should differ from the plain average when regimes are unequal"


# ---------------------------------------------------------------- stage 7
def test_stage7_bayes_small():
    assert attempt(L.bayes, 0.01, 0.9, 0.09) == pytest.approx(0.0917431, rel=1e-6), \
        "hand case: 1% base rate, 90% hit rate, 9% false-alarm rate"
    assert L.bayes(0.5, 0.8, 0.8) == pytest.approx(0.5), "a signal equally likely either way changes nothing"
    assert L.bayes(0.3, 1.0, 0.0) == pytest.approx(1.0)


def test_stage7_bayes_on_market(market):
    big_drop = np.r_[market.spy[1:] < -0.02, False]          # tomorrow SPY falls more than 2%
    vix_jump = np.r_[False, market.vix[1:] / market.vix[:-1] > 1.15]  # today VIX up more than 15%
    pe, ps_e, ps_n = P(big_drop), CP(vix_jump, big_drop), CP(vix_jump, ~big_drop)
    got = attempt(L.bayes, pe, ps_e, ps_n)
    assert got == pytest.approx(CP(big_drop, vix_jump)), "Bayes from the three rates must equal counting P(drop | jump) directly"


# ---------------------------------------------------------------- stage 8

def test_stage8_gap_properties(rng):
    A, B = masks(rng, n=200_000)
    g = attempt(L.independence_gap, A, B)
    assert abs(g) < 0.005, "independently drawn events: gap near 0"
    assert L.independence_gap(A, ~A) == pytest.approx(-P(A) * P(~A)), \
        "mutually exclusive events: P(A and B) = 0, so the gap is -P(A)P(B)"
    assert L.independence_gap(A, A) == pytest.approx(P(A) * (1 - P(A)))


def test_stage8_market_is_not_independent(market):
    a, m = market.stock("AAPL") > 0, market.stock("MSFT") > 0
    assert attempt(L.independence_gap, a, m) > 0.05, "two big tech stocks rise together more often than chance"
