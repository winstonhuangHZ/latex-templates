# Quantum · Research article

A quantum science paper with figures, equations and appendices.

[Open the source](upstream/quantum-template.tex) · [Publisher sample](upstream/quantum-template.pdf) · [CTAN](https://ctan.org/pkg/quantumarticle)

## Build

Use a working copy and a full TeX Live installation. Start in this directory.

```sh
cd upstream
pdflatex -no-shell-escape quantum-template.tex
pdflatex -no-shell-escape quantum-template.tex
pdflatex -no-shell-escape quantum-template.tex
```

**Check:** Built 5 pages. Shell escape was disabled.

Use the bundled class alongside REVTeX’s ltxgrid, TikZ and Latin Modern. Replace the example author and publication metadata. [Quantum Views](upstream/quantumview-template.tex) is a separate editorial format.

## Source and licence

- © 2017–2022 Verein zur Förderung des Open Access Publizierens in den Quantenwissenschaften. Version 6.1. [Licence text](LICENSE.txt): LPPL 1.3c or later. See individual upstream headers for credits and terms.
- [Original CTAN archive](https://mirrors.mit.edu/CTAN/macros/latex/contrib/quantumarticle.zip) · SHA-256: `c054736a755cfa7fb06a230fbe0204035f8ea02007a61530a41af9e7ee8de7a6`
- The complete package is in `upstream/`, with only the enclosing directory renamed. [Checksums](SHA256SUMS) cover all 15 upstream files. To verify before editing, run `shasum -a 256 -c SHA256SUMS` from this directory.
- [LaTeX Project licence source](https://www.latex-project.org/lppl/lppl-1-3c.txt)
