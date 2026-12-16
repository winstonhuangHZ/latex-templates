# FAQ and troubleshooting

English · 中文版：[faq_zh.md](faq_zh.md)

### The bibliography is empty, or citations print as `[?]`

The class uses `biblatex` with the `biber` backend. Run `biber main`, not
`bibtex main`, and make sure the database is declared with
`\addbibresource{references.bib}` — with the `.bib` extension — in the preamble.
Then compile XeLaTeX twice more. `latexmk -xelatex main.tex` does all of this
for you. If you changed the workflow, delete `main.bbl` and `main.bcf` before
retrying.

An entry that is never cited is not printed; add `\nocite{key}` if you need it
in the list anyway.

### `Package fontspec Error: The font "Times New Roman" cannot be found`

You are on a version of the class older than v1.1. Update `zhthesis.cls`: from
v1.1 on, missing Latin fonts fall back to TeX Gyre Termes and TeX Gyre Heros
and only produce a warning.

### `Font 'STZhongsong' was not found`

A warning, not an error. The cover page falls back to `\songti`. Install
STZhongsong if your university requires 中宋 on the cover.

### `LaTeX Error: File 'ctexart.cls' not found`

Your TeX installation does not include the Chinese support. Install the
`collection-langchinese` scheme (TeX Live: `tlmgr install collection-langchinese`;
Debian and Ubuntu: `texlive-lang-chinese`; MiKTeX installs it on demand).

### `LaTeX Error: XeTeX is required to compile this document`

Compile with `xelatex`, or set the Overleaf compiler to XeLaTeX. `pdflatex` and
`lualatex` are not supported.

### Chinese characters come out as blank boxes, or are missing entirely

The selected CJK font does not cover them, or `ctex` selected a font set that
does not exist on this machine. Try `\documentclass[fontset=fandol]{zhthesis}`,
which uses fonts shipped with TeX Live.

### The header shows the wrong text

The running header is `\titlename`, not `\title`. `\titlename` is the university
banner (for example XX大学毕业设计（论文）); `\title` is your thesis title.

### The table of contents is empty or page numbers are wrong

Compile at least twice. The contents file is written during one run and read on
the next. `latexmk` handles the repetition.

### Page numbering is wrong in the front matter

`\tableofcontents` is what switches numbering from Roman to Arabic, and it can
only do that once. Keep the order `\maketitle` → abstracts → `\tableofcontents`
→ chapters in `main.tex`.

### A chapter starts on the wrong page, or two chapters run together

Chapters are `\include`d, and `\include` starts a new page by itself. If you
switch to `\input`, add your own `\clearpage`.

### `\begin{theorem}` is undefined

You compiled with the `minimal` option, which skips the theorem environments.
Remove the option, or define the environments you need in your own preamble.

### Overleaf compiles but the cover page looks slightly different

Overleaf has none of Times New Roman, Arial or STZhongsong, so all three fall
back. The geometry is identical; the glyphs are not. Check the cover in a PDF
compiled on a machine with the required fonts before submitting.

### Something is still wrong

Open an issue at <https://github.com/yixnhuang/zhthesis/issues> with the
`main.log` from a clean run — the first error in that file, not the last, is
usually the real one.
