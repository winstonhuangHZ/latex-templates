#!/usr/bin/env python3
"""Regenerate the images used by the README.

Compiles `examples/demo` with XeLaTeX, rasterises the pages that the README
shows, and builds the two showcase cards:

    docs/preview/page-01-cover.png       and the other five page previews
    docs/brand/showcase.png              1280 x 720, for a 16:9 slot
    docs/brand/showcase-social.png       1280 x 640, GitHub social preview

Both cards are rendered from `docs/brand/showcase.template.html` in headless
Chromium, over the real compiled pages — not over a mock-up. Change the
template to change the design.

Requirements:

    XeLaTeX with ctex, xeCJK and zhnumber   (TeX Live full, MacTeX, MiKTeX)
    pdftoppm                                (poppler-utils)
    pip install playwright pillow && playwright install chromium

Fonts. The class asks for Times New Roman, Arial and STZhongsong, and ctex asks
for the Chinese faces of whichever fontset it detects. On a machine that has
them — a Windows machine with Office installed, which is what this template is
written for — nothing needs doing. On a machine that does not, XeLaTeX will
either stop or silently substitute, and the rendered pages will not show the
typography a real user gets. Install the fonts, or accept that the previews are
approximate and say so where you publish them.

Run from anywhere:

    python docs/render.py
"""

from __future__ import annotations

import asyncio
import functools
import http.server
import shutil
import socketserver
import subprocess
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "examples" / "demo"
BUILD = DEMO / "build"
PREVIEW = ROOT / "docs" / "preview"
BRAND = ROOT / "docs" / "brand"
PORT = 8913

# Page number in the compiled example -> preview file name. Chosen to show one
# of each thing the class does, not simply the first six pages.
PAGES = {
    1:  "page-01-cover",        # 封面
    2:  "page-02-declaration",  # 原创性声明与版权授权
    3:  "page-03-abstract",     # 中文摘要与关键词
    5:  "page-05-contents",     # 目录
    9:  "page-09-figure",       # 三级标题、表格、插图
    10: "page-10-algorithm",    # 公式编号与 algorithm2e
}
# The pages the showcase card is built from, back to front. A thesis is a long
# document, so the card shows a fan of them rather than a single sheet: contents,
# then two body pages, with the densest page in front.
CARD_PAGES = [5, 9, 10, 12]

PREVIEW_WIDTH = 800     # px; A4 at this width is 800 x 1131
CARD_SIZES = {"showcase": (1280, 720), "showcase-social": (1280, 640)}

WORDMARK = "ZhThesis"
EXPANSION = ("<b>ZhThesis</b> — a LaTeX document class for the Chinese "
             "undergraduate thesis: cover, declarations, bilingual abstract, "
             "numbered chapters.")
META = ("XeLaTeX <i>/</i> 中文学位论文 <i>/</i> GB/T 7714 参考文献 "
        "<i>/</i> Overleaf 可用")


def run(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)


def compile_demo() -> Path:
    BUILD.mkdir(parents=True, exist_ok=True)
    (BUILD / "texs").mkdir(exist_ok=True)
    env = {"TEXINPUTS": f".:{ROOT}:"}
    import os
    env = {**os.environ, **env}
    for _ in range(3):        # three passes: toc, then cross-references
        run(["xelatex", "-interaction=nonstopmode", "-output-directory=build",
             "main.tex"], cwd=DEMO, env=env, stdout=subprocess.DEVNULL)
    return BUILD / "main.pdf"


def rasterise(pdf: Path) -> None:
    PREVIEW.mkdir(parents=True, exist_ok=True)
    tmp = BUILD / "png"
    tmp.mkdir(exist_ok=True)
    jobs = [(page, name) for page, name in PAGES.items()]
    jobs += [(page, f"card-{i}") for i, page in enumerate(CARD_PAGES)]
    for page, name in jobs:
        run(["pdftoppm", "-png", "-scale-to-x", str(PREVIEW_WIDTH), "-scale-to-y", "-1",
             "-f", str(page), "-l", str(page), "-singlefile", str(pdf), str(tmp / name)])
    for name in PAGES.values():
        shutil.move(tmp / f"{name}.png", PREVIEW / f"{name}.png")


