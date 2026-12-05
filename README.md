# Digital Communication: From First Principles to 6G
## Volume 2 — Mathematics and Physics for Communication Engineers

One Overleaf/LaTeX project. It starts from fractions and percentages and assumes no
engineering mathematics. This repository holds the volume currently being built.
Volume 1 is preserved on branch `volume1` and tag `vol1-complete`.

**Status:** Volume 2: Chapters 1–15 drafted (of 26); Batches 1–3 (Chapters 1–15) complete. See [`docs/Outline.md`](docs/Outline.md).

## Build

- **Overleaf:** import this repository. The main document is `main.tex`
  (compiler: pdfLaTeX). `latexmkrc` is picked up automatically.
- **Locally:** `make` (or `latexmk -pdf main.tex`). `make clean` removes
  auxiliary files; `make release` copies the PDF to `releases/`.

## Layout

```
main.tex                 master file (title page, front matter, chapters, references)
preamble.tex             packages, typography, teaching boxes, notation macros
frontmatter/             titlepage.tex, preface.tex, notation.tex (notation register)
chapters/chapters.tex    the chapter list: one \input line per chapter
chapters/chNN.tex        one file per chapter
code/                    Python labs used by the chapters
figures/                 images (diagrams are drawn in TikZ/pgfplots inside the chapters)
appendices/              appendices
references/references.bib   BibTeX database
templates/chapter_template.tex   skeleton for a new chapter
tools/new_chapter.py     creates a chapter from the template
docs/                    Outline.md (chapter status) and Writing_Standards.md
releases/                published PDFs (the only place PDFs are tracked)
```

## Writing a new chapter

```
python3 tools/new_chapter.py 4
```

Creates `chapters/ch04.tex` from the template (title taken from
`docs/Outline.md`), switches on its `\input` line in `chapters/chapters.tex`, and
marks it as Draft. Without the script: copy `templates/chapter_template.tex` to
`chapters/chNN.tex` and add `\input{chapters/chNN}` to `chapters/chapters.tex`.
Follow [`docs/Writing_Standards.md`](docs/Writing_Standards.md).

## Settings

- Author name, draft number and date: top of `preamble.tex`
  (`\dcauthor`, `\dcdraft`, `\dcdate`).
- Volume title and subtitle: top of `main.tex`.

## Teaching boxes

`learningobjectives`, `prerequisites`, `intuition`, `chemlens`, `keyidea`,
`keyresult`, `sanitycheck`, `workedexample[title]`, `commonmistake`,
`techstatus`, `chaptertakeaway`; exercises with `\exercise[type]`.
Units use `siunitx`, for example `\SI{1.544}{\mega\bit\per\second}`.
British spelling is used throughout.
