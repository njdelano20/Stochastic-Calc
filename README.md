# Stochastic Processes: A Problem-Driven Textbook

A textbook built from Roman Paolucci's Free College Stochastic Processes course. One page per homework problem: each page teaches exactly the concepts that problem needs, then works a symbolic sample problem, then drills five distinct word problems.

## Rules of the textbook

- The homework problem itself never appears in a page. It stays in the weekly homework.
- Each page holds one symbolic sample problem (letters first, no real example) and five distinct word problems, each in a different setting.
- One LaTeX format for the whole book: `preamble.tex` is the single format. Every page uses it and nothing else.
- Answers live apart from the questions: `chapter-XX/page-YY-answers.tex`, input as an appendix.

## Layout

- `textbook.pdf` — the built book. Open this to read it; the `.tex` files are the source.
- `textbook.tex` — the main document. Compile it.
- `preamble.tex` — the format.
- `chapter-01/` — Chapter 1: Probability Foundations. `page-01-event-space.tex` is Page 1; `page-01-answers.tex` holds its answers.

## Compiling

Run `pdflatex textbook.tex` twice (for the table of contents). Or upload the repo to Overleaf.
