# ZhThesis

![ZhThesis — 面向中国本科毕业论文的 LaTeX 文档类](./docs/brand/showcase.png)

[![License](https://img.shields.io/badge/License-LPPL_1.3c-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Maintained-success.svg)](#项目状态)
[![Class](https://img.shields.io/badge/LaTeX-Document%20class-informational.svg)](#这个类提供什么)
[![Compiler](https://img.shields.io/badge/Compiler-XeLaTeX-orange.svg)](#编译)
[![Bibliography](https://img.shields.io/badge/Bibliography-GB%2FT%207714-8e8e93.svg)](#编译)
[![Overleaf](https://img.shields.io/badge/Overleaf-Compatible-47A141.svg)](docs/getting-started_zh.md#overleaf)

面向中国本科毕业设计（论文）的 LaTeX 文档类。

中文 · English: [README.md](README.md)

中文毕业论文不是"塞了中文的 article"：它需要规定版式的封面、原创性声明与版权使用授权页、
中文摘要接英文摘要、前置部分用罗马数字而正文改用阿拉伯数字、章标题写成"第 1 章"而不是"1"、
图表编号按章重排、带圈脚注编号，以及 GB/T 7714 的参考文献表。ZhThesis 把这些都收进一行
`\documentclass`，让你在 `texs/` 里写的东西只剩论文本身。

这个类对**形式**有明确主张，对**内容**不做任何假设。它**不**声称满足任何一所学校的具体规定，
见[学校规范](#学校规范)。

## 预览

下面每一张都是 [`examples/demo/`](./examples/demo/) 里那份真实示例论文编译出来的页面，
不是效果图。用 `python docs/render.py` 可以全部重新生成。

| 封面 | 声明与授权 |
|---|---|
| [![封面](./docs/preview/page-01-cover.png)](./docs/preview/page-01-cover.png) | [![原创性声明与版权使用授权书](./docs/preview/page-02-declaration.png)](./docs/preview/page-02-declaration.png) |
| 由 `\titlename`、`\title`、`\school`、`\class`、`\author`、`\supervisor` 生成。 | 由 `\maketitle` 生成，两段声明内建在类里。 |

| 中英文摘要 | 目录 |
|---|---|
| [![中文摘要与关键词行](./docs/preview/page-03-abstract.png)](./docs/preview/page-03-abstract.png) | [![三级点线目录](./docs/preview/page-05-contents.png)](./docs/preview/page-05-contents.png) |
| `abstract` 与 `enabstract`，各有自己的关键词命令。 | 点线、三级标题；页码在第 1 章处由罗马数字切为阿拉伯数字。 |

| 正文、图与表 | 公式与算法 |
|---|---|
| [![带三级标题、booktabs 表格与 TikZ 图的正文页](./docs/preview/page-09-figure.png)](./docs/preview/page-09-figure.png) | [![带编号公式与 algorithm2e 算法块的正文页](./docs/preview/page-10-algorithm.png)](./docs/preview/page-10-algorithm.png) |
| 表 3.1 与 图 3.1——标题与编号按章重排。 | 公式按章编号 (4.1)…(4.3)；`algorithm2e` 已预加载。 |

## 这个类提供什么

**六条命令生成的前置部分。** `\maketitle` 输出封面、学位论文原创性声明和版权使用授权书。
两段声明的中文原文写在类里，不需要你粘贴。

**中英文摘要。** `abstract` 和 `enabstract` 是两个独立环境，各配一个关键词命令
（`\keywords`、`\enkeywords`），各自另起一页并写入 PDF 书签。

**中文式章节。** `\section` 排成 第 N 章，居中加粗小二号；下面两级分别是三号和四号，
编号深三级。`\appendix` 切换到附录编号，并重排图、表、公式的编号。

**符合中文习惯的编号。** 公式、图、表按章编号（图 3.1、表 5.2、式 (4.3)），脚注是带圈
编号 ①②③ 而不是上标数字。

**一套页面框架。** A4，页边距 2.5/2/2.5/2 cm，页眉居中显示 `\titlename` 并带一条横线，
页脚居中页码；前置部分用罗马数字且无页眉，正文从第一章起改用阿拉伯数字。

**一份配好的导言区。** `amsmath`、`amssymb`、`bm`、`graphicx`、`xcolor`、`booktabs`、
`longtable`、`multirow`、`caption`、`subcaption`、`enumitem`、`listings`、`overpic`、
`hyperref`、`algorithm2e` 都已加载并配置，另有 16 个中文名的定理类环境。

**已经是 GB/T 7714 的参考文献。** `biblatex` + `gb7714-2015`，五号字，标题"参考文献"，
并自动加入目录。

**字体回退。** Times New Roman、Arial、STZhongsong 三者在使用前都会探测，缺失时降级并给出
警告而不是报错——这正是这份模板在 Overleaf 和干净的 Linux 上也能原样编译的原因。

## 环境要求

| | |
|---|---|
| 引擎 | **XeLaTeX**。类里调用了 `\RequireXeTeX`，pdfLaTeX 与 LuaLaTeX 会直接停止。 |
| 发行版 | TeX Live / MacTeX / MiKTeX 的完整安装，或至少包含 `ctex`、`xeCJK`、`zhnumber`、`biblatex`、`biblatex-gb7714-2015`、`algorithm2e`、`overpic`、`cprotect`、`titlesec`。 |
| 参考文献 | **biber**，不是 BibTeX：`biblatex` 是以 `backend=biber` 加载的。 |
| 字体 | 西文 Times New Roman 与 Arial，封面 STZhongsong；三者缺失都会自动回退。中文交给 `ctex` 的字体集。 |

## 快速开始

```bash
git clone https://github.com/yixnhuang/zhthesis.git
cd zhthesis
```

1. 打开 `main.tex`，填好六条元数据命令。
2. 在 `texs/` 下按章写正文，一章一个文件。
3. 把文献放进 `references.bib`，用 `\cite` 引用。
4. 按下面的方式编译。

想先看看效果再动手，可以直接编译示例：

```bash
cd examples/demo
xelatex -output-directory=build main.tex
```

## 编译

```bash
xelatex main.tex
biber main
xelatex main.tex
xelatex main.tex
```

`latexmk -xelatex main.tex` 会自动跑完并在引用稳定后停下。

机器上没有 biber 时，加 `nobib` 类选项：文档可以用纯 XeLaTeX 编译，
`\addbibresource` 和 `\printbibliography` 退化成警告而不是报错。

```latex
\documentclass[nobib]{zhthesis}
```

## 类选项

| 选项 | 作用 |
|---|---|
| `nobib` | 不加载 `biblatex`。`\addbibresource` 与 `\printbibliography` 退化成警告，因此为完整版写的文档在这里同样能编译。 |
| `minimal` | 更轻的导言区：不加载 `xcolor`、`graphicx`、表格、caption、`listings` 与定理类环境，隐含 `nobib`。适合只要封面和标题的短报告。 |
| `heitipatch` | 显式把 CJK 主字体设为 SimSun，粗体 SimHei、斜体 SimKai，缺失时回退 Fandol。用于自动字体集选出的字形学校不认的情况。 |
| `noextrafonts` | 已废弃且被忽略：它当初防的情况现在会自动检测。 |

其它选项一律透传给 `ctexart`，因此 `fontset=`、`zihao=` 等 `ctex` 选项都可用：

```latex
\documentclass[fontset=fandol]{zhthesis}
```

## 文档

| 文档 | 内容 |
|---|---|
| [快速上手](docs/getting-started_zh.md) | 安装、字体、第一次编译、Overleaf |
| [类选项](docs/options_zh.md) | `minimal`、`nobib`、`heitipatch` 与 `ctex` 透传 |
| [命令参考](docs/reference_zh.md) | 类提供的全部命令与环境 |
| [自定义](docs/customization_zh.md) | 措辞、字体、页边距、行距、声明页、标题格式 |
| [常见问题](docs/faq_zh.md) | 编译报错与排查 |

英文版是同目录下的同名文件（英文是默认语言，因此不带语言后缀）。版本记录见 [CHANGELOG.md](CHANGELOG.md)。

## 目录结构

```text
.
├── main.tex                  元数据与 include 列表
├── zhthesis.cls              文档类
├── references.bib            文献数据库
├── texs/                     一章一个文件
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
│   └── demo/                 完整的示例论文，预览图由它编译而来
├── docs/                     中英文文档、render.py、预览图与品牌图
├── CHANGELOG.md
├── LICENSE
├── README.md
└── README_zh.md
```

## 说明

- **链接不着色。** `hyperref` 以 `hidelinks` 加载：交叉引用仍可点击，但不画边框也不着色——
  论文要打印提交，正文通常要求黑字。想要彩色链接，把类文件 `\hypersetup` 块里的
  `hidelinks` 换成 `colorlinks=true, allcolors=blue`。
- **BibTeX 不管用。** 用的是 `biblatex` + biber；跑 `bibtex main` 不会生成参考文献。数据库要用
  `\addbibresource{references.bib}` 声明（带扩展名），不是旧的 `\bibliography`。
- **`\tableofcontents` 只能调用一次**，它同时负责把页码从罗马数字切到阿拉伯数字。

## 学校规范

各校的论文格式规定并不一致——封面版式、声明措辞、页边距、标题字号都可能不同。ZhThesis
采用的是一个通行版本，没有实现任何一所学校的具体规则。

提交前请读你所在院系的要求，并在 `zhthesis.cls` 里改掉不一致的部分。封面块、两页声明、
页面尺寸、标题格式各自在类文件里有清楚标注的小节，见[自定义](docs/customization_zh.md)。

## 项目状态

维护中。它是一个可用的起点，不是可以直接交上去的成品。

## 许可

采用 [LaTeX Project Public License 1.3c 或更高版本](LICENSE)。

本作品的 LPPL 维护状态为 `maintained`，当前维护者是 Yixuan Huang。修改版本必须同样遵守
LPPL，且不得暗示由维护者背书。用本模板写出来的论文归作者自己所有——许可证约束的是模板
本身，不是你写的内容。

## 联系

- 主页：[yixuanhuang.com](https://yixuanhuang.com)
- 邮箱：[yixnhuang@gmail.com](mailto:yixnhuang@gmail.com)
