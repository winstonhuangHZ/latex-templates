# Examples

## `demo/` — a worked thesis

**Everything in this example is invented.** 示例大学, the author 李文轩, the
supervisor, the laboratory, the dataset, every measurement and every result
describe no real person, institution or study. Nothing here is a finding, and
nothing here should be cited.

It exists for one reason: a document class is hard to judge from a page of
placeholder text. This example runs the class at a realistic density so you can
see what a finished thesis looks like before writing a word of your own — and it
is what the preview images in the repository README are rendered from, so those
images are the real compiled output rather than a mock-up.

### What it covers

Sixteen pages, chosen to exercise one of each thing the class does:

| | |
|---|---|
| Front matter | Cover, 学位论文原创性声明, 版权使用授权书 — all from `\maketitle` |
| Abstracts | 中文摘要 with `\keywords`, English abstract with `\enkeywords` |
| Contents | Three heading levels, dotted leaders, Roman → Arabic page numbering |
| Chapters | Six, as 第 1 章 … 第 6 章, numbered three levels deep |
| Maths | Numbered display equations, referenced as 式 (4.3) |
| Theorems | `assumption`, `definition`, `proposition` |
| Tables | `booktabs` rules, captions above, numbered 表 3.1 within the chapter |
| Figures | A TikZ block diagram and a pgfplots chart, numbered 图 3.1, 图 5.1 |
| Algorithms | `algorithm2e` in `ruled, vlined` style, with Chinese keywords |
| Back matter | 致谢 and two appendices, renumbered as 附录 A / 附录 B |

### Compiling it

From this directory:

```bash
cd demo
xelatex -output-directory=build main.tex
```

Run it three times if you want the contents and the cross-references to settle —
or once with `latexmk -xelatex -output-directory=build main.tex`, which stops
when they have.

The example does not need Biber. It sets the `nobib` class option because it
cites nothing; a real thesis leaves that option off and runs `biber` between the
XeLaTeX passes. See the repository README for the full sequence.

One thing differs from the class defaults, set in `demo/main.tex` and commented
there: `\usepackage{tikz}` and `pgfplots`, for the block diagram and the chart.
The class does not load either — a thesis that draws its figures elsewhere and
includes them with `\includegraphics` does not need them.

The example also stamps its own `pdfsubject`, so a PDF that travels away from
this repository still carries the disclaimer in its metadata.

### Starting from it

Copy `demo/texs/` over the repository's `texs/`, replace the metadata in
`main.tex` with your own, and delete the text. The file names, the `\include`
order and the section structure are then already in place.

If you do that, **replace every number and claim**. An invented dataset left in
a submitted thesis is fabricated data, whatever the file it came from.
