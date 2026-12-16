# LaTeX format audition

This is a release gate, not automatic approval. Separate **hard errors** from **review items**; retain both in the report.

## Build and audit

Build the trusted working copy with the intended engine and bibliography backend. For example, with `latexmk` (do not use project rc files until reviewed):

```sh
latexmk -norc -pdf -pdflatex='pdflatex -no-shell-escape %O %S' -outdir=build/pdftex main.tex
latexmk -norc -xelatex -xelatex='xelatex -no-shell-escape %O %S' -outdir=build/xetex main.tex
```

Run only the engines the user needs. Ensure reruns converge, and use separate build directories. Capture the final PDF, log, aux and any BibTeX/Biber logs from the same build. The auditor does not compile or execute document code. It requires Python 3 and [PyMuPDF](https://pymupdf.readthedocs.io/en/latest/installation.html).

```sh
python3 scripts/audit_latex.py \
  --pdf build/pdftex/main.pdf --log build/pdftex/main.log \
  --aux build/pdftex/main.aux --manifest layout.json --expect-engine pdflatex \
  --render-dir review/pdftex --json review/pdftex/report.json
```

Add `--bib-log path/to/main.blg` if present. For a second engine, audit its own artifacts and add `--compare review/pdftex/report.json` to surface repagination. By default, errors fail and review items do not; `--strict` fails on either. Never change global tolerance solely to make a failing report green.

## Declare layout-sensitive locations

Use labels immediately by the **first in-text callout**, and put each float label after its caption. Use `hyperref` if allowed so PDF named destinations resolve true physical pages across Roman front matter, appendices, or restarted page numbers. Use a heading label immediately after its heading:

```latex
The response curve is shown in Figure~\ref{fig:response}.\phantomsection\label{at:response}
\begin{figure}[tbp]
  \centering
  \includegraphics[width=.9\linewidth]{response}
  \caption{Response curve.}\label{fig:response}
\end{figure}
\section{Alternative model}\label{sec:alternative}
```

Example `layout.json`:

```json
{
  "floats": [
    {"label": "fig:response", "callout": "at:response", "caption_contains": "Response curve", "max_lag_pages": 1, "allow_before": false},
    {"label": "tab:estimates", "callout": "at:estimates", "caption_contains": "Parameter estimates"}
  ],
  "headings": [
    {"label": "sec:alternative", "text": "Alternative model", "min_body_lines": 2}
  ],
  "expected_page_size_pt": [595.3, 841.9],
  "required_font_patterns": ["LatinModern|LMRoman"],
  "intentional_blank_pages": [2],
  "layout_exception_pages": [1, 2]
}
```

Optional `expected_content_x_pt` is the visible left/right bounds in **unrotated PDF points**, not an automatic estimate of a column. Use it only when a common measure is expected; mirrored pages and landscape figures may need exceptions. Page numbers in the report and exceptions are **physical, one-based**. Font patterns test for a matching PDF font resource, not consistent font use in every paragraph. An absent manifest or unresolved page mapping is reported; the tool does not infer first callouts from a PDF.

## Interpret and look

- **Errors:** compilation failure, undefined citations/references, missing glyphs, lost floats, materially overfull boxes, text crossing the visible page, mismatched output page count, missing declared labels, unresolved rerun requests.
- **Review:** high-badness underfull boxes, smaller overflow, large blank bands, sparse or blank pages, apparent stranded headings, floated items arriving too early/late, missing caption text, image/page-size differences, substitutions, suspicious old PDF timestamps, or pagination changes between engines. Some are intentional.
- Open the output PNGs, then any affected pages not sampled. Add `--render-all` when an every-page review is practical or required. Inspect cover/title, chapter breaks, running heads, first/last body page, densest table, largest figure, and bibliography. Check headings keep with text, captions stay attached and readable, wide material respects the intended column, equations and CJK are legible, style feels consistent, and links reach the right place.
- Strong figure/table checks combine the final TeX log, explicit labels, and inspected renders. Vector art, complex tables, clip masks, intentional bleed and semantic reading order cannot be inferred reliably from bounding boxes alone.
- Fingerprints refer to the audited PDF/log, not proof they were rebuilt from the latest source. Build immediately before auditing, and keep reports alongside their build artifacts. A quiet log is not a visual judgement.
