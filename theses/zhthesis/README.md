# ZhThesis · 中文毕业论文

A Chinese undergraduate thesis with Chinese and English abstracts, GB/T 7714 references and a separate worked example containing tables, diagrams and an algorithm.

**Start here:** [main.tex](source/main.tex) · **Engine:** XeLaTeX + Biber · **Licence:** LPPL-1.3c-or-later

[View the upstream example](source/docs/preview/page-09-figure.png).

Use [main.tex](source/main.tex) for the blank project. The [worked example](source/examples/demo/main.tex) uses fictional data and is not a published study. To try it on macOS or Linux, run `cd examples/demo` from `source/` and run `TEXINPUTS="../../:" xelatex -no-shell-escape main.tex` three times. Its `nobib` option means no Biber pass is needed. Read the [Chinese guide](source/README_zh.md) before editing the declarations; no university-specific compliance is implied.

## Build in a working copy

For the blank project below, use CTeX, Biber and biblatex-gb7714-2015. The worked demo also needs TikZ and pgfplots. Run from the `source/` directory.

```sh
xelatex -no-shell-escape main.tex
biber main
xelatex -no-shell-escape main.tex
xelatex -no-shell-escape main.tex
```

## Provenance

- [Upstream repository](https://github.com/yixnhuang/zhthesis) · [pinned revision](https://github.com/yixnhuang/zhthesis/tree/fff55cd0b267c79c730a82c15bf968cb3b457c55)
- Original source files are unedited. The complete original distribution, including [LICENSE](source/LICENSE) and [NOTICE](source/NOTICE), is retained. Institution-specific texts and marks remain subject to their own terms.
- [SHA-256 file list](SHA256SUMS) covers all retained upstream files relative to this folder.
- Verification: archive CRC, file checksums, entry point and literal local input paths checked. No fresh TeX build on this host. The bundled preview comes from upstream, not a local compilation.
