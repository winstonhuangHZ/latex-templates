# Recreate the layout from a sample

Use this when the right visual reference exists but an editable starter is unavailable or cannot be reused. When a journal or institution mandates a class, obtain the real class rather than tracing its PDF.

1. Inspect a title or chapter opener, one dense prose page, one figure/table or theorem page, and references or a back-matter page. Record what each element *does*: book chapter, running head, A4/Letter page, single/multiple columns, body font and measure, margins, numbered hierarchy and captions.
2. Map major features to a maintained class and a small preamble. Use `scrbook` or another established book class for chapters, front matter and recto policy; `article` or the actual venue class for papers and handouts; `beamer` for slides. Let document structure produce headings and page roles. Avoid fixed-position text boxes or forced line breaks copied from a screenshot.
3. Replace references to institutional names, sample authors, figures and course exercises with original or authorised material. Show realistic content for the target document: a real section break, a long title, math, a figure and table where needed, bibliography and working links. A minimal one-page placeholder is insufficient to test a multi-page book layout.
4. Put figures and tables close to their first callouts. Give them captions, labels and a rational width; in multicolumn documents prefer `\linewidth` to blindly using `\textwidth`. Use a nonfloating or multipage table structure where appropriate. Avoid blanket `[H]`, widespread `\newpage`, or changing global margins to force a single float into place.
5. Audition a normal page and a stress case with long content. Compare the resulting design with the reference by structure and hierarchy, not pixel identity. Keep the class and venue compliance claims separate from visual similarity.

## Bundled teaching starters

| Starting point | Use when | Entry |
| --- | --- | --- |
| Textbook | Chapters, statements/proofs, worked examples and exercises | [ocw-textbook main.tex](../assets/ocw-textbook/main.tex) |
| Lecture handout | A short notes document with a learning objective, derivation and checkpoint | [ocw-lecture-notes main.tex](../assets/ocw-lecture-notes/main.tex) |
| Problem set | Numbered questions, points, parts and an optional solution key | [ocw-problem-set main.tex](../assets/ocw-problem-set/main.tex) |

These are independently written starters using established classes. Their READMEs name the OCW resources that informed the layout. Use XeLaTeX or LuaLaTeX with appropriate fonts when the text requires native OpenType or CJK support; do not promise pdfLaTeX compatibility for arbitrary fonts or scripts.
