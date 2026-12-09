"""Turn each chapterNN/<project>.py (percent format) into chapterNN/<project>.ipynb.

The .py file is the source of truth; the .ipynb is generated for Jupyter / Colab.
Usage:  uv run python tools/build_notebooks.py [--check]
"""

from __future__ import annotations

import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]

SETUP = """\
# Setup: local (after `uv sync`) or Google Colab.
try:
    import common
except ImportError:  # Colab: fetch the repo and install the helpers
    !git clone -q https://github.com/njdelano20/Stochastic-Calc.git
    %cd Stochastic-Calc/python
    %pip install -q -e .
    import common
%matplotlib inline"""


def sources() -> list[Path]:
    return sorted(p for p in ROOT.glob("chapter*/*.py") if p.name != "lab.py")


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


def render(src: Path) -> str:
    nb = nbformat.v4.new_notebook()
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    for i, (kind, body) in enumerate(parse(src.read_text(encoding="utf-8"))):
        make = nbformat.v4.new_markdown_cell if kind == "markdown" else nbformat.v4.new_code_cell
        nb.cells.append(make(body))
        if i == 0:
            nb.cells.append(nbformat.v4.new_code_cell(SETUP))
    for k, cell in enumerate(nb.cells):
        cell["id"] = f"{src.parent.name}-{k:03d}"
    return nbformat.writes(nb) + "\n"


def main(check: bool = False) -> int:
    stale = []
    for src in sources():
        target = src.with_suffix(".ipynb")
        text = render(src)
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != text:
                stale.append(str(target.relative_to(ROOT)))
        else:
            target.write_text(text, encoding="utf-8")
            print("built", target.relative_to(ROOT))
    if stale:
        print("out of date (run tools/build_notebooks.py):", ", ".join(stale))
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main(check="--check" in sys.argv))
