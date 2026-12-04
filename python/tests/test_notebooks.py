"""Run every notebook source top to bottom: each `assert` in it is a test.

A notebook passes only if every derivation it checks numerically holds.
Also checks that the generated .ipynb files are in step with their sources.
"""

from __future__ import annotations

import ast
import os
import runpy
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SOURCES = sorted((ROOT / "notebooks" / "src").glob("m*.py"))


def count_asserts(path: Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(isinstance(node, ast.Assert) for node in ast.walk(tree))


@pytest.mark.parametrize("src", SOURCES, ids=[s.stem for s in SOURCES])
def test_notebook_runs(src: Path, monkeypatch, tmp_path):
    os.environ.setdefault("MPLBACKEND", "Agg")
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(plt, "show", lambda *a, **k: plt.close("all"))
    assert count_asserts(src) >= 15, f"{src.name}: every module verifies at least 15 claims"
    runpy.run_path(str(src), run_name="__main__")
    plt.close("all")


def test_ipynb_in_sync():
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "build_notebooks.py"), "--check"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_assert_total(capsys):
    total = sum(count_asserts(s) for s in SOURCES)
    with capsys.disabled():
        print(f"\n  {len(SOURCES)} notebooks, {total} assert statements")
    assert total > 0
