# LaTeX Template Library

A collection of existing LaTeX templates with source files, real examples and instructions. Start with the format your venue or institution requires; otherwise pick by document type.

[Template selection guide](catalog/choosing.md) · [Original collection](catalog/original-collection.md) · [Machine-readable catalogue](catalog/templates.json)

## Browse the original templates

All 31 original root ZIPs are now editable folders. Browse [books](books/), [theses](theses/), [papers](papers/), [slides](presentations/), [posters](posters/), [teaching](teaching/), [reports](reports/), [general templates](general/), [recipes](recipes/), or [editorial layouts](editorial/). The [original collection](catalog/original-collection.md) links directly to each starting file.

## For agents

Use [`$latex-template-selector`](.agents/skills/latex-template-selector/SKILL.md) when starting a LaTeX document rather than designing a new template. The [agent index](.agents/skills/latex-template-selector/references/template-index.json) covers 66 templates with their purpose, use case, appearance, sample links and build evidence.

The [official journal index](.agents/skills/latex-template-selector/references/journal-index.json) adds 75 journal and publisher routes across 16 sectors: 57 with publisher-supplied or endorsed LaTeX templates, and 18 with author guidance only. The journal’s own rules take precedence. Prefer the upstream link over an older local starter when submitting.

The skill lives in `.agents/skills/` for project discovery. If you copy the skill into another project, keep its index and search script together and point the agent at an authorised checkout of this library for source files.

## Reusable teaching layouts

The skill includes three **source-only** starters: a [textbook](.agents/skills/latex-template-selector/assets/ocw-textbook/), a [lecture handout](.agents/skills/latex-template-selector/assets/ocw-lecture-notes/), and a [problem set with optional solutions](.agents/skills/latex-template-selector/assets/ocw-problem-set/). Each uses fresh sample content and credits the OCW layout references. Entire course packs, course artwork, and compiled previews of these three starters are not bundled.

## Use the skill in Codex or Claude Code

The canonical [Agent Skills bundle](.agents/skills/latex-template-selector/) is shared by both clients. Codex discovers the project skill under `.agents/skills/` (invoke `$latex-template-selector`); Claude Code discovers an alias under `.claude/skills/` (invoke `/latex-template-selector`). In another project, copy the entire canonical skill folder into the appropriate project skills directory, or use the matching user skills directory if you want the skill across projects. On a checkout that does not support symlinks, replace the Claude alias with a copy of the canonical folder.