def page_stack(page_w: int) -> tuple[str, str]:
    """CSS and markup for the fan of pages on the right of the card.

    Index 0 is the back of the stack. Each page steps right by a fixed fraction
    of its own width, gains opacity and loses lift, so the frontmost page is the
    one the eye lands on and the ones behind it read as depth rather than as
    separate images.
    """
    n = len(CARD_PAGES)
    step = 0.255                      # of a page width, per page
    total = step * (n - 1)
    rules, nodes = [], []
    for i in range(n):
        front = i == n - 1
        left = round(page_w * (step * i))
        opacity = round(0.56 + 0.44 * (i / (n - 1)), 3) if n > 1 else 1.0
        lift = round(30 * (1 - i / (n - 1))) if n > 1 else 0
        shadow = ("0 30px 70px rgba(0, 0, 0, 0.62)" if front
                  else f"0 18px 44px rgba(0, 0, 0, {0.34 + 0.04 * i:.2f})")
        rules.append(
            f"  .page--{i} {{ left: {left}px; opacity: {opacity}; "
            f"transform: translateY({lift}px); box-shadow: {shadow}; z-index: {i}; }}"
        )
        nodes.append(f'      <div class="page page--{i}">'
                     f'<img src="_card-{i}.png" alt=""></div>')
    # The stack is wider than one page; centre it in the stage.
    rules.append(f"  .pages {{ margin-left: {-round(page_w * total / 2)}px; }}")
    return "\n".join(rules), "\n".join(nodes)


def serve(directory: Path, port: int):
    handler = functools.partial(http.server.SimpleHTTPRequestHandler,
                                directory=str(directory))

    class Server(socketserver.TCPServer):
        allow_reuse_address = True

    httpd = Server(("127.0.0.1", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


async def build_cards() -> None:
    from playwright.async_api import async_playwright

    BRAND.mkdir(parents=True, exist_ok=True)
    for i in range(len(CARD_PAGES)):
        shutil.copy(BUILD / "png" / f"card-{i}.png", BRAND / f"_card-{i}.png")

    template = (BRAND / "showcase.template.html").read_text(encoding="utf-8")
    httpd = serve(BRAND, PORT)
    try:
        async with async_playwright() as playwright:
            browser = await playwright.chromium.launch()
            for stem, (width, height) in CARD_SIZES.items():
                stage_h = height - 176
                page_h = round(stage_h * 0.98)
                page_w = round(page_h * 0.7071)     # A4
                rules, nodes = page_stack(page_w)
                html = (template
                        .replace("__W__", str(width)).replace("__H__", str(height))
                        .replace("__WORDMARK__", WORDMARK)
                        .replace("__EXPANSION__", EXPANSION)
                        .replace("__META__", META)
                        .replace("__PH__", str(stage_h))
                        .replace("__PGH__", str(page_h))
                        .replace("__PW__", str(page_w))
                        .replace("__PAGE_RULES__", rules)
                        .replace("__PAGE_NODES__", nodes))
                html_file = BRAND / f"_{stem}.html"
                html_file.write_text(html, encoding="utf-8")
                context = await browser.new_context(
                    viewport={"width": width, "height": height}, device_scale_factor=2)
                page = await context.new_page()
                await page.goto(f"http://127.0.0.1:{PORT}/{html_file.name}",
                                wait_until="networkidle")
                await page.wait_for_timeout(400)
                await page.screenshot(path=BRAND / f"{stem}.png")
                await context.close()
                print("wrote", BRAND / f"{stem}.png")
            await browser.close()
    finally:
        httpd.shutdown()
    for leftover in list(BRAND.glob("_*.html")) + list(BRAND.glob("_*.png")):
        leftover.unlink()




def main() -> None:
    pdf = compile_demo()
    rasterise(pdf)
    asyncio.run(build_cards())
    print("done")


if __name__ == "__main__":
    main()
