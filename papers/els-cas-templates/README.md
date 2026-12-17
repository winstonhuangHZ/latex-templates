# Elsevier CAS · Single and double column

Elsevier’s CAS article layouts with graphical abstracts, author details and highlights. Separate from elsarticle.

[Open the source](upstream/cas-sc-sample.tex) · [Publisher sample](upstream/cas-sc-sample.pdf) · [CTAN](https://ctan.org/pkg/els-cas-templates)

## Build

Use a working copy and a full TeX Live installation. Start in this directory.

```sh
cd upstream
pdflatex -no-shell-escape cas-sc-sample.tex
bibtex cas-sc-sample
pdflatex -no-shell-escape cas-sc-sample.tex
pdflatex -no-shell-escape cas-sc-sample.tex
```

**Check:** Built single-column (7 pages) and double-column (6 pages) samples with BibTeX. Shell escape was disabled.

For [double column](upstream/cas-dc-sample.tex), substitute `cas-dc-sample` in all commands. Start a fresh paper with [cas-sc-template.tex](upstream/cas-sc-template.tex) or [cas-dc-template.tex](upstream/cas-dc-template.tex). The samples produced non-fatal PDF string and anchor warnings. The sample headers permit LPPL 1.2 or later; the starter headers specify 1.3c or later.

## Source and licence

- © 2019–2024 Elsevier Ltd. Version 2.4. [Licence text](LICENSE.txt): LPPL 1.3c. See individual upstream headers for credits and terms.
- [Original CTAN archive](https://mirrors.mit.edu/CTAN/macros/latex/contrib/els-cas-templates.zip) · SHA-256: `36d97da01c6bbd134f315bff6c3de553735e2550444a6ddd4f869ddc67a20757`
- The complete package is in `upstream/`, with only the enclosing directory renamed. [Checksums](SHA256SUMS) cover all 30 upstream files. To verify before editing, run `shasum -a 256 -c SHA256SUMS` from this directory.
- [LaTeX Project licence source](https://www.latex-project.org/lppl/lppl-1-3c.txt)
