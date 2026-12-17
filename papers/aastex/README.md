# AASTeX 7.0.1

The American Astronomical Society’s official journal template for the Astronomical Journal, Astrophysical Journal, ApJ Letters, ApJ Supplement Series, Planetary Science Journal and Research Notes of the AAS.

- [AAS downloads](https://journals.aas.org/aastex-package-for-manuscript-preparation/) · [AAS author guide](https://journals.aas.org/aastexguide/) · [Upstream v7.0.1](https://github.com/AASJournals/AASTeX7/releases/tag/v7.0.1)
- [Sample source](upstream/sample/sample701.tex) · [Publisher PDF preview](upstream/sample/sample701.pdf) (8 pages) · [Upstream licence](upstream/LICENSE)
- Version: **7.0.1**, pinned [commit a22d7494854b](https://github.com/AASJournals/AASTeX7/tree/a22d7494854b19aa1141fa9d35a896e7e1f5a6a8); source archive SHA-256: `d72bb30ee87bdbeec1d2c3e19a172625252793d8971a9e63b0f40adba4fd0b97`.
- Verification: the archive passed its checksum and file-path checks; every copied file is byte-identical to the pinned source. The publisher’s sample PDF opens and has 8 pages. This copy was not compiled locally.

The document class, bibliography style, notes and complete sample bundle are in `upstream/`; GitHub issue templates and Git-specific metadata are not needed and are omitted. Keep the accompanying notice with redistributed files (LaTeX Project Public License, version 1.3c or later for the class).

## Build a working copy

With a standard TeX Live installation, run from `upstream/sample/` using pdfLaTeX and BibTeX. The two environment variables also look in the parent folder for the class and bibliography style:

```sh
export TEXINPUTS=".:..:"
export BSTINPUTS=".:..:"
pdflatex -no-shell-escape sample701.tex
bibtex sample701
pdflatex -no-shell-escape sample701.tex
pdflatex -no-shell-escape sample701.tex
```

Replace the example material with your work. Confirm the journal’s required class version, review settings and final-file requirements on the current AAS website.
