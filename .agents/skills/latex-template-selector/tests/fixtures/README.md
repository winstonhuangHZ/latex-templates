# LaTeX audit fixtures

Both samples are synthetic and intentionally use the standard article class and hyperref.
Only the fixture sources and manifests are included. In a disposable working
copy, enter the chosen subdirectory and run this command twice to create the
final-pass log, auxiliary file and PDF:

    pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex

- clean: calls out fig:signal and places Figure 1 on page 1 beside the callout.
  Its final compile log should contain no overfull or cross-reference warnings.
- drift: calls out fig:remote on page 1, but the valid label resolves to page 2
  because its float can land only on a float page. Page 1 also has a deliberate
  301.95 pt overfull horizontal box, so the trailer is outside the rendered page.

The fixtures are for regression testing, not templates. For a freshness test,
modify a TeX file in a disposable copy without rebuilding. The historical log
and PDF in that copy no longer represent the source.

From the skill directory, run the full audition with either fixture name:

    fixture=/path/to/disposable/copy/drift
    python scripts/audit_latex.py --pdf "$fixture/main.pdf" --log "$fixture/main.log" --aux "$fixture/main.aux" --manifest "$fixture/manifest.json" --expect-engine pdflatex --strict

Clean yields exit 0, no findings and zero drift. Drift yields exit 1,
two layout errors (log overfull hbox and painted text crossing the visible
page), and one review item for a figure placed one page after its callout.
For the timestamp heuristic specifically, make the PDF in a disposable copy
more than ten seconds older than its log; an edit to the source alone is not
detected by this heuristic.
