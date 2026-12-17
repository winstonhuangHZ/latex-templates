# 快速上手

中文 · English: [getting-started.md](getting-started.md)

## 1. 准备 TeX 环境

ZhThesis 需要 XeLaTeX 和一个较完整的 TeX 发行版。TeX Live 2020 及以后的完整安装、
MacTeX 或 MiKTeX 都够用。

下列宏包缺一不可，缺失会直接报错：

| 宏包 | 提供 |
| --- | --- |
| `ctex`、`xeCJK` | 中文排版、`\zihao`、`\songti`、`\ctexset` |
| `biblatex`、`biblatex-gb7714-2015` | GB/T 7714-2015 参考文献格式 |
| `titlesec`、`titletoc`、`fancyhdr` | 标题、目录条目、页眉页脚 |
| `algorithm2e`、`overpic`、`footmisc`、`pifont` | 算法环境、图上叠加、带圈脚注 |
| `geometry`、`caption`、`booktabs`、`enumitem`、`listings` 等 | 正文常用功能 |

MiKTeX 用户第一次编译时允许自动安装缺失宏包即可。

## 2. 字体

以下字体都不是必需的，但越接近这张表，输出越接近学校要求的样子。

| 字体 | 用途 | 缺失时 |
| --- | --- | --- |
| Times New Roman | 西文正文 | 回退到 TeX Gyre Termes，并给出警告 |
| Arial | 西文无衬线 | 回退到 TeX Gyre Heros，并给出警告 |
| STZhongsong | 封面标题与封面标签 | 回退到 `\songti`，并给出警告 |
| SimSun / SimHei / SimKai | 仅 `heitipatch` 选项用到 | 回退到 Fandol 系列 |

因为每一项都有回退，一台干净的 Linux 机器或一个 Overleaf 项目都能直接编译。

## 3. 第一次编译

```bash
git clone https://github.com/yixnhuang/zhthesis.git
cd zhthesis
latexmk -xelatex main.tex
```

`latexmk` 会跑 XeLaTeX、发现 `biblatex` 的控制文件后调用 `biber`，再重复
XeLaTeX 直到目录和引用稳定。不用 `latexmk` 的话，手动跑四步：

```bash
xelatex main.tex
biber main
xelatex main.tex
xelatex main.tex
```

清理中间文件：`latexmk -C`。

## 4. 开始写

1. 填写 `main.tex` 顶部的元数据：`\titlename`、`\title`、`\school`、`\class`、
   `\author`、`\supervisor`。
2. 在 `texs/00_abstract.tex` 里替换中英文摘要和两行关键词。
3. 在 `texs/` 下写各章。每个文件以一条 `\section{...}` 开头，本类会把它排成
   第 N 章。增删文件时，同步修改 `main.tex` 里的 `\include` 列表。
4. 往 `references.bib` 加条目，用 `\cite{key}` 引用。没被引用的条目不会出现在
   参考文献里。
5. 致谢写在 `texs/20_acknowledgement.tex`，附录写在 `texs/30_appendices.tex`；
   不需要就删掉对应的 `\include`。

`main.tex` 里前置部分的顺序是有意义的：先 `\maketitle`，再摘要，再
`\tableofcontents`。页码从罗马数字切回阿拉伯数字这件事是由 `\tableofcontents`
完成的，挪动它会改变全文的编页方式。

## Overleaf

1. 把仓库打包成 `.zip`，或推到 GitHub 后用导入功能。
2. 在 Overleaf 选 **New Project → Upload Project**，上传压缩包。
3. 打开 **Menu → Compiler**，改成 **XeLaTeX**。
4. 编译。Overleaf 会自己识别 `biblatex` 并调用 `biber`。

Overleaf 上没有 Times New Roman、Arial 和 STZhongsong，三者都会回退并各产生一条
警告。版式几乎一致，字形不同，所以定稿前请在装有所需字体的机器上再编一份、核对封面。

ZhThesis 目前没有发布 Overleaf 官方模板库的链接。
