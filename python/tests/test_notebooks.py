"""Each chapter notebook runs top to bottom: fully (reference solutions) and with blank stubs (all stages skip)."""

import os
import runpy
import subprocess
import sys

import pytest

from common import ROOT

sys.path.insert(0, str(ROOT / "tools"))
import build_notebooks  # noqa: E402

SOURCES = build_notebooks.sources()


@pytest.mark.parametrize("mode", ["stubs", "solutions"])
@pytest.mark.parametrize("src", SOURCES, ids=[s.parent.name for s in SOURCES])
def test_notebook_runs(src, mode, monkeypatch, tmp_path, capsys):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    chapter = int(src.parent.name[-2:])
    if mode == "solutions" and not (ROOT / "solutions" / f"ch{chapter:02d}.py").exists():
        pytest.skip("no reference solutions here")
    if mode == "stubs" and "raise NotImplementedError" not in (src.parent / "lab.py").read_text(encoding="utf-8"):
        pytest.skip("lab.py is already worked; stub-mode check only applies to fresh stubs")
    monkeypatch.setenv("STOCHCALC_SOLUTIONS", "1" if mode == "solutions" else "0")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(plt, "show", lambda *a, **k: plt.close("all"))
    runpy.run_path(str(src), run_name="__main__")
    out = capsys.readouterr().out
    if mode == "solutions":
        assert "skipped" not in out, "with reference solutions no stage should skip"


def test_ipynb_in_sync():
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "build_notebooks.py"), "--check"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
