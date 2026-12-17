# Graduate statement of purpose

A two-page personal statement with a small-caps heading, contact line and double-spaced body.

[Preview](preview.pdf) · [Edit SOP-1.tex](SOP-1.tex) · [Upstream snapshot](https://github.com/AravindVasudev/Statement-of-Purpose/tree/c6af167ac11e5311095348828c8d29bb10310483) · [Licence: MIT](LICENSE)

Replace the sample name, contact details, links and filler text. Keep sop.cls beside the main file. This is Aravind Vasudevan’s first variant. It compiled with nonfatal underline and spacing-group warnings. In your working copy, use `\doublespacing` rather than `\doublespace` to avoid leaving a spacing group open.

From this folder, run the command twice for cross-references on a full TeX Live installation:

```sh
xelatex -no-shell-escape -halt-on-error SOP-1.tex
```

Built twice with XeLaTeX · 2 pages. The preview was compiled locally. The source files and licence are unchanged from `AravindVasudev/Statement-of-Purpose` at `c6af167ac11e5311095348828c8d29bb10310483`.

For a version that works in both pdfLaTeX and XeLaTeX, use the [portable edition](portable/README.md). The files above are the untouched upstream variant.
