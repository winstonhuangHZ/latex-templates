#!/usr/bin/env python3
"""Read-only geometry audit for a compiled PDF (requires PyMuPDF).

The coordinates are unrotated, CropBox-relative PDF points, top left origin.
Findings are triage estimates, not a replacement for inspecting rendered pages.
"""
from __future__ import annotations

import argparse
import json
import math
from collections import Counter
from pathlib import Path
import re
from statistics import median

_TEXT = {"fill-text", "stroke-text"}
_ART = {"fill-path", "stroke-path", "fill-image", "fill-shade"}
_LIMITATIONS = [
    "CropBox checks compare painted-text bounding boxes, not pixel-perfect glyph masks. "
    "Intentional clipping, PDF clipping paths, covered marks and transparency may require visual review.",
    "Figures and paths may intentionally bleed; the audit does not declare their CropBox overflow an error.",
    "Intentional blanks, front matter, chapter openings and sparse slides may all be legitimate.",
    "Text/figure overlaps are not inferred: table cells, accents, overlays and diagram labels can overlap intentionally.",
    "PDF geometry does not reveal semantic reading order, heading keep-with-next, visual contrast, or whether content is missing.",
    "Font lists are PDF resource names, not typography conformance; a resource need not be painted. A whitespace estimate excludes outer running-header/footer bands.",
]


def _rounded(rect):
    return [round(v, 2) for v in rect]


def _rect(fitz, bbox):
    if not all(math.isfinite(v) and abs(v) < 1e8 for v in bbox):
        return None
    r = fitz.Rect(bbox)
    return r if r.is_valid and not r.is_empty else None


def _overflow(rect, frame):
    return {
        side: round(delta, 3)
        for side, delta in (
            ("left", frame.x0 - rect.x0), ("top", frame.y0 - rect.y0),
            ("right", rect.x1 - frame.x1), ("bottom", rect.y1 - frame.y1),
        )
        if delta > 0
    }


def _central_whitespace(frame, intervals):
    lo, hi = frame.y0 + frame.height * .10, frame.y1 - frame.height * .10
    cursor, best = lo, (lo, lo)
    for start, end in sorted(intervals):
        start, end = max(start, lo), min(end, hi)
        if start >= end:
            continue
        if start - cursor > best[1] - best[0]:
            best = cursor, start
        cursor = max(end, cursor)
    if hi - cursor > best[1] - best[0]:
        best = cursor, hi
    return dict(y_range_pt=_rounded(best), page_height_fraction=round((best[1] - best[0]) / frame.height, 4))


def _find(severity, code, page, message, **details):
    return dict(severity=severity, code=code, page=page, message=message, details=details)


