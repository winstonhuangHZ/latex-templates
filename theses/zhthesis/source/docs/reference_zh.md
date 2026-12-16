# 命令参考

中文 · English: [reference.md](reference.md)

## 元数据

六条命令都写在 `main.tex` 的导言区，由 `\maketitle` 使用。

| 命令 | 出现在 | 同时写入 |
| --- | --- | --- |
| `\titlename{...}` | 封面顶部横幅，以及正文每一页的页眉 | — |
| `\title{...}` | 封面标题，加粗 | PDF 标题 |
| `\school{...}` | 封面「学院（系）」 | — |
| `\class{...}` | 封面「专业班级」 | — |
| `\author{...}` | 封面「学生姓名」 | PDF 作者 |
| `\supervisor{...}` | 封面「指导教师」 | — |

`\maketitle` 生成封面、学位论文原创性声明和学位论文版权使用授权书。两页声明都带
签名与日期行，且不显示页码。`\maketitle` 只能调用一次，调用后会自我失效。

## 前置部分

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

| 命令 / 环境 | 说明 |
| --- | --- |
| `abstract` | 排出「摘~~要」，切换到罗马数字编页，并加 PDF 书签 |
| `enabstract` | 排出「Abstract」，并加 PDF 书签 |
| `\keywords{...}` | 中文关键词行，同时写入 PDF 关键词 |
| `\enkeywords{...}` | 英文关键词行 |
| `\tableofcontents` | 排出「目~~录」，随后把页码切回阿拉伯数字。只能调用一次，且应在两个摘要之后 |

## 正文

- `\section{...}` 是**章**：编号 第 N 章，居中，小二号加粗。
- `\subsection` 是节（三号加粗），`\subsubsection` 是小节（四号加粗）。
- 公式、图、表按章编号（`1.1`、`1.2` ……）。
- 脚注用带圈编号 ①②③，跨页稳定。
- `algorithm2e` 的 `\begin{algorithm}` 标题为「算法」，样式为 `ruled, vlined`。

## 定理类环境

未使用 `minimal` 时可用，各自独立编号。

| 环境 | 排出 | 环境 | 排出 |
| --- | --- | --- | --- |
| `conjecture` | 猜想 | `conclusion` | 结论 |
| `proposition` | 命题 | `corollary` | 推论 |
| `problem` | 问题 | `example` | 例 |
| `assumption` | 假设 | `solution` | 解 |
| `definition` | 定义 | `proof` | 证明 |
| `axiom` | 公理 | `property` | 性质 |
| `lemma` | 引理 | `remark` | 注解 |
| `theorem` | 定理 | `principle` | 定律 |

## 后置部分

| 命令 / 环境 | 说明 |
| --- | --- |
| `\printbibliography` | 另起一页排出「参考文献」，并加入目录 |
| `acknowledgement` | 排出「致~~谢」，并加入目录 |
| `\appendix` | 切换到附录编号：节号变成 附 A、附 B……，图、表、公式相应重新编号 |

## 参考文献

类加载的是 `backend=biber`、`style=gb7714-2015` 的 `biblatex`，因此：

- 用 **`\addbibresource{references.bib}`** 在导言区声明数据库，**要带 `.bib` 扩展名**；
- 用 **`biber main`** 处理，不是 `bibtex main`；
- 引用命令是 `\cite`、`\parencite`、`\textcite`、`\footcite` 等 `biblatex` 命令；
- 只有被引用的条目会出现。想让未引用的条目也出现，用 `\nocite{key}`，全部则用
  `\nocite{*}`。

在 `nobib`（以及隐含它的 `minimal`）下，`\addbibresource` 和 `\printbibliography`
被定义成只发警告的空命令，因此同一份源码在两种配置下都能编译。

## 内部命名

类内部的一切都用 `zhthesis@` 前缀：`\zhthesis@cap@…` 是会打印出来的字符串，
`\zhthesis@opt@…` 是选项开关，`\zhthesis@tokens@…` 是元数据，`\zhthesis@len@…`
是长度。这些都不应在文档里直接使用。
