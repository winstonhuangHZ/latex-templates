# Getting started

English · 中文版：[getting-started_zh.md](getting-started_zh.md)

## 1. Get a working TeX installation

ZhThesis needs XeLaTeX and a reasonably complete TeX distribution. A full
install of TeX Live 2020 or newer, MacTeX or MiKTeX contains everything.

The class will stop with an error if it does not find these packages:

| Package | Supplies |
| --- | --- |
| `ctex`, `xeCJK` | Chinese typesetting, `\zihao`, `\songti`, `\ctexset` |
| `biblatex`, `biblatex-gb7714-2015` | GB/T 7714-2015 reference style |
| `titlesec`, `titletoc`, `fancyhdr` | headings, contents lines, page headers |
| `algorithm2e`, `overpic`, `footmisc`, `pifont` | algorithms, overlays, circled footnotes |
| `geometry`, `caption`, `booktabs`, `enumitem`, `listings`, … | body-text conveniences |

On MiKTeX, allow on-the-fly package installation the first time you compile.

## 2. Fonts

Nothing here is mandatory, but the closer your fonts are to the list below the
closer the output is to what a Chinese university expects.

| Font | Used for | If missing |
| --- | --- | --- |
| Times New Roman | Latin main font | falls back to TeX Gyre Termes, with a warning |
| Arial | Latin sans font | falls back to TeX Gyre Heros, with a warning |
| STZhongsong | cover page and cover labels | falls back to `\songti`, with a warning |
| SimSun / SimHei / SimKai | only with the `heitipatch` option | falls back to the Fandol fonts |

Because every one of these has a fallback, a fresh Linux box or an Overleaf
project compiles the template unchanged.

## 3. First compile

```bash
git clone https://github.com/yixnhuang/zhthesis.git
cd zhthesis
latexmk -xelatex main.tex
```

`latexmk` runs XeLaTeX, notices the `biblatex` control file, runs `biber`, and
repeats XeLaTeX until the references and the table of contents settle. Without
`latexmk`, run the four steps yourself:

```bash
xelatex main.tex
biber main
xelatex main.tex
xelatex main.tex
```

To clean the auxiliary files: `latexmk -C`.

## 4. Write your thesis

1. Fill in the metadata block at the top of `main.tex`: `\titlename`,
   `\title`, `\school`, `\class`, `\author`, `\supervisor`.
2. Replace the two abstracts and their keyword lines in `texs/00_abstract.tex`.
3. Write chapters in `texs/`. Each file begins with one `\section{...}`, which
   this class typesets as 第 N 章. Add or remove files, and keep the
   `\include` list in `main.tex` in step with them.
4. Add entries to `references.bib` and cite them with `\cite{key}`. Uncited
   entries are not printed.
5. Write 致谢 in `texs/20_acknowledgement.tex` and 附录 in
   `texs/30_appendices.tex`, or delete the corresponding `\include` lines.

The order of the front matter in `main.tex` matters: `\maketitle`, then the
abstracts, then `\tableofcontents`. The table of contents is what switches page
numbering from Roman to Arabic, so moving it changes how the thesis is
numbered.

## Overleaf

1. Download the repository as a `.zip` archive, or push it to GitHub and import
   the project.
2. In Overleaf, choose **New Project → Upload Project** and upload the archive.
3. Open **Menu → Compiler** and set it to **XeLaTeX**.
4. Compile. Overleaf detects `biblatex` and runs `biber` on its own.

Overleaf has neither Times New Roman nor Arial nor STZhongsong; the class falls
back and logs three warnings. The layout is very close, but check the cover page
before you submit a PDF produced there.

No official Overleaf gallery template is published for ZhThesis.
