"""Shared test plumbing.

`lab(chapter)` loads chapterNN/lab.py (your work), or solutions/chNN.py when
STOCHCALC_SOLUTIONS=1. `attempt(fn, ...)` skips the test while fn still raises
NotImplementedError, so unwritten stages show as SKIPPED, not FAILED.
"""

from __future__ import annotations

import os

import numpy as np
import pytest

from common import ROOT, load_lab, load_market


def lab(chapter: int):
    if os.environ.get("STOCHCALC_SOLUTIONS") == "1" and not (ROOT / "solutions" / f"ch{chapter:02d}.py").exists():
        pytest.skip("no reference solutions here")
    return load_lab(chapter)


def attempt(fn, *args, **kwargs):
    try:
        return fn(*args, **kwargs)
    except NotImplementedError:
        pytest.skip(f"lab.{fn.__name__} not written yet")


@pytest.fixture(scope="session")
def market():
    return load_market()


@pytest.fixture
def rng():
    return np.random.default_rng(12345)
