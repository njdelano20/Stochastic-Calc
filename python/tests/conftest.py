"""Shared test plumbing.

Exercises: tests import the module under test through `exercise(name)`. By
default that is exercises/<name>.py, Nick's work; a function that still raises
NotImplementedError is SKIPPED, not failed, so the suite stays green while
he works through the course.

Set STOCHCALC_SOLUTIONS=1 to run the same tests against the reference
solutions in solutions/ (kept off GitHub, like the quiz answers).
"""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(folder: str, name: str):
    path = ROOT / folder / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"{folder}_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def exercise(name: str):
    folder = "solutions" if os.environ.get("STOCHCALC_SOLUTIONS") == "1" else "exercises"
    if folder == "solutions" and not (ROOT / folder / f"{name}.py").exists():
        pytest.skip(f"no reference solution for {name}")
    return _load(folder, name)


def attempt(fn, *args, **kwargs):
    """Call an exercise function; skip the test if it is not written yet."""
    try:
        return fn(*args, **kwargs)
    except NotImplementedError:
        pytest.skip(f"{fn.__module__}.{fn.__name__} not attempted yet")


@pytest.fixture
def rng():
    return np.random.default_rng(12345)
