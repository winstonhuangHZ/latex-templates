# AMS proceedings starter (amsproc)

A starter for American Mathematical Society conference proceedings volumes,
using the official `amsproc` document class from the `amscls` bundle.

## Files

- `main.tex` — the paper. Start here.
- `references.bib` — bibliography, cited from `main.tex`.

## The class is deliberately NOT included

`amsproc.cls` ships with every modern TeX distribution, so this download does
not bundle a copy. Shipping one would pin you to whatever version we packaged
rather than the version your own system already has.

If your distribution does not have it: https://ctan.org/pkg/amsproc

## Building

    pdflatex main
    bibtex   main
    pdflatex main
    pdflatex main

Three LaTeX passes: one to collect labels and citations, `bibtex` to build the
bibliography, then two more to resolve every reference. Fewer passes leave `??`
in the output.

## Theorem environments

AMS classes supply the styling but not the environments themselves — declare
the ones you need with `\newtheorem`, as `main.tex` does. Sharing a counter
(`\newtheorem{lemma}[theorem]{Lemma}`) numbers lemmas and theorems in a single
sequence, which is the AMS convention.

`\theoremstyle{definition}` switches to upright body text for definitions and
examples; the default `plain` style is italic and is what theorems use.

## Before you submit

Replace the placeholder authors, addresses and title, set a real
`\subjclass[2020]` from the Mathematics Subject Classification, and check the
AMS author handbook for your target series.

## Licence

`amscls` is licensed **LPPL-1.3c**, © American Mathematical Society. The class
is not redistributed here; see https://ctan.org/pkg/amsproc.

This starter document is a minimal example written for latextemplates.com and
carries no additional restrictions.
