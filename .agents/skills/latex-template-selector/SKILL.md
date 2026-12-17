---
name: latex-template-selector
description: Select, adapt, recreate, build, or audit LaTeX templates for papers, books, theses, slides, reports, handouts, and problem sets. Use for journal submission formats, layout matching from a reference PDF, or LaTeX problems involving floats, page breaks, overflow, citations, typography, or engine compatibility. Not for general PDF editing or prose review without a LaTeX layout task.
---

# LaTeX template selector

Start with the desired result and any supplied class, sample, or venue. Do not switch a working template just to fix a layout problem.

## Choose a route

| Request | Start here |
| --- | --- |
| Submit to a named journal or publisher | [Journal routes](references/journal-index.json). Verify the exact venue, article type, and submission stage against current official instructions. Author guidance is not a template; shared publisher classes are not necessarily required by every journal. |
| Pick a template without a mandated class | [Template catalogue](references/template-index.json), or use the quick-start search below. Check format, intended use, engine, and build evidence before choosing. |
| Make a textbook, lecture handout, or problem set | [Teaching starters](references/teaching-template-index.json). The three bundled sources have original sample content; the OCW links are layout references. |
| Match a sample without editable source | [Reconstruction guide](references/reconstruct.md). Use an established class, recreate the layout with original content, and label the result as a recreation. |
| Fix or check an existing document | Keep the existing class. Start with the [format audition](references/audition.md); skip template search unless a class change is needed. |

## Quick start

Run from the skill directory. For a build audit, replace the example input paths with the final artifacts from the same build.

```sh
python3 scripts/find_template.py --journal "PNAS Nexus"
python3 scripts/find_template.py "conference slides" --engine pdflatex --engine xelatex --verified-only
python3 scripts/find_template.py --ocw "numbered problem set" --kind source
python3 scripts/audit_latex.py --pdf build/main.pdf --log build/main.log --aux build/main.aux --manifest layout.json --render-dir review --json review/audit.json
```

Search works offline with Python 3. The auditor also needs PyMuPDF; compiling needs the appropriate TeX engine, packages, fonts, and bibliography tools. If a dependency or authorised template checkout is missing, report what could not be verified. Do not present a preview or a catalogue match as a successful build.

## Build, audit, and deliver

1. **Prepare a working copy.** Preserve required classes, notices, figures and bibliography. Inspect upstream scripts and configuration before running them; keep shell escape off.
2. **Build to convergence.** Use the required engine and bibliography tool. If multiple engines are requested, use separate output directories and verify each independently.
3. **Run the format audition.** Use final PDF, log and aux files; add bibliography logs if present and declare important headings, floats, and first callouts when placement matters. Separate errors from review flags.
4. **Open the renders.** Inspect flagged pages and representative front matter, dense body pages, tables/figures and back matter as applicable. Check line and page breaks, whitespace, orphaned headings, clipping, and consistency. Fix, rebuild, and recheck; a clean log does not replace visual review.
5. **Hand off evidence.** Name the class and entry point, engines actually run, output paths, audit outcome, pages inspected, and remaining exceptions. If the work was selection-only, give the chosen template, why it fits, and its verified status instead.
