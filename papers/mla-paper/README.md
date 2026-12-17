# MLA Format Paper

MLA 9th edition paper: US Letter, 1-inch margins, 12pt Times-like font, double-spaced, surname and page number top right, no title page, and a hand-written Works Cited page.

## Edit

Everything is in `main.tex`:

- Change the surname in the `\fancyhead[R]` line (running header).
- `\mlaheading{name}{instructor}{course}{date}` for the heading block (date as day Month year).
- `\mlatitle{title}` for the centred plain-case title.
- Replace the sample paragraphs with your essay; cite as `(Author page)`.
- `\workscited` starts the Works Cited page; add one `\workentry{...}` per source, in alphabetical order.

## Compile

```sh
pdflatex main.tex
```

Uses only standard TeX Live packages (newtx, geometry, setspace, fancyhdr, microtype).
