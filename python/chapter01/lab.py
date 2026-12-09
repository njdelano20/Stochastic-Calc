"""Chapter 1 lab: Market Odds.

Write each function; numpy and the standard library only.
Grade:   uv run pytest tests/test_ch01.py -v      (one stage: add  -k stage3)
Event arguments are boolean numpy arrays over the same days. "Up" means return > 0.
"""

import numpy as np
import math

# Stage 1: The Event Space -------------------------------------------------

def events(a, b):
    """a, b: daily returns of two assets. Return a dict of boolean arrays with keys
    'A', 'B', 'A and B', 'A or B', 'not A', 'A only', 'neither'  (A = a up, B = b up)."""
    A = a > 0
    B = b > 0
    return {
        'A': A,
        'B': B,
        'A and B': (A & B),
        'A or B': (A | B),
        'not A': ~A,
        'A only': (A & ~B),
        'neither': (~A & ~B) 
    }

    


# Stage 2: The Measure -----------------------------------------------------

def prob(A):
    """P(A)."""
    return A.mean()


def atoms(A, B):
    """2x2 array: [[P(A and B), P(A and not B)], [P(not A and B), P(not A and not B)]]."""
    return np.array([[(A&B).mean(), (A & ~B).mean()], [(~A & B).mean(), (~A & ~B).mean()]])
    


# Stage 3: Counting Outcomes -----------------------------------------------

def p_basket_has_winner(n, w, k):
    """k of n stocks picked at random, no repeats; w of the n are winners.
    P(the basket holds at least one winner)."""
    return 1 - (math.comb((n-w), k)/math.comb(n, k))

# Stage 4: Ordered versus Unordered -----------------------------------------

def podiums(n, k):
    """Number of possible 1st..kth-place finishes among n stocks. Exact int."""
    return math.perm(n, k)


def baskets(n, k):
    """Number of possible k-stock baskets from n stocks. Exact int."""
    return math.comb(n, k)


# Stage 5: Sequential Sampling ---------------------------------------------

def cond_prob(A, B):
    """P(A | B)."""
    return ((A & B).mean()/(B.mean()))


def two_picks(n, w):
    """Two stocks picked one after the other, no repeats, from n with w winners.
    Return (P(1st is a winner), P(2nd is a winner | 1st was), P(both are winners))."""
    return (w/n, (w-1)/(n-1), math.comb(w, 2)/math.comb(n, 2))


# Stage 6: Partitions and Total Probability ---------------------------------

def regimes(vix, cuts):
    """VIX levels and increasing cut points. Int array: each day's regime 0..len(cuts),
    regime i = [cuts[i-1], cuts[i]) (a level equal to a cut is in the higher regime)."""
    return np.digitize(vix, cuts)


def total_probability(p_given, p_parts):
    """p_given[i] = P(A | part i), p_parts[i] = P(part i). Return P(A)."""
    return (np.asarray(p_given) * np.asarray(p_parts)).sum()


# Stage 7: Bayes' Rule -----------------------------------------------------

def bayes(prior, p_signal_if_event, p_signal_if_not):
    """P(event | signal)."""
    return(prior*p_signal_if_event/(prior*p_signal_if_event + p_signal_if_not*(1-prior)))


# Stage 8: Independence and Mutual Exclusivity ------------------------------

def independence_gap(A, B):
    """P(A and B) - P(A) P(B)."""
    return (A&B).mean() - A.mean()*B.mean()
