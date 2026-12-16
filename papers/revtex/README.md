# REVTeX · APS and AIP

Physics articles with structured affiliations, equations and journal-specific layouts.

[Open the source](upstream/sample/aps/apstemplate.tex) · [Publisher sample](upstream/sample/aps/apssamp.pdf) · [CTAN](https://ctan.org/pkg/revtex)

## Build

Use a working copy and a full TeX Live installation. Start in this directory.

```sh
cd upstream/sample/aps
pdflatex -no-shell-escape apstemplate.tex
pdflatex -no-shell-escape apstemplate.tex
pdflatex -no-shell-escape apstemplate.tex
```

**Check:** Built APS starter (1 page) and AIP starter (2 pages). Shell escape was disabled.

Install the TeX Live `revtex` package for the class and bibliography styles. The preview shows the filled APS example, not the blank starter tested here. Replace the bibliography placeholder with your database name before adding a BibTeX pass. For AIP use [aiptemplate.tex](upstream/sample/aip/aiptemplate.tex). The sample directory also covers AAPM and the Society of Rheology.

## Source and licence

- American Physical Society. Version 4.2f. [Licence text](LICENSE.txt): LPPL 1.3c or later. See individual upstream headers for credits and terms.
- [Original CTAN archive](https://mirrors.mit.edu/CTAN/macros/latex/contrib/revtex.zip) · SHA-256: `5a5ebc9831ae219b2bcf2f8b408dc07a55a9e244af1317f1f25ca187daa40d82`
- The complete package is in `upstream/`, with only the enclosing directory renamed. [Checksums](SHA256SUMS) cover all 49 upstream files. To verify before editing, run `shasum -a 256 -c SHA256SUMS` from this directory.
- [LaTeX Project licence source](https://www.latex-project.org/lppl/lppl-1-3c.txt)
