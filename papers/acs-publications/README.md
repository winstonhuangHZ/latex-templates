# ACS Publications starter (achemso)

A starter for American Chemical Society journal submissions, using the
official `achemso` document class.

## Files

- `main.tex` — the paper. Start here.
- `references.bib` — bibliography, cited from `main.tex`.

## The class is deliberately NOT included

`achemso.cls` ships with every modern TeX distribution, so this download does
not bundle a copy. Shipping one would pin you to whatever version we packaged
rather than the version your own system already has.

If your distribution does not have it: https://ctan.org/pkg/achemso

## Building

    pdflatex main
    bibtex   main
    pdflatex main
    pdflatex main

Three LaTeX passes: one to collect labels and citations, `bibtex` to build the
bibliography, then two more to resolve every reference. Fewer passes leave
`??` in the output.

## Choosing your journal

The `journal=` class option selects your target ACS journal's six-letter CODEN
code (e.g. `jacsat` for JACS, `orlef7` for Organic Letters, `jpcafh` for
J. Phys. Chem. A) — this affects citation formatting and some layout defaults.
See `texdoc achemso` for the full list. `journal=achemso` is a safe generic
default if you do not yet know your target journal.

## Before you submit

Replace the placeholder authors, affiliations and title, and check ACS's
current author guidelines — requirements vary slightly by journal and can
change between years.

## Licence

`achemso` is licensed **LPPL-1.3c**, © Joseph Wright. The class is not
redistributed here; see https://ctan.org/pkg/achemso.

This starter document is a minimal example written for latextemplates.com and
carries no additional restrictions.
