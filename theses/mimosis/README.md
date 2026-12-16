# Mimosis · KOMA-Script thesis

A restrained, two-sided dissertation built on KOMA-Script scrbook, with a title page, glossary, index and numerical references.

**Start here:** [Thesis.tex](source/Thesis.tex) · **Engine:** LuaLaTeX + Biber · **Licence:** MIT

Use the [worked introduction](source/Sources/Introduction.tex) for the chapter structure. For typography and headings see [mimosis.cls](source/mimosis.cls). The [maintainer’s live preview](https://pseudomanifold.github.io/latex-mimosis/Thesis.pdf) may differ from this revision.

## Build in a working copy

Use a full TeX Live installation with KOMA-Script, Biber, EB Garamond, Garamond Math, STIX Two Math and Source Code Pro. Run from the `source/` directory.

```sh
lualatex -no-shell-escape Thesis.tex
biber Thesis
makeglossaries Thesis
makeindex Thesis.idx
lualatex -no-shell-escape Thesis.tex
lualatex -no-shell-escape Thesis.tex
```

## Provenance

- [Upstream repository](https://github.com/Pseudomanifold/latex-mimosis) · [pinned revision](https://github.com/Pseudomanifold/latex-mimosis/tree/54e43088a06a1808c7914540a7b7cd9f38fad326)
- Original source files are unedited. The [MIT notice](source/LICENSE.md) is included. CI, Git settings, the Makefile and the shell-escape-enabled latexmk configuration are omitted.
- [SHA-256 file list](SHA256SUMS) covers all retained upstream files relative to this folder.
- Verification: archive CRC, file checksums, entry point and literal local input paths checked. No fresh TeX build on this host.
