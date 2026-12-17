# ZhThesis

![ZhThesis — a LaTeX document class for the Chinese undergraduate thesis](./docs/brand/showcase.png)

[![License](https://img.shields.io/badge/License-LPPL_1.3c-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Maintained-success.svg)](#project-status)
[![Class](https://img.shields.io/badge/LaTeX-Document%20class-informational.svg)](#what-the-class-gives-you)
[![Compiler](https://img.shields.io/badge/Compiler-XeLaTeX-orange.svg)](#compiling)
[![Bibliography](https://img.shields.io/badge/Bibliography-GB%2FT%207714-8e8e93.svg)](#compiling)
[![Overleaf](https://img.shields.io/badge/Overleaf-Compatible-47A141.svg)](#overleaf)

A LaTeX document class for the Chinese undergraduate thesis (毕业设计/论文).

English · 中文版：[README_zh.md](README_zh.md)

A Chinese thesis is not an article with Chinese text in it. It needs a cover in
a prescribed layout, an originality declaration and a copyright authorisation
page, a Chinese abstract followed by an English one, Roman front-matter page
numbers that switch to Arabic at the first chapter, chapter headings that read
第 1 章 rather than *1*, figure and table numbers that restart in each chapter,
circled footnote marks, and a GB/T 7714 reference list. ZhThesis puts all of
that in one `\documentclass` line so that what you write in `texs/` is the
thesis and nothing else.

The class is deliberately opinionated about form and silent about content. It
does **not** claim to satisfy any particular university's regulations — see
[Institutional compliance](#institutional-compliance).

## Preview

Every image below is a page of the real compiled example in
[`examples/demo/`](./examples/demo/), rasterised from the PDF. Nothing here is a
mock-up. Regenerate all of it with `python docs/render.py`.

| 封面 · the cover | 原创性声明 · declaration and authorisation |
|---|---|
| [![Cover page: title block, school, class, author and supervisor](./docs/preview/page-01-cover.png)](./docs/preview/page-01-cover.png) | [![Originality declaration and copyright authorisation page](./docs/preview/page-02-declaration.png)](./docs/preview/page-02-declaration.png) |
| Set by `\titlename`, `\title`, `\school`, `\class`, `\author`, `\supervisor`. | Emitted by `\maketitle`; both statements are built into the class. |

| 摘要 · bilingual abstract | 目录 · contents |
|---|---|
| [![Chinese abstract with keyword line](./docs/preview/page-03-abstract.png)](./docs/preview/page-03-abstract.png) | [![Table of contents with dotted leaders, three heading levels](./docs/preview/page-05-contents.png)](./docs/preview/page-05-contents.png) |
| `abstract` and `enabstract`, each with its own keyword command. | Dotted leaders, three levels, Roman page numbers that become Arabic at 第 1 章. |

| 正文 · body, figures and tables | 公式与算法 · maths and algorithms |
|---|---|
| [![A body page with a three-level heading, a booktabs table and a TikZ figure](./docs/preview/page-09-figure.png)](./docs/preview/page-09-figure.png) | [![A body page with numbered display equations and an algorithm2e block](./docs/preview/page-10-algorithm.png)](./docs/preview/page-10-algorithm.png) |
| 表 3.1 and 图 3.1 — captions and numbering restart in each chapter. | Equations numbered (4.1)…(4.3) within the chapter; `algorithm2e` preloaded. |

## What the class gives you

**Front matter, from six commands.** `\maketitle` produces the cover, the
originality declaration and the copyright authorisation page. The Chinese text
of both statements is part of the class, so you never paste it in.

**Bilingual abstract.** `abstract` and `enabstract` are separate environments
with separate keyword commands (`\keywords`, `\enkeywords`), each starting its
own page and writing its own PDF bookmark.

**Chinese sectioning.** `\section` renders as 第 N 章, centred and bold at 小二号;
subsections and subsubsections follow at 三号 and 四号. Numbering runs three
levels deep. `\appendix` switches to 附录 A, 附录 B and renumbers figures,
tables and equations to match.

**Numbering that follows Chinese convention.** Equations, figures and tables are
numbered within the chapter (图 3.1, 表 5.2, 式 (4.3)), and footnote marks are
circled ①②③ rather than superscript digits.

**A page frame.** A4, margins 2.5/2/2.5/2 cm, a centred running head carrying
`\titlename`, a rule beneath it, and a centred page number. Front matter uses
Roman numerals with no running head; the body switches to Arabic at the first
chapter.

**A working preamble.** `amsmath`, `amssymb`, `bm`, `graphicx`, `xcolor`,
`booktabs`, `longtable`, `multirow`, `caption`, `subcaption`, `enumitem`,
`listings`, `overpic`, `hyperref` and `algorithm2e` are already loaded and
configured, along with sixteen Chinese theorem environments (定理, 引理, 定义,
假设, 命题, 推论, 例, 证明, …).

**A bibliography that is already GB/T 7714.** `biblatex` with the
`gb7714-2015` style, set at 五号, given the 参考文献 heading, and added to the
table of contents.

## Requirements

| | |
|---|---|
| Engine | **XeLaTeX**. The class calls `\RequireXeTeX` and stops under pdfLaTeX or LuaLaTeX. |
| Distribution | TeX Live, MacTeX or MiKTeX — a full install, or one with `ctex`, `xeCJK`, `zhnumber`, `biblatex`, `biblatex-gb7714-2015`, `algorithm2e`, `overpic`, `cprotect` and `titlesec`. |
| Bibliography | **Biber**, not BibTeX. `biblatex` is loaded with `backend=biber`. |
| Fonts | Times New Roman and Arial for Latin; a Chinese font set for CJK. See [Fonts](#fonts). |

## Quick start

```bash
git clone https://github.com/yixnhuang/zhthesis.git
cd zhthesis
```

1. Open `main.tex` and fill in the six metadata commands.
2. Write each chapter in its own file under `texs/`.
3. Put your references in `references.bib` and cite them with `\cite`.
4. Compile as below.

To see the class working before writing anything, compile the example instead:

```bash
cd examples/demo
xelatex -output-directory=build main.tex
```

## Compiling

`biblatex` is configured with `backend=biber`, so the sequence is:

```bash
xelatex main.tex
biber main
xelatex main.tex
xelatex main.tex
```

`latexmk -xelatex main.tex` does the same thing and stops when the references
have settled.

If your machine has no Biber, pass the `nobib` class option. The document then
compiles with plain XeLaTeX and `\printbibliography` becomes a warning instead
of an error:

```latex
\documentclass[nobib]{zhthesis}
```

## Class options

| Option | Effect |
|---|---|
| `nobib` | Do not load `biblatex`. `\printbibliography` degrades to a warning. Use when Biber is unavailable or the document cites nothing. |
| `minimal` | A lighter preamble: no `xcolor`, `graphicx`, tables, captions, `listings` or theorem environments. Implies `nobib`. For a short report that needs the cover and the headings but not the machinery. |
| `heitipatch` | Set the CJK main font explicitly to SimSun with SimHei for bold and SimKai for italic, falling back to the Fandol family. Use when the automatic font set picks faces your institution will not accept. |
| `noextrafonts` | Deprecated and ignored; the condition it guarded is now detected automatically. |

Any other option is passed through to `ctexart`, so `fontset=`, `zihao=` and the
rest of the `ctex` options work as documented there:

```latex
\documentclass[fontset=fandol]{zhthesis}
```

## Fonts

The class asks for **Times New Roman** and **Arial** for Latin text — the two
most Chinese universities specify — and **STZhongsong** for the cover title
block. None of the three is installed on Overleaf or on a typical Linux box, so
each falls back rather than aborting the run:

| Requested | Falls back to | Effect |
|---|---|---|
| Times New Roman | TeX Gyre Termes | Metrically compatible; line and page breaks unchanged |
| Arial | TeX Gyre Heros | Metrically compatible |
| STZhongsong | 宋体 | The cover looks different; the layout does not |

Each fallback emits a class warning, so the log tells you which faces the PDF
actually used.

For the Chinese body text the class leaves the choice to `ctex`, which detects
the platform: Windows uses SimSun/SimHei/KaiTi, macOS uses the Songti family,
and Linux uses Fandol. If that detection picks something you do not want, either
pass `heitipatch` or set the fontset directly with `fontset=`.

The cleanest environment for this template is Windows with Microsoft Office
fonts installed, which is also what most Chinese universities expect. On Linux,
install `texlive-lang-chinese` and the Fandol fonts.

## Writing

### Metadata, in `main.tex`

| Command | Appears |
|---|---|
| `\titlename{…}` | Top of the cover, and in the running head of every body page |
| `\title{…}` | Cover, and the PDF title |
| `\school{…}` | Cover, 学院（系） |
| `\class{…}` | Cover, 专业班级 |
| `\author{…}` | Cover, 学生姓名, and the PDF author |
| `\supervisor{…}` | Cover, 指导教师 |

### Environments

| Environment | Use |
|---|---|
| `abstract` | Chinese abstract; close it with `\keywords{…}` |
| `enabstract` | English abstract; close it with `\enkeywords{…}` |
| `acknowledgement` | 致谢, added to the contents automatically |
| 16 theorem environments | 定理, 引理, 推论, 命题, 定义, 假设, 公理, 猜想, 问题, 性质, 原理, 结论, 例, 解, 证明, 注 |

## Documentation

Five guides, in English here and in Chinese alongside. English is the default
language of this repository, so the English files carry no language suffix.

| Guide | Covers |
|---|---|
| [Getting started](docs/getting-started.md) | Installation, fonts, the first compile, Overleaf |
| [Class options](docs/options.md) | `minimal`, `nobib`, `heitipatch`, and what passes through to `ctex` |
| [Command reference](docs/reference.md) | Every command and environment the class provides |
| [Customization](docs/customization.md) | Wording, fonts, margins, leading, the declaration pages, heading formats |
| [FAQ](docs/faq.md) | Compilation errors and how to work through them |

Chinese versions are the same names with `_zh`. Release history is in
[CHANGELOG.md](CHANGELOG.md).

## Project structure

```text
.
├── main.tex                  document metadata and the include list
├── zhthesis.cls              the class
├── references.bib            bibliography database
├── texs/                     one file per chapter
│   ├── 00_abstract.tex       中文摘要 + English abstract
│   ├── 01_intro.tex
│   ├── 02_problem.tex
│   ├── 03_structural.tex
│   ├── 04_algorithm.tex
│   ├── 05_experiments.tex
│   ├── 06_conclusion.tex
│   ├── 20_acknowledgement.tex
│   └── 30_appendices.tex
├── examples/
│   ├── README.md             what the example is, and that it is invented
│   └── demo/                 a complete worked thesis, used for the previews
├── docs/
│   ├── getting-started.md    the five guides, English
│   ├── options.md
│   ├── reference.md
│   ├── customization.md
│   ├── faq.md
│   ├── *_zh.md               the same five in Chinese
│   ├── render.py             rebuilds every image in this README
│   ├── preview/              the page images above
│   └── brand/                the showcase cards
├── CHANGELOG.md
├── LICENSE
├── README.md
└── README_zh.md
```

`main.tex` as shipped includes every file in `texs/`, in order, so the skeleton
compiles as a whole from the first run. Delete the `\include` lines you do not
need — chapter numbering follows the include order, not the file names.

## The example

[`examples/demo/`](./examples/demo/) is a complete sixteen-page thesis that
exercises the class: cover, both declarations, both abstracts, a three-level
contents, six chapters with numbered equations, a `booktabs` table, a TikZ
figure, a `pgfplots` chart, an `algorithm2e` block, 致谢 and two appendices.

**Everything in it is invented.** 示例大学, the author, the supervisor and every
number and result describe no real person, institution or study — nothing there
is a finding and nothing there should be cited. It exists to show the class
typesetting at a realistic density, and it is what the preview images above are
rendered from, which is why those images are real output rather than a mock-up.

[`examples/README.md`](./examples/README.md) lists what the example covers, how
to compile it, and the two settings it uses that the class does not.

## Overleaf

1. Download or package the repository as a `.zip` archive.
2. In Overleaf, choose **New Project → Upload Project** and upload the archive.
3. Set the compiler to **XeLaTeX** in the project menu.

Overleaf's TeX Live includes `ctex` and Biber, so no further setup is needed. An
official Overleaf gallery entry is not currently published.

## Notes

- **BibTeX will not work.** The class uses `biblatex` with the Biber backend.
  Running `bibtex main` produces no bibliography — see [Compiling](#compiling).
- **Links are hidden, not coloured.** `hyperref` is loaded with `hidelinks`:
  cross-references stay clickable but are drawn with no border and no colour,
  because a thesis is printed and submitted and most Chinese universities
  require black body text. For coloured links, replace `hidelinks` with
  `colorlinks=true, allcolors=blue` in the `\hypersetup` block of the class.
- **`\tableofcontents` can be called once only.** It also switches the page
  numbering from Roman to Arabic, so a second call would restart the body.
- **Fonts decide how close you get to your institution's specimen.** The layout
  is the same everywhere; the faces are not. See [Fonts](#fonts).

## Institutional compliance

Chinese universities publish their own thesis formatting regulations, and they
differ — in the cover layout, in the wording of the declarations, in margins and
in heading sizes. ZhThesis follows a common pattern; it does not implement any
one institution's rules.

Read your department's requirements before you submit, and adjust `zhthesis.cls`
where they differ. The cover block, the two declaration pages, the geometry and
the heading formats are each in their own clearly marked section of the class.

## Project status

Maintained, and suitable as a starting point rather than a drop-in submission.

## License

ZhThesis is distributed under the
[LaTeX Project Public License, version 1.3c or later](LICENSE).

This work has the LPPL maintenance status `maintained`. The Current Maintainer
is Yixuan Huang. Modified versions must comply with the LPPL and must not imply
endorsement by the maintainer. Documents produced with the class belong to their
authors; the licence covers the class and its templates, not the writing.

## Contact

- Website: [yixuanhuang.com](https://yixuanhuang.com)
- Email: [yixnhuang@gmail.com](mailto:yixnhuang@gmail.com)
