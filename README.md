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

## Finding things

- The PDF is fully text-searchable: Ctrl+F (or Cmd+F) finds any word in it.
- The Index at the back lists every concept with the page it is taught on; its page numbers are links.
- The PDF outline (bookmarks in your reader) lists every chapter and page; the table of contents links to them too.
- Inside the book, page mentions are links: the word problems link to their answers in the appendix, and the answers link back to the page.
- The repo itself is searchable: searching the repo for a term finds the page file that teaches it.

## Compiling

Run `pdflatex textbook.tex`, then `makeindex textbook`, then `pdflatex textbook.tex` twice more (table of contents, index, and links). Or upload the repo to Overleaf.
