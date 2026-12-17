# Command reference

English · 中文版：[reference_zh.md](reference_zh.md)

## Metadata

All six are given in the preamble of `main.tex` and are used by `\maketitle`.

| Command | Appears on | Also written to |
| --- | --- | --- |
| `\titlename{...}` | cover banner and the running header of every body page | — |
| `\title{...}` | cover, in bold | PDF title |
| `\school{...}` | cover, 学院（系） | — |
| `\class{...}` | cover, 专业班级 | — |
| `\author{...}` | cover, 学生姓名 | PDF author |
| `\supervisor{...}` | cover, 指导教师 | — |

`\maketitle` produces the cover page, the originality statement (学位论文原创性
声明) and the copyright authorisation (学位论文版权使用授权书). Both statements
carry signature and date lines and no page number. `\maketitle` can only be
called once; it disables itself afterwards.

## Front matter

```latex
\begin{abstract}
  中文摘要正文。
  \keywords{关键词一, 关键词二, 关键词三}
\end{abstract}

\begin{enabstract}
  English abstract.
  \enkeywords{Keyword One, Keyword Two}
\end{enabstract}
```

| Command or environment | Notes |
| --- | --- |
| `abstract` | Prints 摘~~要, starts Roman page numbering, adds a PDF bookmark |
| `enabstract` | Prints Abstract, adds a PDF bookmark |
| `\keywords{...}` | Keyword line for the Chinese abstract; also fills the PDF keywords |
| `\enkeywords{...}` | Keyword line for the English abstract |
| `\tableofcontents` | Prints 目~~录 and then switches page numbering to Arabic. Call it once, after the abstracts. |

## Body

- `\section{...}` is the **chapter** level: numbered 第 N 章, centred, 二号 bold.
- `\subsection` is 节 (三号 bold), `\subsubsection` is 小节 (四号 bold).
- Equations, figures and tables are numbered per chapter (`1.1`, `1.2`, …).
- Footnotes use circled markers ①②③ and are stable across page breaks.
- `\begin{algorithm}` from `algorithm2e` is captioned 算法 and uses the
  `ruled, vlined` style.

## Theorem environments

Available unless `minimal` is given. Each is numbered independently.

| Environment | Prints | Environment | Prints |
| --- | --- | --- | --- |
| `conjecture` | 猜想 | `conclusion` | 结论 |
| `proposition` | 命题 | `corollary` | 推论 |
| `problem` | 问题 | `example` | 例 |
| `assumption` | 假设 | `solution` | 解 |
| `definition` | 定义 | `proof` | 证明 |
| `axiom` | 公理 | `property` | 性质 |
| `lemma` | 引理 | `remark` | 注解 |
| `theorem` | 定理 | `principle` | 定律 |

## Back matter

| Command or environment | Notes |
| --- | --- |
| `\printbibliography` | Prints 参考文献 on a new page and adds it to the contents |
| `acknowledgement` | Prints 致~~谢 and adds it to the contents |
| `\appendix` | Switches to appendix numbering: sections become 附 A, 附 B, …, and figures, tables and equations are renumbered accordingly |

## Bibliography

The class loads `biblatex` with `backend=biber` and `style=gb7714-2015`, so:

- declare the database with **`\addbibresource{references.bib}`** — with the
  file extension, in the preamble;
- process it with **`biber main`**, not `bibtex main`;
- cite with `\cite`, `\parencite`, `\textcite`, `\footcite`, and the other
  `biblatex` commands;
- only cited entries appear. To print an entry you have not cited, add
  `\nocite{key}`, or `\nocite{*}` for all of them.

Under `nobib` (and therefore under `minimal`), `\addbibresource` and
`\printbibliography` are defined as no-ops that emit a class warning, so the
same source compiles in both configurations.

## Internal names

Everything private to the class uses the `zhthesis@` prefix:
`\zhthesis@cap@…` for the printed strings, `\zhthesis@opt@…` for option
switches, `\zhthesis@tokens@…` for the metadata, `\zhthesis@len@…` for lengths.
None of these are meant to be used in a document.
