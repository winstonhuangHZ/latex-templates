# Oxford University Press General Template

For titles that are on the [OUP supported-journal list](https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript). Select the journal's own style and size. Not a general requirement for every Oxford Academic journal.

[Article starter](upstream/oup-authoring-template.tex) · [Upstream documentation PDF](upstream/doc/oup-authoring-template-doc.pdf)

## Build

Use a working copy with a current TeX Live installation. The article sample uses inline example references.

```sh
cd upstream
pdflatex -no-shell-escape oup-authoring-template.tex
pdflatex -no-shell-escape oup-authoring-template.tex
```

## Provenance

- Unmodified Oxford University Press package, class 1.5 (2026-07-14). Copyright 2026 Oxford University Press; [LPPL 1.3 or later](LICENSE.txt).
- [CTAN](https://ctan.org/pkg/oup-authoring-template) · [downloaded CTAN archive](https://mirrors.mit.edu/CTAN/macros/latex/contrib/oup-authoring-template.zip).
- Original archive SHA-256: `025434f53ed3a46b9fd84d50a78c734c309476bc47b1cb7a90c383734df38e97`.
- [Checksums](SHA256SUMS) cover all 9 upstream files. Verify with `shasum -a 256 -c SHA256SUMS`. The archive's original bytes were preserved in the unpacked files.

The minimal verification environment did not have the `algorithms` TeX package (`algorithm.sty`), so it reached that dependency but could not finish the sample build. Install the dependency or use a full TeX Live distribution.
