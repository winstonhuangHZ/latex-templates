# Jake’s one-page résumé

An industry résumé that puts experience, projects and technical skills ahead of a full publication list.

- [Pinned upstream source](https://github.com/jakegut/resume/tree/3e64a933141a7cda3a328f0743f73a201628a4ba) · [entry file](resume.tex) · [PDF preview](preview.pdf)
- Licence: MIT. Keep the accompanying notice with any redistributed source.
- Build check: Built with pdfLaTeX · 1 US Letter page. The preview was built locally with shell escape disabled, using the sources in this folder.

## Build a working copy

Run from this directory with the required packages installed:

```sh
pdflatex -no-shell-escape resume.tex
pdflatex -no-shell-escape resume.tex
```

This uses pdfTeX-specific Unicode mapping, plus enumitem, fullpage, marvosym and titlesec. Replace the sample contact details, job history and links. The upstream source credits [sb2nov/resume](https://github.com/sb2nov/resume). The preview uses the standard font substitution for bold small capitals; the upstream example also emits a non-fatal footer spacing warning.

The template files are unchanged copies from the pinned revision. The upstream repository’s build scripts and CI configuration are not required.

## Portable version

[resume-portable.tex](resume-portable.tex) was smoke-built with both pdfLaTeX and XeLaTeX (1 US Letter page each, shell escape disabled). Only runs pdfTeX’s Unicode mapping commands under pdfLaTeX. Both PDFs retain extractable text; the original empty-footer warning is still harmless. The original above is unchanged.

Choose either engine and run it twice:

```sh
latexmk -pdf -no-shell-escape resume-portable.tex
# OR
latexmk -xelatex -no-shell-escape resume-portable.tex
```

Without latexmk, run `pdflatex -no-shell-escape resume-portable.tex` or `xelatex -no-shell-escape resume-portable.tex` twice.
