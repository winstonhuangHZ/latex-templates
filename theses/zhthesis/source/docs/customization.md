# Customization

English · 中文版：[customization_zh.md](customization_zh.md)

Every change below is made in `zhthesis.cls`. The file is organised in nineteen
numbered sections, listed in the comment block at its top, so the section
numbers here point straight at the code.

## Wording (section 2)

All printed strings are defined in one block:

```latex
\newcommand*{\zhthesis@cap@zhabstractname}{摘~~要}
\newcommand*{\zhthesis@cap@refname}{参考文献}
\newcommand*{\zhthesis@cap@schoollabel}{学院（系）：}
...
```

If your university writes 系别 instead of 学院（系）, or 谢辞 instead of 致谢,
change it here and nowhere else. The `~~` in 摘~~要 is the wide spacing Chinese
headings usually get.

## Fonts (section 5)

The Latin fonts are chosen with a fallback:

```latex
\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{...}
```

To force a different font, replace the whole `\IfFontExistsTF` block with a
plain `\setmainfont{...}`. For CJK fonts, prefer the `ctex` mechanism: pass
`fontset=windows|mac|fandol` to `\documentclass`, or `fontset=none` and then
declare `\setCJKmainfont` and friends yourself.

`\zhongsong` is defined here as well; it is used for the cover banner and the
cover labels.

## Margins (section 7)

```latex
\geometry{top=2.5cm, bottom=2cm, left=2.5cm, right=2cm, ...}
```

`includeheadfoot` is on, so the header and footer sit inside those margins.
If your regulations quote margins measured to the text block instead, drop
`includeheadfoot` from the `\RequirePackage[...]{geometry}` line in section 6.

## Line spacing and body size (section 8)

```latex
\renewcommand\normalsize{%
  \@setfontsize\normalsize\@xiipt{14.5}%
  ...
}
```

The `14.5` is the leading in points at 12pt body size; what a reader sees is
that value multiplied by the line spread `ctex` applies to Chinese text. Change
this number for looser or tighter lines. Assigning to `\baselineskip` in the
preamble does nothing — every font switch resets it — which is why the value
lives here.

## Cover page and declarations (section 10)

`\@maketitle` holds the cover layout and the two declaration pages. The vertical
positions are the `\vspace*` values (2.2 cm, 3.3 cm, 5.5 cm) and the label
column is a two-column `tabular` with 7 cm underlines.

The declaration texts are the common wording, not your university's. Replace the
two paragraphs with the official text from your own thesis regulations; keep
`\thispagestyle{empty}` and `\clearpage` at the end of each page.

## Headings (section 14)

```latex
\ctexset{
  section = {format = \centering\bfseries\zihao{-2}, name = {第, 章}},
  ...
}
```

`name = {第, 章}` is what makes a `\section` read 第 1 章. To number chapters as
plain numbers, set `name = {,}`. `\zihao{-2}` is 小二; `\zihao{3}` is 三号.

## Headers and footers (section 13)

The running header is the `\titlename` text with a 0.65 pt rule; the footer is
the page number. Front matter uses the `plain` style, which drops the header.
Both are `fancyhdr` definitions and can be rewritten freely.

## Links (section 9)

`allcolors=blue` colours every link. For a printed copy, either change it to
`allcolors=black`, or add `hidelinks` to the `\hypersetup` block, which keeps
the links live but removes the colour and the boxes.
