# Gemini research poster

A landscape poster with three columns, a vector plot, a table, diagram blocks and references.

- [Pinned upstream source](https://github.com/anishathalye/gemini/tree/8a8d4d40765d60ff2f2a9b98c7d9211b8ac8b46b) · [entry file](poster.tex) · [PDF preview](preview.pdf)
- Licence: MIT. Keep the accompanying notice with any redistributed source.
- Build check: Built with XeLaTeX and BibTeX · 1 A0 page. The preview was built locally with shell escape disabled, using the sources in this folder.

## Build a working copy

Run from this directory with the required packages installed:

```sh
export TEXINPUTS="./colorthemes:${TEXINPUTS:-}:"
xelatex -no-shell-escape poster.tex
bibtex poster
xelatex -no-shell-escape poster.tex
xelatex -no-shell-escape poster.tex
```

Install Raleway and Lato, including the Light and Light Italic faces. Requires Beamer, beamerposter, PGFPlots, TikZ, anyfontsize and booktabs. Only the default colour theme is included. On a non-POSIX system, copy `colorthemes/beamercolorthemegemini.sty` next to `poster.tex` instead of exporting TEXINPUTS. Upstream recommends LuaLaTeX; the local preview used XeLaTeX with the system Latin Modern font map.

The template files are unchanged copies from the pinned revision. The upstream repository’s build scripts and CI configuration are not required.
