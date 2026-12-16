# Changelog

All notable changes to ZhThesis are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
the date-based class version printed by `\ProvidesClass`.

## [1.2] - 2026-08-30

### Fixed

- `hyperref` was loaded with `allcolors=blue` but without `colorlinks`, so it
  drew a coloured annotation border around every cross-reference — invisible in
  print, visible on screen and in any rasterised preview. It now loads with
  `hidelinks`; the `\hypersetup` block says how to get coloured links back.
- `\enkeywords` printed a full-width colon after `Key Words`. Full width is
  right after 关键词 and wrong in an English abstract; it is now half width.

### Changed

- English is the default language of this repository, so the English documents
  no longer carry a language suffix: `docs/getting-started_en.md` and its four
  siblings are now `docs/getting-started.md` and so on. The `_zh.md` files keep
  theirs, and every cross-link has been updated.
- `README.md` gained the documentation table that only `README_zh.md` had, and
  both READMEs now link to each other.
- `examples/README.md` states, before anything else, that every name, number and
  result in the worked example is invented. The example also stamps its own
  `pdfsubject` with the same disclaimer, so a PDF that travels away from the
  repository still carries it.

## [1.1] - 2026-08-30

### Added

- `examples/demo/`, a complete worked thesis that exercises the class at a
  realistic density, and `docs/preview/`, the page images rendered from it by
  `docs/render.py`.
- `docs/`, five documents in English and Chinese: getting started, class
  options, command reference, customization and FAQ.
- `README_zh.md`, and this changelog.

### Fixed

- Missing Latin fonts no longer abort the run. `Times New Roman` falls back to
  `TeX Gyre Termes` and `Arial` to `TeX Gyre Heros`, each with a class warning,
  so the template compiles unchanged on Overleaf and on Linux.
- `\normalsize` restored the display skips but not the font size, because the
  redefinition dropped `\@setfontsize`. Body size and leading now come back
  correctly after `\small`, `\footnotesize` and friends.
- Removed `\setlength{\baselineskip}{20pt}` from the preamble, which had no
  effect: every font switch resets `\baselineskip`. The leading is now set
  where it belongs, in `\normalsize`.
- Added `%` at the end of definition lines throughout the class. Several macros,
  including `\keywords`, `\enkeywords` and the `quotation` environment, used to
  emit stray spaces.
- `\newlength` for the declaration-page indent is now allocated once in the
  preamble instead of inside `\@maketitle`.
- PDF metadata no longer describes the template: `pdfsubject` and the default
  `pdfkeywords` are gone, and `pdfcreator` is `ZhThesis` rather than a personal
  name. `pdftitle`, `pdfauthor` and `pdfkeywords` come from `\title`, `\author`
  and `\keywords`.
- `\addbibresource` and `\printbibliography` are both defined under `nobib` and
  `minimal`, so a document written for the full class still compiles there.
- `texs/03_strutural.tex` was misspelled; it is now `texs/03_structural.tex`.
- `main.tex` includes every chapter file in `texs/`; `02`–`06` and the
  appendices were shipped but never included.
- `main.tex` declares the database with `\addbibresource{references.bib}`. The
  previous `\bibliography{references.bib}` is the legacy BibTeX-era command and
  does not take a file extension under `biblatex`.
- Documentation said the project used BibTeX; the class has always loaded
  `biblatex` with `backend=biber`. The compile sequence is
  `xelatex → biber → xelatex → xelatex`.

### Changed

- Internal names use the `zhthesis@` prefix instead of the inherited
  `cthesis@`. No user-facing command, option or environment changed.
- All printed strings are defined in one block at the top of the class, together
  with the new cover labels `\zhthesis@cap@schoollabel` and friends, so the
  wording can be adapted without touching layout code.
- The class file is organised into nineteen numbered sections, listed in a
  comment block at the top, and indented with spaces throughout.
- PDF bookmarks are emitted before the corresponding `\section*` rather than
  inside its argument.
- `iftex` replaces the deprecated `ifxetex`.
- `references.bib` ships with one commented example entry.

### Removed

- A stray `{\sf}` group in the preamble, and the duplicated
  `minimal` → `nobib` implication.

## [1.0] - 2026-05-14

- First public release.
