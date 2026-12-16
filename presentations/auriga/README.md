# Auriga presentation and speaker notes

A wide, minimalist Beamer deck with separate slide files, a chart, a code sample and an optional presenter view.

- [Pinned upstream source](https://github.com/anishathalye/auriga/tree/9114ec924f3c58205ac3e2c829e2649d3407d0bb) · [entry file](p.tex) · [PDF preview](preview.pdf)
- Licence: MIT. Keep the accompanying notice with any redistributed source.
- Build check: Built both versions with XeLaTeX · 8 pages each. The preview was built locally with shell escape disabled, using the sources in this folder.

## Build a working copy

Run from this directory with the required packages installed:

```sh
xelatex -no-shell-escape p.tex
xelatex -no-shell-escape p.tex
xelatex -no-shell-escape p-notes.tex
xelatex -no-shell-escape p-notes.tex
```

Install Lato, Raleway and Hack, plus Beamer, PGFPlots and TikZ. The upstream authors use LuaLaTeX; the local preview uses XeLaTeX. Edit `presentation.tex` and the individual files in `slides/`; the two entry files select audience and [speaker views](speaker-notes.pdf).

The template files are unchanged copies from the pinned revision. The upstream repository’s build scripts and CI configuration are not required.
