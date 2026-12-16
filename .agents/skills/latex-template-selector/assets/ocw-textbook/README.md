# Proof-first textbook starter

Use for a technical textbook or a set of lectures you are turning into a book.
The KOMA-Script `scrbook` class supplies the page design and numbering. This
example uses restrained serif typography, a contents page, two chapter files,
chapter-numbered statements and equations, worked examples, a table and
end-of-chapter exercises.

## Start a book

1. Copy this entire directory to a working folder. Edit the title and author
   in `main.tex`; replace the two examples in `chapters/`.
2. Use the existing `definition`, `theorem`, `example` and `exercise`
   environments. Give every statement you refer to a stable label.
3. Set `\showsolutionstrue` in the preamble if you want to generate an
   instructor edition with the optional solution text.

From the copied directory, run either command twice for contents and references:

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
xelatex  -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
```

Choose one engine; do not run both against the same auxiliary files. A full
TeX Live or MiKTeX distribution should have KOMA-Script, AMS packages and
`booktabs`. The starter uses Latin Modern with pdfLaTeX when installed and no
custom local fonts with XeLaTeX.

Verified: the example builds to four pages with pdfLaTeX and XeLaTeX,
with shell escape disabled.

## Layout references

- Casey Rodriguez, [MIT OCW 18.100A complete Real Analysis lecture notes](https://ocw.mit.edu/courses/18-100a-real-analysis-fall-2020/resources/mit18_100af20_lec_full2/): proof-first sequence of statements, explanations and worked cases.
- Ankur Moitra and Peter Shor, [MIT OCW 18.200 writing resources](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/pages/writing-resources/): explicit mathematical reasoning and clearly separated exercises.

This is an unofficial starter with independently written examples. No OCW
course files, lecture text, exercises or institutional branding are included.
