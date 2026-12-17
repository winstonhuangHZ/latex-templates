# Computing lab report

A short computing report with a numbered Python listing, a results table and a network download graph.

[Preview](preview.pdf) · [Edit report.tex](report.tex) · [Upstream snapshot](https://github.com/zappala/latex-report-template/tree/abb1dcaf1c371db0d6b4ab343801df746af49e00) · [Licence: GPL-2.0-only](LICENSE)

Replace Daniel Zappala’s sample byline and results. Keep the graph under graphs/ or update the image path. The Python 2 listing illustrates typography only. Compilation does not execute it.

From this folder, run the command twice for cross-references on a full TeX Live installation:

```sh
pdflatex -no-shell-escape -halt-on-error report.tex
```

Built twice with pdfLaTeX · 2 pages. The preview was compiled locally. The source files and licence are unchanged from `zappala/latex-report-template` at `abb1dcaf1c371db0d6b4ab343801df746af49e00`.

## Portable variant

[Edit report-portable.tex](report-portable.tex). This separate GPL-2.0
adaptation retains the upstream example and preamble structure, while selecting
Latin Modern text fonts through the appropriate interface for each engine.
Run either command twice from this folder:

```sh
pdflatex -no-shell-escape -halt-on-error report-portable.tex
xelatex  -no-shell-escape -halt-on-error report-portable.tex
```

Both builds produced two US Letter pages and matching extractable text.
The fonts used for mathematics may differ slightly. LuaLaTeX was not tested.
