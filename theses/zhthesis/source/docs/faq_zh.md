# 常见问题

中文 · English: [faq.md](faq.md)

### 参考文献是空的，或者引用显示成 `[?]`

本类用的是 `biblatex` + `biber`。请运行 `biber main`，不是 `bibtex main`；并确认
导言区用 `\addbibresource{references.bib}` 声明了数据库（**要带 `.bib` 扩展名**），
然后再编译两次 XeLaTeX。`latexmk -xelatex main.tex` 会自动完成这一切。中途改过流程的话，
先删掉 `main.bbl` 和 `main.bcf` 再试。

没有被引用的条目不会打印；确实需要它出现，用 `\nocite{key}`。

### 报错 `Package fontspec Error: The font "Times New Roman" cannot be found`

你的 `zhthesis.cls` 是 v1.1 之前的版本。更新类文件即可：从 v1.1 起，西文字体缺失
会回退到 TeX Gyre Termes / TeX Gyre Heros，只产生警告。

### 警告 `Font 'STZhongsong' was not found`

这是警告不是错误，封面会回退到 `\songti`。学校要求封面用中宋的话，装上 STZhongsong。

### 报错 `LaTeX Error: File 'ctexart.cls' not found`

TeX 环境里没有中文支持。安装 `collection-langchinese`（TeX Live：
`tlmgr install collection-langchinese`；Debian/Ubuntu：`texlive-lang-chinese`；
MiKTeX 会按需自动安装）。

### 报错 `XeTeX is required to compile this document`

请用 `xelatex` 编译，或把 Overleaf 的编译器设成 XeLaTeX。不支持 `pdflatex` 和
`lualatex`。

### 中文变成方块，或者整段不见了

选中的中文字体不含这些字，或者 `ctex` 选了本机没有的字体集。试试
`\documentclass[fontset=fandol]{zhthesis}`，Fandol 随 TeX Live 一起分发。

### 页眉的文字不对

页眉取的是 `\titlename`，不是 `\title`。`\titlename` 是学校横幅（例如
XX大学毕业设计（论文）），`\title` 是论文题目。

### 目录是空的，或者页码不对

至少编译两次：目录文件在这一次写入、下一次才被读取。`latexmk` 会自动重复。

### 前置部分的页码不对

把页码从罗马数字切回阿拉伯数字的是 `\tableofcontents`，而且只会切一次。请保持
`main.tex` 里 `\maketitle` → 摘要 → `\tableofcontents` → 正文各章 的顺序。

### 某一章起始页不对，或者两章连在一起

各章是用 `\include` 引入的，`\include` 本身会另起一页。如果改用 `\input`，需要自己
加 `\clearpage`。

### `\begin{theorem}` 未定义

你用了 `minimal` 选项，它会跳过全部定理类环境。去掉这个选项，或者在自己的导言区
定义需要的环境。

### Overleaf 能编译，但封面看起来有点不一样

Overleaf 上没有 Times New Roman、Arial 和 STZhongsong，三者都回退了。版式一致，
字形不同。定稿前请在装有所需字体的机器上再编一份核对封面。

### 还是不对

带上一次干净编译产生的 `main.log`，到
<https://github.com/yixnhuang/zhthesis/issues> 提 issue。日志里**第一条**错误通常
才是真正的原因，最后一条往往只是连锁反应。
