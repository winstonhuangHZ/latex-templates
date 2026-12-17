# Class options

English · 中文版：[options_zh.md](options_zh.md)

Options are given to `\documentclass`:

```latex
\documentclass[heitipatch]{zhthesis}
```

## Options defined by ZhThesis

| Option | Effect |
| --- | --- |
| `minimal` | Loads only what the class itself needs. Implies `nobib`. Skips `amssymb`, `bm`, `enumitem`, `xcolor`, `graphicx`, `array`, `longtable`, `booktabs`, `multirow`, `bigstrut`, `bigdelim`, `caption`, `subcaption`, `cprotect`, `listings`, and all theorem environments. |
| `nobib` | Does not load `biblatex`. `\addbibresource` and `\printbibliography` remain defined but do nothing except warn, so a document written for the full class still compiles. |
| `heitipatch` | Sets the CJK main font so that bold text is Hei and italic text is Kai: `SimSun`/`SimHei`/`SimKai` if available, otherwise the Fandol family. Without it, bold and italic CJK use whatever `ctex` selected. |
| `noextrafonts` | Deprecated and ignored; font availability is now detected automatically. Kept so that older documents still compile. It emits a warning. |

`minimal` is useful for a quick draft compile, or when a chapter has to build in
an environment with a thin TeX installation. Note that `hyperref`, `overpic`
and `algorithm2e` are loaded in every configuration, including `minimal`,
because the class itself uses them.

## Options passed through to `ctexart`

Any option the class does not recognise goes to `ctexart`, so the `ctex`
options are available too. The most useful one is the font set:

```latex
\documentclass[fontset=fandol]{zhthesis}   % free fonts, works anywhere
\documentclass[fontset=windows]{zhthesis}  % SimSun, SimHei, KaiTi, ...
\documentclass[fontset=mac]{zhthesis}      % Songti SC, Heiti SC, ...
```

`fontset=none` disables `ctex`'s font setup entirely and lets you declare every
CJK font yourself; see [Customization](customization.md).

## Fixed settings

These are set by the class and are not options. Change them in `zhthesis.cls`
if you need to:

| Setting | Value |
| --- | --- |
| Paper and base size | `a4paper`, `12pt` |
| Margins | top 2.5 cm, bottom 2 cm, left 2.5 cm, right 2 cm, header and footer included |
| Engine | XeLaTeX only, enforced with `\RequireXeTeX` |
| Bibliography backend and style | `biber`, `gb7714-2015` |
| Numbering depth | `secnumdepth=3` (章 / 节 / 小节) |
