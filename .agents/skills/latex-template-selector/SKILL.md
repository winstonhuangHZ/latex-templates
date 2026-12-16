---
name: latex-template-selector
description: Pick, adapt, or recreate an established LaTeX layout, then audition the compiled PDF. Use for journal submissions, books, reports, theses, handouts, problem sets, or when asked to debug floats, page breaks, references, or typography.
---

# Select or recreate a LaTeX template

**Choose by the brief, not by appearance alone.** Preserve an explicit template. For a named venue, check its exact journal, article type, and submission stage before picking a class.

1. **Select.** Search the existing [template catalogue](references/template-index.json), [official journal routes](references/journal-index.json), or [teaching starters](references/teaching-template-index.json). The offline `scripts/find_template.py` helper returns a short list. An author-guidance entry is not a class; an upstream preview is not a successful local build.
2. **Adapt or recreate.** Start from a trustworthy working source and sample. If there is no suitable editable source, use [the reconstruction guide](references/reconstruct.md): identify the document hierarchy, type and measure, page roles and float conventions from the sample; map them to an established LaTeX class; write fresh content. Use the smallest set of packages that solves the brief. Do not pass off a recreated layout as the publisher's original.
3. **Build.** Work on a copy. Keep the entry point, class, figures, bibliography and notices together. Use the required engine and bibliography backend, build to convergence in separate output directories, and do not run unreviewed upstream scripts or enable shell escape.
4. **Audition.** Run [the format-audit workflow](references/audition.md) on the final PDF and final log; include the aux file and declare first callouts and important headings when layout matters. Open the representative and flagged page renders. Fix causes, rebuild, and rerun. A clean log or a machine pass alone is not approval.

Start with these queries, with paths relative to this skill directory:

```sh
python3 scripts/find_template.py --journal "PNAS Nexus"
python3 scripts/find_template.py "conference slides" --engine pdflatex --engine xelatex --verified-only
python3 scripts/find_template.py --ocw "numbered problem set" --kind source
python3 scripts/audit_latex.py --pdf build/main.pdf --log build/main.log --aux build/main.aux --manifest layout.json --render-dir review --json review/audit.json
```

The three bundled teaching starters are editable LaTeX, with original sample prose and problems. MIT OCW links identify layout inspiration, not permission to copy coursework, branding, or a publisher's artwork.

**Hand-off:** state the selected class/entry point, engines actually tested, and any unresolved warnings, layout exceptions, or pages needing visual review. If the full template library is elsewhere, use an authorised checkout for referenced files; the bundled starters and auditor work without it.
