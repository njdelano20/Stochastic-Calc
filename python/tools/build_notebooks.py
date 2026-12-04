"""Turn notebooks/src/*.py (percent format) into notebooks/*.ipynb.

The .py files are the source of truth: they diff cleanly in git and the test
suite runs them directly. The .ipynb files are generated for Jupyter / Colab.

    # %% [markdown]      starts a markdown cell (each line begins with "# ")
    # %%                 starts a code cell

Usage:  uv run python tools/build_notebooks.py [--check]
--check exits 1 if any .ipynb is missing or out of date (used by the tests).
"""

from __future__ import annotations

import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "notebooks" / "src"
OUT = ROOT / "notebooks"

COLAB_SETUP = """\
# Setup: works locally (uv sync) and on Google Colab.
try:
    import stochcalc
except ImportError:  # on Colab: install the companion library from GitHub
    %pip install -q "git+https://github.com/njdelano20/Stochastic-Calc.git#subdirectory=python"
    import stochcalc
%matplotlib inline"""


def parse(text: str) -> list[tuple[str, str]]:
    cells: list[tuple[str, list[str]]] = []
    for line in text.splitlines():
        if line.startswith("# %% [markdown]"):
            cells.append(("markdown", []))
        elif line.startswith("# %%"):
            cells.append(("code", []))
        elif cells:
            cells[-1][1].append(line)
    out = []
    for kind, lines in cells:
        if kind == "markdown":
            lines = [ln[2:] if ln.startswith("# ") else ln.lstrip("#") for ln in lines]
        body = "\n".join(lines).strip("\n")
        if body:
            out.append((kind, body))
    return out


def build(src: Path) -> nbformat.NotebookNode:
    nb = nbformat.v4.new_notebook()
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    cells = parse(src.read_text(encoding="utf-8"))
    nb.cells = []
    for i, (kind, body) in enumerate(cells):
        if kind == "markdown":
            nb.cells.append(nbformat.v4.new_markdown_cell(body))
        else:
            nb.cells.append(nbformat.v4.new_code_cell(body))
        if i == 0:  # right after the title cell
            nb.cells.append(nbformat.v4.new_code_cell(COLAB_SETUP))
    return nb


def render(src: Path) -> str:
    nb = build(src)
    for k, cell in enumerate(nb.cells):  # stable ids so rebuilds do not churn git
        cell["id"] = f"{src.stem[:3]}-{k:03d}"
    return nbformat.writes(nb) + "\n"


def main(check: bool = False) -> int:
    stale = []
    for src in sorted(SRC.glob("m*.py")):
        target = OUT / (src.stem + ".ipynb")
        text = render(src)
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != text:
                stale.append(target.name)
        else:
            target.write_text(text, encoding="utf-8")
            print("built", target.relative_to(ROOT))
    if stale:
        print("out of date (run tools/build_notebooks.py):", ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(check="--check" in sys.argv))