See [Codex skill docs](https://developers.openai.com/codex/skills), [Claude Code skill docs](https://code.claude.com/docs/en/skills), and the [Agent Skills specification](https://agentskills.io/specification). The skill [format audition](.agents/skills/latex-template-selector/references/audition.md) runs on final PDF/log/aux files and supports team review with rendered page samples.

## Curated additions

Each folder records the upstream revision, licence, sample entry point and build status. Source bundles are kept separately from generated previews. Copy a template to your own project before you edit it.

### Tested with both pdfLaTeX and XeLaTeX

These separate variants leave the upstream sources untouched. Open the folder README for the build commands. Chinese-language examples use the engine named in their own instructions.

| Template | Portable source | Verified output |
| --- | --- | --- |
| [Beamer’s 20-minute conference talk](presentations/beamer-conference-20min/) | [Edit](presentations/beamer-conference-20min/conference-portable.tex) | Built with pdfLaTeX and XeLaTeX · 23 overlay pages (not 23 distinct slides) each |
| [Jake’s one-page résumé](general/jakes-resume/) | [Edit](general/jakes-resume/resume-portable.tex) | Built with pdfLaTeX and XeLaTeX · 1 US Letter page each |
| [One-page academic CV](general/academic-cv-single/) | [Edit](general/academic-cv-single/cv-portable.tex) | Built with pdfLaTeX and XeLaTeX · 1 A4 page each |
| [Computing lab report](reports/network-lab-report/) | [Edit](reports/network-lab-report/report-portable.tex) | Both engines: 2 US Letter pages; extracted text matched. |
| [Graduate statement of purpose](reports/personal-statement/) | [Edit](reports/personal-statement/portable/main.tex) | Both engines: two successful passes, 2 A4 pages, embedded Latin Modern |

### Papers and publisher formats

| Template | Best for | Engine | Build check |
| --- | --- | --- | --- |
| [Elsevier CAS · Single and double column](papers/els-cas-templates/) · [source](papers/els-cas-templates/upstream/cas-sc-sample.tex) · [PDF](papers/els-cas-templates/upstream/cas-sc-sample.pdf) | Elsevier’s CAS article layouts with graphical abstracts, author details and highlights. Separate from elsarticle. | pdfLaTeX | Built single-column (7 pages) and double-column (6 pages) samples with BibTeX |
| [GI · Lecture Notes in Informatics](papers/lni/) · [source](papers/lni/upstream/lni-author-template.tex) · [PDF](papers/lni/preview.pdf) | A compact German or English computer science proceedings starter for GI, not Springer LNCS. | pdfLaTeX | Built 1 page |
| [Proceedings of Machine Learning Research](papers/jmlr/) · [source](papers/jmlr/upstream/pmlr-sample.tex) · [PDF](papers/jmlr/upstream/pmlr-sample.pdf) | A machine learning proceedings example with algorithms, tables and figures. Not for submissions to the Journal of Machine Learning Research. | pdfLaTeX | Built 11 pages with BibTeX and a bibliography filename alias |
| [Quantum · Research article](papers/quantumarticle/) · [source](papers/quantumarticle/upstream/quantum-template.tex) · [PDF](papers/quantumarticle/upstream/quantum-template.pdf) | A quantum science paper with figures, equations and appendices. | pdfLaTeX | Built 5 pages |
| [REVTeX · APS and AIP](papers/revtex/) · [source](papers/revtex/upstream/sample/aps/apstemplate.tex) · [PDF](papers/revtex/upstream/sample/aps/apssamp.pdf) | Physics articles with structured affiliations, equations and journal-specific layouts. | pdfLaTeX | Built APS starter (1 page) and AIP starter (2 pages) |

### Books and monographs

| Template | Best for | Engine | Build check |
| --- | --- | --- | --- |
| [中文教材 · Chinese textbook](books/cntextbook/) · [source](books/cntextbook/source/main.tex) · [PDF](books/cntextbook/source/main.pdf) | A Chinese mathematics textbook with a Song-style body, numbered examples, theorems and exercises. The B5 sample includes two calculus chapters and can switch to A4. | XeLaTeX | Source checked; not compiled locally |

### Theses and dissertations

| Template | Best for | Engine | Build check |
| --- | --- | --- | --- |
| [Mimosis · KOMA-Script thesis](theses/mimosis/) · [source](theses/mimosis/source/Thesis.tex) | A restrained, two-sided dissertation built on KOMA-Script scrbook, with a title page, glossary, index and numerical references. | LuaLaTeX + Biber | Source checked; not compiled locally |
| [SJTUThesis · 上海交通大学学位论文示例](theses/sjtuthesis/) · [source](theses/sjtuthesis/source/main.tex) | A Shanghai Jiao Tong University thesis example with bilingual metadata, a nomenclature list, equations, figure data and appendices. | XeLaTeX + Biber | Source checked; not compiled locally |
| [ZhThesis · 中文毕业论文](theses/zhthesis/) · [source](theses/zhthesis/source/main.tex) · [Preview](theses/zhthesis/source/docs/preview/page-09-figure.png) | A Chinese undergraduate thesis with Chinese and English abstracts, GB/T 7714 references and a separate worked example containing tables, diagrams and an algorithm. | XeLaTeX + Biber | Source checked; not compiled locally |

### Talks and slides

| Template | Best for | Engine | Build check |
| --- | --- | --- | --- |
| [Auriga presentation and speaker notes](presentations/auriga/) · [source](presentations/auriga/p.tex) · [PDF](presentations/auriga/preview.pdf) | A wide, minimalist Beamer deck with separate slide files, a chart, a code sample and an optional presenter view. | XeLaTeX | Built both versions with XeLaTeX · 8 pages each |
| [Beamer’s 20-minute conference talk](presentations/beamer-conference-20min/) · [source](presentations/beamer-conference-20min/doc/solutions/conference-talks/conference-ornate-20min.en.tex) · [PDF](presentations/beamer-conference-20min/preview.pdf) | Till Tantau’s official conference scaffold includes a timed outline, staged reveals and a short reference slide. | pdfLaTeX | Built using a Latin Modern font override · 23 pages including overlays |

### Research posters

| Template | Best for | Engine | Build check |
| --- | --- | --- | --- |
| [Gemini research poster](posters/gemini/) · [source](posters/gemini/poster.tex) · [PDF](posters/gemini/preview.pdf) | A landscape poster with three columns, a vector plot, a table, diagram blocks and references. | XeLaTeX + BibTeX | Built with XeLaTeX and BibTeX · 1 A0 page |

### CVs and professional documents

| Template | Best for | Engine | Build check |
| --- | --- | --- | --- |
| [Academic CV with a publication database](general/academic-cv-bibtex/) · [source](general/academic-cv-bibtex/cv.tex) · [PDF](general/academic-cv-bibtex/preview.pdf) | An A4 academic CV with dated appointments and a newest-first bibliography driven by a separate BibTeX file. | pdfLaTeX + BibTeX | Upstream preview · 2 pages; local build blocked by tracklang |
| [Jake’s one-page résumé](general/jakes-resume/) · [source](general/jakes-resume/resume.tex) · [PDF](general/jakes-resume/preview.pdf) | An industry résumé that puts experience, projects and technical skills ahead of a full publication list. | pdfLaTeX | Built with pdfLaTeX · 1 US Letter page |
| [One-page academic CV](general/academic-cv-single/) · [source](general/academic-cv-single/cv-template.tex) · [PDF](general/academic-cv-single/preview.pdf) | A single-file, one-page academic CV with manual citations, research interests, education and projects. | XeLaTeX | Upstream preview · 1 page; local build requires Times New Roman |

### Reports, applications, and proposals

| Template | Best for | Engine | Build check |
| --- | --- | --- | --- |
| [Computing lab report](reports/network-lab-report/) · [source](reports/network-lab-report/report.tex) · [PDF](reports/network-lab-report/preview.pdf) | A short computing report with a numbered Python listing, a results table and a network download graph. | pdfLaTeX | Built twice with pdfLaTeX · 2 pages |
| [Graduate statement of purpose](reports/personal-statement/) · [source](reports/personal-statement/SOP-1.tex) · [PDF](reports/personal-statement/preview.pdf) | A two-page personal statement with a small-caps heading, contact line and double-spaced body. | XeLaTeX | Built twice with XeLaTeX · 2 pages |
| [Research.gov project description (unofficial sample)](reports/nsf-description/) · [source](reports/nsf-description/nsf-sample-1.tex) · [PDF](reports/nsf-description/preview.pdf) | A proposal layout with equations, numbered sections, footnotes, tables and references. | XeLaTeX | Built twice with XeLaTeX · 4 pages |

## Existing material

The [original collection](catalog/original-collection.md) indexes 48 template folders and archives without changing their locations. Its earlier imports have not all been build-tested or checked for redistribution.

## Reuse

Templates keep their individual upstream terms. There is no blanket licence for this mixed-source library. Check each folder before redistributing an example, particularly third-party fonts, logos, and illustrations. Run trusted sample builds without shell escape unless the dependency and the need have both been reviewed.