def _render(doc, output_dir, findings, fitz, all_pages=False):
    # Keep the review set bounded even when the entire book is flagged.
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    pages = len(doc)
    findings_by_page = {f["page"]: 0 for f in findings if isinstance(f.get("page"), int) and 1 <= f["page"] <= pages}
    for f in findings:
        if f.get("page") in findings_by_page and f["severity"] == "error":
            findings_by_page[f["page"]] = 1
    flagged = sorted(findings_by_page, key=lambda n: (-findings_by_page[n], n))
    picked = range(1, pages+1) if all_pages else sorted(set([1, (pages + 1) // 2, pages] + flagged[:9]))
    renders = []
    for n in picked:
        page = doc[n - 1]
        scale = min(2, 1250 / max(page.rect.width, page.rect.height))
        file = directory / f"page-{n:04d}.png"
        page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False, annots=False).save(file)
        renders.append({"page": n, "path": file.name})
    return renders


def render_review_pages(path, output_dir, findings, *, all_pages=False):
    """Render first/middle/last and bounded flagged pages without annotations."""
    try:
        import pymupdf as fitz
    except ImportError:
        import fitz
    with fitz.open(path) as doc:
        return _render(doc, output_dir, findings, fitz, all_pages=all_pages)


def inspect_pdf(path, *, tolerance=1.5, output_dir=None):
    """Return JSON-ready findings. Supply output_dir to render selected PNG previews."""
    if not math.isfinite(tolerance) or tolerance < 0:
        raise ValueError("tolerance must be finite and nonnegative")
    try:
        import pymupdf as fitz
    except ImportError:
        try:
            import fitz
        except ImportError as exc:
            raise RuntimeError("Install PyMuPDF to inspect compiled PDFs") from exc
    metrics, findings, font_pages = [], [], Counter()
    with fitz.open(path) as doc:
        if not doc.is_pdf or doc.needs_pass or len(doc) < 1:
            raise ValueError("Expected a readable, non-empty, unencrypted PDF")
        for n, page in enumerate(doc, 1):
            frame = page.rect * page.derotation_matrix
            crop = page.cropbox
            text_region = None
            art_fraction = 0
            art_areas = []
            crossing, outside, crossed_art, occupied_bands = [], [], [], []
            counts = Counter()
            substantial_images=[]
            for seqno, (kind, bbox, *_) in enumerate(page.get_bboxlog()):
                if kind not in _TEXT and kind not in _ART:
                    continue  # Includes invisible OCR and interactive annotations.
                r = _rect(fitz, bbox)
                if r is None:
                    continue
                inside = r & frame
                if kind in _TEXT:
                    if not inside.is_empty:
                        counts[kind] += 1
                        occupied_bands.append((inside.y0, inside.y1))
                        text_region = fitz.Rect(inside) if text_region is None else text_region | inside
                    excess = _overflow(r, frame)
                    if max(excess.values(), default=0) > tolerance:
                        evidence = {
                            "paint_index": seqno,
                            "kind": kind,
                            "bbox_pt": _rounded(r),
                            "overflow_pt": excess,
                        }
                        (outside if inside.is_empty else crossing).append(evidence)
                elif not inside.is_empty:
                    counts[kind] += 1
                    frac = inside.get_area() / max(1, frame.get_area())
                    # Page-wide artwork is usually a background; a page-wide image
                    # can instead be scanned content and is counted as artwork.
                    if kind == "fill-image" and .035 <= frac < .92:
                        substantial_images.append(_rounded(r))
                    if kind == "fill-image" or frac < 0.92:
                        art_fraction = max(art_fraction, frac)
                        art_areas.append(frac)
                        if frac >= .02:
                            occupied_bands.append((inside.y0, inside.y1))
                        excess = _overflow(r, frame)
                        if kind in {"fill-path", "fill-image", "fill-shade"} and frac >= .035 and max(excess.values(), default=0) > max(tolerance, 3):
                            crossed_art.append(dict(
                                paint_index=seqno, kind=kind, bbox_pt=_rounded(r), overflow_pt=excess
                            ))
            # Only numeric evidence, not snippets: the report is easier to share.
            visible_words = sum(
                1 for x0, y0, x1, y1, word, *_ in page.get_text("words")
                if word.strip() and not (fitz.Rect(x0, y0, x1, y1) & frame).is_empty
            )
            visible_text_marks = sum(counts[k] for k in _TEXT)
            graphics_likely = art_fraction >= 0.07 or sum(art_areas) >= 0.18
            fonts = sorted({re.sub(r"^[A-Z]{6}\+", "", str(f[3])) for f in page.get_fonts()})
            font_pages.update(fonts)
            whitespace = _central_whitespace(frame, occupied_bands)
            metrics.append(dict(
                page=n, rotation=page.rotation, crop_box_pt=_rounded(crop),
                frame_pt=_rounded(frame),
                word_count_estimate=visible_words,
                text_bounds_pt=_rounded(text_region) if text_region is not None else None,
                visible_paint_operations=dict(counts), graphics_likely=graphics_likely,
                max_graphic_box_page_fraction=round(art_fraction, 4),
                central_whitespace=whitespace, page_font_resources=fonts, substantial_image_bounds_pt=substantial_images[:50],
            ))
            details = dict(frame_pt=_rounded(frame), crop_box_pt=_rounded(crop), tolerance_pt=tolerance)
            if crossing:
                findings.append(_find(
                    "error", "text_crosses_cropbox", n,
                    f"{len(crossing)} painted text bounding box(es) cross the visible page boundary.",
                    count=len(crossing), examples=crossing[:12], **details,
                ))
            if outside:
                findings.append(_find(
                    "review", "text_outside_cropbox", n,
                    f"{len(outside)} painted text bounding box(es) are wholly outside the visible page; check for deliberate trim-area content.",
                    count=len(outside), examples=outside[:12], **details,
                ))
            if crossed_art:
                findings.append(_find(
                    "review", "graphic_crosses_cropbox", n,
                    "A large graphic crosses the visible page boundary; confirm that it is an intended bleed or crop.",
                    count=len(crossed_art), examples=crossed_art[:12], **details,
                ))
            if len(metrics) > 1:
                prev = metrics[-2]["frame_pt"]
                if max(abs(frame.width - (prev[2] - prev[0])), abs(frame.height - (prev[3] - prev[1]))) > max(5, tolerance):
                    findings.append(_find(
                        "review", "page_size_change", n,
                        "Visible page dimensions differ from the preceding page; verify intended format.",
                        previous_page=n-1, previous_frame_pt=prev, frame_pt=_rounded(frame)
                    ))
            if not counts and not visible_words and not visible_text_marks:
                findings.append(_find(
                    "review", "blank_page", n,
                    "The page has no visible painted text or graphics; confirm that the blank is intentional.",
                    word_count_estimate=0,
                ))
        reference_counts = [p["word_count_estimate"] for p in metrics if p["word_count_estimate"] >= 24]
        typical = median(reference_counts) if len(reference_counts) >= 3 else 0
        if typical:
            threshold = min(60, typical * 0.15)
            for p in metrics:
                words = p["word_count_estimate"]
                if (p["visible_paint_operations"] and words < threshold and not p["graphics_likely"]):
                    findings.append(_find(
                        "review", "sparse_page", p["page"],
                        "This page is unusually sparse relative to text-rich pages; check for an intended opener or a pagination problem.",
                        word_count_estimate=words, reference_median=typical,
                        threshold=round(threshold, 1), text_bounds_pt=p["text_bounds_pt"],
                    ))
        gap_refs = [p["central_whitespace"]["page_height_fraction"] for p in metrics if p["word_count_estimate"] >= 36]
        if len(gap_refs) >= 5:
            typical_gap = median(gap_refs)
            threshold_gap = max(.32, typical_gap + .20)
            for p in metrics[1:-1]:
                gap = p["central_whitespace"]
                if p["word_count_estimate"] >= max(24, typical * .15) and gap["page_height_fraction"] >= threshold_gap:
                    findings.append(_find(
                        "review", "large_whitespace_band", p["page"],
                        "A large horizontal band is free of detected text or substantial artwork; check for a forced break or intended spacing.",
                        **gap, reference_median=round(typical_gap, 4),
                    ))
        findings.sort(key=lambda x: (x["page"], x["severity"], x["code"]))
        result = dict(pages=len(doc), findings=findings, page_metrics=metrics, font_resource_page_counts=dict(sorted(font_pages.items())), limitations=_LIMITATIONS[:])
        if output_dir is not None:
            result["renders"] = _render(doc, output_dir, findings, fitz)
        return result


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pdf", type=Path)
    p.add_argument("--tolerance", type=float, default=1.5, metavar="PT")
    p.add_argument("--output-dir", type=Path, help="Write bounded first/middle/last/flagged PNG previews")
    args = p.parse_args(argv)
    try:
        result = inspect_pdf(args.pdf, tolerance=args.tolerance, output_dir=args.output_dir)
    except (OSError, RuntimeError, ValueError) as exc:
        p.exit(2, f"PDF audit failed: {exc}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if any(f["severity"] == "error" for f in result["findings"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
