# Problem set and solution key

A white, single-column handout with a thin course rule, due date, point total, name and collaborator lines, numbered problems, and lettered subparts. It suits mathematics, computing, and other assignments that need visible marks and worked answers. The two sample problems are original and demonstrate a calculation and a short proof.

Edit the course metadata at the top of `main.tex`. Use `\problem{Title}{12}` for a 12-point heading, `\item \points{4}` for a 4-point part, and `solution` blocks for worked answers. The maximum is set manually in `\totalmarks`; update it when you edit the problems. The default is the student handout. Change `\solutionsfalse` to `\solutionstrue` and rebuild for the key. Distribute only the student PDF, or remove the solution blocks from any distributed source. Hiding them in the PDF does not conceal answers in the source.

Compile with pdfLaTeX or XeLaTeX, with shell escape disabled. Run twice if you use cross-references:

```sh
pdflatex -no-shell-escape -halt-on-error main.tex
# or:
xelatex -no-shell-escape -halt-on-error main.tex
```

The template uses common TeX Live/MiKTeX packages and Latin Modern fonts. The solution environment expects ordinary LaTeX, not verbatim blocks such as `verbatim` or `lstlisting`.

## References and provenance

- Susan Ruff, [18.200 Homework Template LaTeX Source Files, Spring 2024](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/resources/mit18_200_s24_hw_template_zip/), MIT OpenCourseWare. Reference for clearly labelled exercises, explicit collaborator credit, and separate proof exposition; its source identifies CC BY-NC-SA.
- [6.006 Problem set 1 template, Spring 2008](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/resources/ps1_template/), MIT OpenCourseWare. Reference for visible assignment, contributor, date, and collaborator metadata.

This is an independent LaTeX implementation of common academic layout conventions. It contains no redistributed OCW code, exercises, figures, logos, or course-specific branding. The source documents remain subject to [MIT OpenCourseWare's terms](https://ocw.mit.edu/pages/privacy-and-terms-of-use/).
