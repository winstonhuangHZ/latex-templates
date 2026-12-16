# Choosing a template

1. **Check the brief first.** A publisher, conference, university, funder or
   exam board's submission template takes precedence over the house style.
   Confirm the current instructions for the exact venue or call.
2. **Choose by document type.** Use the table below, then open the candidate's
   sample PDF or build its sample before writing new content.
3. **Copy the sample into your project.** Keep local figures, bibliography and
   class files required by the example. Leave the library copy unchanged.
4. **Keep the template's design.** Replace the sample text and assets first.
   Change typography or page geometry only when the brief calls for it.
5. **Build with the documented engine.** Make a clean build without shell escape
   by default. Check references, type, margins and page breaks in the PDF.
6. **Keep third-party terms.** New entries carry upstream licence information;
   older imports may require a separate check. No collection-wide licence
   overrides a template's own terms.

| Brief | First place to look | What to check |
| --- | --- | --- |
| Submission to a named venue | Publisher classes and filled samples | Target venue, review vs camera-ready, bibliography style |
| Preprint with no mandated class | Preprints and general articles | Readable single-column text, abstracts, numbered equations |
| Thesis or dissertation | Thesis collection | School-specific front matter, margins, bibliography, deposit rules |
| Monograph or bilingual book | Book collection | Running heads, table of contents, language support, representative long prose |
| Lab report or grant proposal | Reports and proposals | Required headings, page limit, funder forms, budget instructions |
| Lesson, set or examination | Teaching collection | Answer-key workflow, marks, math, accessibility |
| Seminar, defence or poster | Slides and posters | Legible type, aspect ratio or print size, contrast, figure sizes |
| Research CV or academic letter | Professional documents | Publication lists, scannable hierarchy, no graphics hiding essential details |

For English and Simplified Chinese, start with a Unicode-capable engine (XeLaTeX
or LuaLaTeX) and a font with the right Chinese glyphs. A Song-style serif such as
Noto Serif CJK SC is a sensible book default. Test a paragraph with Chinese,
Latin citations and mathematics before committing to an engine/font mix.
