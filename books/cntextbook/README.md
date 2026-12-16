# 中文教材 · Chinese textbook

A Chinese mathematics textbook with a Song-style body, numbered examples, theorems and exercises. The B5 sample includes two calculus chapters and can switch to A4.

**Start here:** [main.tex](source/main.tex) · **Engine:** XeLaTeX · **Licence:** MIT

[View the upstream example](source/main.pdf).

Read the [13-page sample](source/main.pdf) before choosing this for a course. Replace the sample publisher, author and ISBN; the publishing details are illustrative. Edit the two files under [chapters](source/chapters) for the body.

## Build in a working copy

Use a TeX distribution with CTeX, Fandol, TeX Gyre and Unicode mathematics. Run from the `source/` directory.

```sh
xelatex -no-shell-escape main.tex
xelatex -no-shell-escape main.tex
```

## Provenance

- [Upstream repository](https://github.com/SuiYueMengHen/cntextbook) · [pinned revision](https://github.com/SuiYueMengHen/cntextbook/tree/2662b44c4a3037f13ce01aea52e99a59f4079105)
- Original source files are unedited. The [MIT notice](source/LICENSE) is included. Only the upstream Git ignore file is omitted.
- [SHA-256 file list](SHA256SUMS) covers all retained upstream files relative to this folder.
- Verification: archive CRC, file checksums, entry point and literal local input paths checked. No fresh TeX build on this host. The bundled preview comes from upstream, not a local compilation.
