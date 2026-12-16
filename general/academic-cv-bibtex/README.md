# Academic CV with a publication database

An A4 academic CV with dated appointments and a newest-first bibliography driven by a separate BibTeX file.

- [Pinned upstream source](https://github.com/pdavidboll/academic-cv-template/tree/139490b0d30be41cbbc2a5b1f32db1e150b80f28) · [entry file](cv.tex) · [PDF preview](preview.pdf)
- Licence: MIT + plain.bst notice. Keep the accompanying notice with any redistributed source.
- Build check: Upstream preview · 2 pages; local build blocked by tracklang. Original [cv.pdf](https://github.com/pdavidboll/academic-cv-template/blob/139490b0d30be41cbbc2a5b1f32db1e150b80f28/cv.pdf) from the pinned upstream commit, copied as preview.pdf.

## Build a working copy

Run from this directory with the required packages installed:

```sh
pdflatex -no-shell-escape cv.tex
bibtex cv
pdflatex -no-shell-escape cv.tex
pdflatex -no-shell-escape cv.tex
```

Install the sourceserifpro, datetime2, datetime2-english, tracklang and needspace packages. Replace fictional entries in `cv.tex` and `publications.bib`. The renamed style `academiccv.bst` retains the original permission notice from Howard Trickey and Oren Patashnik.

The template files are unchanged copies from the pinned revision. The upstream repository’s build scripts and CI configuration are not required.
