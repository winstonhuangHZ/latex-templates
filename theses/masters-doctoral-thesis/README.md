# Masters/Doctoral Thesis

A complete thesis framework on the standard LaTeX `book` class, set in
Palatino. It has every page a graduate thesis usually needs:

- title page with university, degree, author and supervisor
- declaration of authorship with signature lines
- quotation page
- abstract headed with the university, faculty and degree
- acknowledgements
- contents, list of figures, list of tables
- lists of abbreviations, physical constants and symbols
- dedication
- chapters (`Chapters/`), appendices (`Appendices/`) and a bibliography

Chapters open with "Chapter N" above a large title. Running heads carry the
chapter on left-hand pages and the section on right-hand pages.

**This is a substitute, not the original.** The template historically served
at this URL was Vel's Masters/Doctoral Thesis (based on Steve Gunn and Sunil
Patel's class), licensed CC-BY-NC-SA. That licence is non-commercial, so the
original cannot be redistributed here. This download is an original thesis
written for latextemplates.com with the same set of pages. It uses only the
stock `book` class and packages from TeX Live; no code from the original is
included.

## Files

- `main.tex` — thesis details (title, author, university, ...), layout and
  front matter. Start here.
- `Chapters/Chapter1.tex` — an example chapter with a table, a figure, an
  equation and citations.
- `Appendices/AppendixA.tex` — an example appendix.
- `references.bib` — the bibliography (BibTeX).

## Building

    pdflatex main
    bibtex   main
    pdflatex main
    pdflatex main

## Editing

Set the thesis details once with the `\newcommand` lines near the top of
`main.tex`. Add a chapter by copying `Chapters/Chapter1.tex` and adding an
`\include` line. All layout settings are in the "LAYOUT" block of `main.tex`.

## Licence

The `book` class and every package used ship with TeX Live under the LaTeX
Project Public License (LPPL) or similar free licences.

This starter document is an example written for latextemplates.com and
carries no additional restrictions.
