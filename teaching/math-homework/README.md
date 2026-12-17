# Math Homework Class (homework)

A starter using Artem Mavrin's `homework` document class, designed for
mathematics problem sets with numbered problems and solutions.

## Files

- `main.tex` — the assignment. Start here.
- `homework.cls` — the document class, vendored (see below).

## The class is vendored — a real filename collision

Unlike most starters on this site, `homework.cls` **is** bundled here,
and that is deliberate. A completely different, unrelated CTAN package
(Jinwen Xu's `homework`, LPPL) ships under the *exact same filename* in
every modern TeX distribution. A bare `\documentclass{homework}` on a
stock system silently compiles against **that** class instead of this
one — confirmed by checking this pipeline's own compiler, which has the
CTAN version installed. Bundling this specific file is the only way to
guarantee which class actually runs.

If your own TeX installation has a conflicting `homework.cls`, keep this
one alongside `main.tex` (same directory) so kpathsea finds the local
copy first.

## Building

    pdflatex main

One pass — no bibliography, no cross-references.

## Usage

- `\name{}`, `\term{}`, `\course{}`, `\hwnum{}` — header metadata.
- `\begin{problem}...\end{problem}` then `\begin{solution}...\end{solution}`
  for each question.
- `\begin{parts}...\end{parts}` with `\part` for multi-part questions.
- Class option `qed` (used here) ends each solution with a QED tombstone;
  `boxes` wraps problems in boxes; `hidesolutions` omits solutions
  entirely (useful for producing a student-facing version).

## Licence

`homework.cls` is licensed **MIT**, © 2015 Artem Mavrin — see
`homework.cls`'s own header and
https://github.com/artemmavrin/latex-homework. No `ATTRIBUTION.txt` is
required by MIT, but credit is appreciated.

This starter document is a minimal example written for latextemplates.com
and carries no additional restrictions.
