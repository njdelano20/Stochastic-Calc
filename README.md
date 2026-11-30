# Stochastic Processes: A Problem-Driven Textbook

A textbook built from Roman Paolucci's Free College Stochastic Processes course. One page per homework problem: each page teaches exactly the concepts that problem needs, then works a symbolic sample problem, then drills five distinct word problems.

## Rules of the textbook

- The homework problem itself never appears in a page. It stays in the weekly homework.
- Each page holds one symbolic sample problem (letters first, no real example) and five distinct word problems, each in a different setting.
- One LaTeX format for the whole book: `preamble.tex` is the single format. Every page uses it and nothing else.
- Answers live apart from the questions: `chapter-XX/page-YY-answers.tex`, input as an appendix.

## Layout

Every piece of the book is a PDF you can open and read. The `.tex` files are the source the PDFs are built from.

- `textbook.pdf` — the whole book.
- `preamble.pdf` — the format, rendered: packages, macros, environments, labels, links, and how to build.
- `chapter-01/page-01-event-space.pdf` — Page 1, the lesson: the event space, with the symbolic sample problem.
- `chapter-01/page-01-problems.pdf` — Page 1, the five word problems.
- `chapter-01/page-01-answers.pdf` — Page 1, the answers.
- `chapter-01/page-02-measure.pdf` — Page 2, the lesson: the measure (axioms, complement, addition, atoms, mutually exclusive).
- `chapter-01/page-02-measure-problems.pdf` — Page 2, the five word problems.
- `chapter-01/page-02-measure-answers.pdf` — Page 2, the answers.
- `chapter-01/page-03-counting.pdf` — Page 3, the lesson: counting outcomes (equally likely, multiplication, complement, cases).
- `chapter-01/page-03-counting-problems.pdf` — Page 3, the five word problems.
- `chapter-01/page-03-counting-answers.pdf` — Page 3, the answers.
- `chapter-01/page-04-ordered.pdf` — Page 4, the lesson: ordered versus unordered (permutations, combinations, swap test, subgroups).
- `chapter-01/page-04-ordered-problems.pdf` — Page 4, the five word problems.
- `chapter-01/page-04-ordered-answers.pdf` — Page 4, the answers.
- `textbook.tex` — the main document, which assembles the pieces into the book.
- `preamble.tex` — the format.
- `chapter-01/` — Chapter 1: Probability Foundations. Each page has a lesson file, a problems file, and an answers file.

## Finding things

- Every PDF is fully text-searchable: Ctrl+F (or Cmd+F) finds any word in it.
- The Index at the back of the book lists every concept with the page it is taught on; its page numbers are links.
- The PDF outline (bookmarks in your reader) lists every chapter and page; the table of contents links to them too.
- Inside the book, page mentions are links: the lesson links to the word problems, the word problems link to their answers in the appendix, and the answers link back to the lesson. In a standalone piece, those links point at the other piece's PDF instead.
- The repo itself is searchable: searching the repo for a term finds the page file that teaches it.

## Compiling

Run `./build_all.sh` — it builds the book and every component PDF. Or by hand: `pdflatex textbook.tex`, then `makeindex textbook`, then `pdflatex textbook.tex` twice more (table of contents, index, and links). Or upload the repo to Overleaf.
