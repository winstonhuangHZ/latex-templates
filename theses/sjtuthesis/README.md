# SJTUThesis · 上海交通大学学位论文示例

A Shanghai Jiao Tong University thesis example with bilingual metadata, a nomenclature list, equations, figure data and appendices.

**Start here:** [main.tex](source/main.tex) · **Engine:** XeLaTeX + Biber · **Licence:** Apache-2.0

This is the SJTUG user-facing sample, not a guarantee of current university compliance. Edit [setup.tex](source/setup.tex) for metadata, then replace the files in [contents](source/contents). The default is a master’s thesis. Refer to the [English guide](source/README_en-US.md) for other degree types.

## Build in a working copy

Use a current TeX distribution with [SJTUTeX](https://ctan.org/pkg/sjtutex), Biber, biblatex-gb7714-2015 and the mwe example images. Run from the `source/` directory.

```sh
xelatex -no-shell-escape main.tex
biber main
xelatex -no-shell-escape main.tex
xelatex -no-shell-escape main.tex
```

## Provenance

- [Upstream repository](https://github.com/sjtug/SJTUThesis) · [pinned revision](https://github.com/sjtug/SJTUThesis/tree/507a8c89ce5dbf9c7784facc3061da6deb6ff054)
- Original source files are unedited. The [Apache licence](source/LICENSE) covers the example sources. Build utilities, editor settings, optional scans and the separate local JWC class preset are not bundled. Install SJTUTeX separately (LPPL); the university retains its logo rights.
- [SHA-256 file list](SHA256SUMS) covers all retained upstream files relative to this folder.
- Verification: archive CRC, file checksums, entry point and literal local input paths checked. No fresh TeX build on this host.
