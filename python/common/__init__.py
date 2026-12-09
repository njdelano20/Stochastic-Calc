"""Shared plumbing for the chapter projects: data, your lab file, stage guards."""

from __future__ import annotations

import contextlib
import csv
import importlib.util
import os
import traceback
from dataclasses import dataclass
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


@dataclass
class Market:
    """Daily data, 2015-01-02 .. 2025-12-31 (trading days only).

    dates    datetime64[D] array, one per day
    vix      VIX closing level that day
    spy      SPY daily total return (0.01 = +1%)
    tickers  the 30 Dow stocks, in column order
    R        their daily total returns, shape (days, 30)
    """

    dates: np.ndarray
    vix: np.ndarray
    spy: np.ndarray
    tickers: list[str]
    R: np.ndarray

    def stock(self, ticker: str) -> np.ndarray:
        return self.R[:, self.tickers.index(ticker)]

    def year(self, y: int) -> np.ndarray:
        """Boolean mask of the days in calendar year y."""
        return self.dates.astype("datetime64[Y]").astype(int) + 1970 == y


def load_market() -> Market:
    with open(ROOT / "data" / "market_daily.csv", newline="") as f:
        rows = list(csv.reader(f))
    head, body = rows[0], rows[1:]
    cols = list(zip(*body))
    return Market(
        dates=np.array(cols[0], dtype="datetime64[D]"),
        vix=np.array(cols[1], dtype=float),
        spy=np.array(cols[2], dtype=float),
        tickers=head[3:],
        R=np.array(cols[3:], dtype=float).T,
    )


def load_lab(chapter: int):
    """Your lab file, or the reference solutions when STOCHCALC_SOLUTIONS=1."""
    if os.environ.get("STOCHCALC_SOLUTIONS") == "1":
        path = ROOT / "solutions" / f"ch{chapter:02d}.py"
    else:
        path = ROOT / f"chapter{chapter:02d}" / "lab.py"
    spec = importlib.util.spec_from_file_location(f"lab{chapter:02d}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@contextlib.contextmanager
def stage(n: int, title: str, quiet: bool = False):
    """Run a notebook cell that needs your code; if a function isn't written yet, say which and move on.

    quiet=True prints nothing unless the stage is skipped (used by the odds sheet).
    """
    if not quiet:
        print(f"-- Stage {n}: {title}")
    try:
        yield
    except NotImplementedError as e:
        fn = traceback.extract_tb(e.__traceback__)[-1].name
        print(f"   (stage {n} skipped: lab.{fn} isn't written yet)")
