# 自定义

中文 · English: [customization.md](customization.md)

下面的改动都在 `zhthesis.cls` 里做。该文件按十九个编号小节组织，文件开头的注释块
列出了全部小节，所以这里的编号可以直接对应到代码位置。

## 措辞（第 2 节）

所有会打印出来的字符串集中定义在一处：

```latex
\newcommand*{\zhthesis@cap@zhabstractname}{摘~~要}
\newcommand*{\zhthesis@cap@refname}{参考文献}
\newcommand*{\zhthesis@cap@schoollabel}{学院（系）：}
...
```

如果学校写「系别」而不是「学院（系）」，或者写「谢辞」而不是「致谢」，只改这里就够了。
「摘~~要」里的 `~~` 是中文标题常见的字间空隙。

## 字体（第 5 节）

西文字体带回退：

```latex
\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{...}
```

要强制指定别的字体，把整个 `\IfFontExistsTF` 块换成一条 `\setmainfont{...}`。
中文字体建议走 `ctex` 的机制：在 `\documentclass` 里传
`fontset=windows|mac|fandol`，或者传 `fontset=none` 后自己声明 `\setCJKmainfont`
等命令。

`\zhongsong` 也在这一节定义，用于封面横幅和封面标签。

## 页边距（第 7 节）

```latex
\geometry{top=2.5cm, bottom=2cm, left=2.5cm, right=2cm, ...}
```

`includeheadfoot` 是开着的，页眉页脚算在这些边距之内。如果学校的规定是按正文区域
量边距，就把第 6 节 `\RequirePackage[...]{geometry}` 里的 `includeheadfoot` 去掉。

## 行距与正文字号（第 8 节）

```latex
\renewcommand\normalsize{%
  \@setfontsize\normalsize\@xiipt{14.5}%
  ...
}
```

`14.5` 是 12pt 正文下的基础行距（单位 pt），读者看到的实际行距还要乘上 `ctex` 给
中文设定的行距倍数。想要更松或更紧就改这个数。**不要**在导言区写
`\setlength{\baselineskip}{...}`：每次字体切换都会把它重置掉，所以这个值必须放在
这里。

## 封面与声明页（第 10 节）

`\@maketitle` 里是封面版式和两页声明。竖向位置由三个 `\vspace*` 控制（2.2 cm、
3.3 cm、5.5 cm），标签区是一个两列 `tabular`，下划线宽 7 cm。

两段声明用的是通行措辞，不是你学校的官方文本。请用本校论文规范里的原文替换这两段，
并保留每页末尾的 `\thispagestyle{empty}` 和 `\clearpage`。

## 标题格式（第 14 节）

```latex
\ctexset{
  section = {format = \centering\bfseries\zihao{-2}, name = {第, 章}},
  ...
}
```

`name = {第, 章}` 就是让 `\section` 显示成「第 1 章」的原因。想用纯数字编号，改成
`name = {,}`。`\zihao{-2}` 是小二，`\zihao{3}` 是三号。

## 页眉页脚（第 13 节）

页眉是 `\titlename` 的内容加一条 0.65 pt 的横线，页脚是页码。前置部分用 `plain`
样式，没有页眉。两者都是 `fancyhdr` 的定义，可以整体重写。

## 链接颜色（第 9 节）

`allcolors=blue` 会把所有链接染成蓝色。要打印的版本，可以改成 `allcolors=black`，
或者在 `\hypersetup` 里加 `hidelinks`——链接仍然可点，但不上色也不加框。
