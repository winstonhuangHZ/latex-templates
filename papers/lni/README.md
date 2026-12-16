# GI · Lecture Notes in Informatics

A compact German or English computer science proceedings starter for GI, not Springer LNCS.

[Open the source](upstream/lni-author-template.tex) · [Locally compiled preview](preview.pdf) · [CTAN](https://ctan.org/pkg/lni)

## Build

Use a working copy and a full TeX Live installation. Start in this directory.

```sh
cd upstream
pdflatex -no-shell-escape lni-author-template.tex
pdflatex -no-shell-escape lni-author-template.tex
pdflatex -no-shell-escape lni-author-template.tex
```

**Check:** Built 1 page. Shell escape was disabled.

Install `lni`, German language support, `biblatex-lni`, MnSymbol and Times-compatible fonts. For English, change the first active class declaration to `\documentclass[english]{lni}`. Add a Biber pass after the first pdfLaTeX run if using a bibliography.

## Source and licence

- © 2016–2025 Gesellschaft für Informatik e.V.. Version 2.0. [Licence text](LICENSE.txt): LPPL 1.3c or later. See individual upstream headers for credits and terms.
- [Original CTAN archive](https://mirrors.mit.edu/CTAN/macros/latex/contrib/lni.zip) · SHA-256: `343040a08315679c8d7af2ab58d7b944372bfc44a1ad728c472fee1351cab019`
- The complete package is in `upstream/`, with only the enclosing directory renamed. [Checksums](SHA256SUMS) cover all 10 upstream files. To verify before editing, run `shasum -a 256 -c SHA256SUMS` from this directory.
- [LaTeX Project licence source](https://www.latex-project.org/lppl/lppl-1-3c.txt)
