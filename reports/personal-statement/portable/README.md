# Graduate statement of purpose: portable edition

Use [main.tex](main.tex) and keep [sop-portable.cls](sop-portable.cls) in the same directory. Replace the sample author's name, links, contact details and filler text.

```sh
# Choose either command and run it twice.
pdflatex -no-shell-escape -halt-on-error main.tex
xelatex -no-shell-escape -halt-on-error main.tex
```

A normal TeX Live installation with Latin Modern and the template's standard LaTeX packages is sufficient. This adaptation uses T1/Type 1 Latin Modern under pdfLaTeX and OpenType Latin Modern under XeLaTeX. The title and body use matching font designs; PDFs are not byte-identical and line breaks can differ. English and other supported Latin text are the target, not CJK. LuaLaTeX is unverified.

- [pdfLaTeX preview](preview-pdflatex.pdf) · [XeLaTeX preview](preview-xelatex.pdf)
- Both default builds passed two runs, produced two A4 pages, and embedded Latin Modern Roman and its small-caps font. All four rendered pages were visually checked. Final logs had no engine warnings, overfull boxes or missing glyphs.
- Changes from upstream: the class selects fonts by engine, removes the option for proprietary fonts and uses an ungrouped double-spacing command to eliminate the original unclosed group warning.
- Adapted from Aravind Vasudevan’s [MIT-licensed statement of purpose](https://github.com/AravindVasudev/Statement-of-Purpose/tree/c6af167ac11e5311095348828c8d29bb10310483). The untouched source remains in the [parent directory](../). The [original MIT notice](LICENSE) applies to the adaptation.
