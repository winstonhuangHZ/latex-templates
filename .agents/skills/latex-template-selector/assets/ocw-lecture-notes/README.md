# One-page lecture or recitation handout

Use for a printable summary, recitation sheet or small-group activity.
The standard LaTeX `article` class keeps the design spare: a course/session
line, a learning objective, one definition, one worked example with a
small comparison table and a checkpoint.

Copy this directory, then edit `\coursename`, `\lecturenumber` and
`\lecturedate` at the top of `main.tex`. Replace the examples and keep
the objective tied to the final checkpoint. For a longer handout, allow a
natural second page rather than squeezing the margins.

From the copied directory, choose one command and run it twice for references:

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
xelatex  -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
```

Requires an ordinary TeX Live or MiKTeX installation with AMS packages,
`geometry`, `booktabs` and `hyperref`. No bespoke fonts or external
figures are required.

Verified: the example builds to one page with pdfLaTeX and XeLaTeX,
with shell escape disabled.

## Layout references

- Heidi Burgiel, [MIT OCW 18.06SC summary on multiplication and inverse matrices](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/resources/mit18_06scf11_ses1-3sum/): topic heading, economical explanations, displayed mathematics.
- Lawrence D. Guth, [MIT OCW 18.156 Problem Set 4](https://ocw.mit.edu/courses/18-156-projection-theory-spring-2025/resources/mit18_156_s25_pset4_pdf/): give students the notation and mathematical background before asking for a result.

This is an unofficial starter with independently written examples. No OCW
course files, lecture text, exercises or institutional branding are included.
