# Beamer’s 20-minute conference talk

Till Tantau’s official conference scaffold includes a timed outline, staged reveals and a short reference slide.

- [Pinned upstream source](https://github.com/josephwright/beamer/tree/e9e99b8fdc3084d9f118a761264be37184899e4b) · [entry file](doc/solutions/conference-talks/conference-ornate-20min.en.tex) · [PDF preview](preview.pdf)
- Licence: GPL-2.0-only with template exception. Keep the accompanying notice with any redistributed source.
- Build check: Built using a Latin Modern font override · 23 pages including overlays. The preview was built locally with shell escape disabled, using the sources in this folder.

## Build a working copy

Run from this directory with the required packages installed:

```sh
pdflatex -no-shell-escape doc/solutions/conference-talks/conference-ornate-20min.en.tex
pdflatex -no-shell-escape doc/solutions/conference-talks/conference-ornate-20min.en.tex
```

The upstream source uses T1 font encoding. With a full TeX Live installation, CM-Super supplies the associated vector fonts. The preview instead loaded `lmodern` before the document body, leaving the source unchanged. The source header gives a specific exception for using this template to create your own presentation.

The template files are unchanged copies from the pinned revision. The upstream repository’s build scripts and CI configuration are not required.

## Portable version

[conference-portable.tex](conference-portable.tex) was smoke-built with both pdfLaTeX and XeLaTeX (23 overlay pages (not 23 distinct slides) each, shell escape disabled). Accepts UTF-8 source and uses Latin Modern in both engines, with an explicit OpenType setup in XeLaTeX. The original above is unchanged.

Choose either engine and run it twice:

```sh
latexmk -pdf -no-shell-escape conference-portable.tex
# OR
latexmk -xelatex -no-shell-escape conference-portable.tex
```

Without latexmk, run `pdflatex -no-shell-escape conference-portable.tex` or `xelatex -no-shell-escape conference-portable.tex` twice.
