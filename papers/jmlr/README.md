# Proceedings of Machine Learning Research

A machine learning proceedings example with algorithms, tables and figures. Not for submissions to the Journal of Machine Learning Research.

[Open the source](upstream/pmlr-sample.tex) · [Publisher sample](upstream/pmlr-sample.pdf) · [CTAN](https://ctan.org/pkg/jmlr)

## Build

Use a working copy and a full TeX Live installation. Start in this directory.

```sh
cd upstream
cp pmlr-sample.bib jmlr-sample.bib
pdflatex -no-shell-escape pmlr-sample.tex
bibtex pmlr-sample
pdflatex -no-shell-escape pmlr-sample.tex
pdflatex -no-shell-escape pmlr-sample.tex
```

**Check:** Built 11 pages with BibTeX and a bibliography filename alias. Shell escape was disabled.

Use the TeX Live `jmlr` class or generate it with `latex -no-shell-escape jmlr.ins` in the working directory. The sample asks for `jmlr-sample.bib` but ships `pmlr-sample.bib`. The copy command above supplies that alias without editing the original. Recent siunitx versions may warn about a legacy option.

## Source and licence

- © 2006–2022 Nicola Talbot. Version 1.30. [Licence text](LICENSE.txt): LPPL 1.3 or later. See individual upstream headers for credits and terms.
- [Original CTAN archive](https://mirrors.mit.edu/CTAN/macros/latex/contrib/jmlr.zip) · SHA-256: `1d9de012981cf7ca2f5e6458bf6eda293e57a21c87cdbf511caa042d22a3aa0f`
- The complete package is in `upstream/`, with only the enclosing directory renamed. [Checksums](SHA256SUMS) cover all 9 upstream files. To verify before editing, run `shasum -a 256 -c SHA256SUMS` from this directory.
- [LaTeX Project licence source](https://www.latex-project.org/lppl/lppl-1-3.txt)
