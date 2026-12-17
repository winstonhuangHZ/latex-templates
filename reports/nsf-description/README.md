# Research.gov project description (unofficial sample)

A proposal layout with equations, numbered sections, footnotes, tables and references.

[Preview](preview.pdf) · [Edit nsf-sample-1.tex](nsf-sample-1.tex) · [Upstream snapshot](https://github.com/nsf-open/nsf-proposal-latex-samples/tree/5643c7403de95d5570f2a44e60d0d84bef1d12d9) · [Licence: AGPL-3.0-only](LICENSE)

A volunteer group of NSF programme officers prepared this example. It is not an official template. Check current solicitation and Research.gov requirements before submission. Upstream suggests pdfLaTeX; the preview uses XeLaTeX because the local pdfLaTeX installation lacked the tcrm1095 font.

From this folder, run the command twice for cross-references on a full TeX Live installation:

```sh
xelatex -no-shell-escape -halt-on-error nsf-sample-1.tex
```

Built twice with XeLaTeX · 4 pages. The preview was compiled locally. The source files and licence are unchanged from `nsf-open/nsf-proposal-latex-samples` at `5643c7403de95d5570f2a44e60d0d84bef1d12d9`.
