# One-page academic CV

A single-file, one-page academic CV with manual citations, research interests, education and projects.

- [Pinned upstream source](https://github.com/fluxmx/CV-Academic-Template/tree/ee30a181ad3fe6009a6e5851ef9cf27a3b6b2bf8) · [entry file](cv-template.tex) · [PDF preview](preview.pdf)
- Licence: MIT. Keep the accompanying notice with any redistributed source.
- Build check: Upstream preview · 1 page; local build requires Times New Roman. Original [output/pdf/cv-template.pdf](https://github.com/fluxmx/CV-Academic-Template/blob/ee30a181ad3fe6009a6e5851ef9cf27a3b6b2bf8/output/pdf/cv-template.pdf) from the pinned upstream commit, copied as preview.pdf.

## Build a working copy

Run from this directory with the required packages installed:

```sh
xelatex -no-shell-escape cv-template.tex
xelatex -no-shell-escape cv-template.tex
```

Requires Times New Roman (regular, italic, bold and bold italic), Latin Modern Mono, fontspec, titlesec, geometry and enumitem. No proprietary fonts are bundled. All sample names, publications and accomplishments are fictional.

The template files are unchanged copies from the pinned revision. The upstream repository’s build scripts and CI configuration are not required.

## Portable version

[cv-portable.tex](cv-portable.tex) was smoke-built with both pdfLaTeX and XeLaTeX (1 A4 page each, shell escape disabled). Uses Latin Modern instead of Times New Roman; requires no system-installed or proprietary fonts. This preserves the one-page structure, but font metrics and visual details can vary. The original above is unchanged.

[Portable PDF preview](portable-preview.pdf) (XeLaTeX).

Choose either engine and run it twice:

```sh
latexmk -pdf -no-shell-escape cv-portable.tex
# OR
latexmk -xelatex -no-shell-escape cv-portable.tex
```

Without latexmk, run `pdflatex -no-shell-escape cv-portable.tex` or `xelatex -no-shell-escape cv-portable.tex` twice.
