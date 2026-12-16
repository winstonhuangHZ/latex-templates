"""Self-contained PDF geometry cases; generated in a temporary directory."""
import json
import tempfile
import unittest
from pathlib import Path

try:
    import pymupdf as fitz
except ImportError:
    try:
        import fitz
    except ImportError:
        fitz = None
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from pdf_audit import inspect_pdf


@unittest.skipUnless(fitz is not None, "requires PyMuPDF")
class GeometryTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.pdf = self.root / "case.pdf"

    def test_crop_box_rotation_and_previews(self):
        with fitz.open() as doc:
            page = doc.new_page(width=200, height=220)
            page.insert_text((140, 100), "deliberate clipping", fontsize=16)
            page.insert_text((270, 95), "wholly outside", fontsize=16)
            page.draw_rect(fitz.Rect(130, 125, 203, 182), color=None, fill=(.9, .9, .9))
            page.set_cropbox(fitz.Rect(20, 20, 180, 200))
            page.set_rotation(90)
            # The blank page is reported for review, not as an error.
            doc.new_page(width=200, height=220)
            doc.save(self.pdf)
        before = self.pdf.read_bytes()
        out = self.root / "rendered"
        r = inspect_pdf(self.pdf, output_dir=out)
        self.assertEqual(before, self.pdf.read_bytes())
        self.assertEqual(r["pages"], 2)
        self.assertEqual(r["page_metrics"][0]["frame_pt"], [0, 0, 160, 180])
        codes = {(f["page"], f["code"]): f for f in r["findings"]}
        cut = codes[(1, "text_crosses_cropbox")]
        self.assertEqual(cut["severity"], "error")
        self.assertGreater(cut["details"]["examples"][0]["overflow_pt"]["right"], 30)
        self.assertEqual(codes[(1, "text_outside_cropbox")]["severity"], "review")
        self.assertEqual(codes[(1, "graphic_crosses_cropbox")]["severity"], "review")
        self.assertEqual(codes[(2, "blank_page")]["severity"], "review")
        self.assertEqual(codes[(2, "page_size_change")]["severity"], "review")
        self.assertEqual({p["page"] for p in r["renders"]}, {1, 2})
        self.assertTrue(all((out / p["path"]).is_file() for p in r["renders"]))
        self.assertEqual(json.loads(json.dumps(r)), r)

    def test_reference_based_whitespace(self):
        with fitz.open() as doc:
            for i in range(7):
                page = doc.new_page(width=380, height=540)
                if i == 2:
                    page.insert_text((32, 65), "Section title", fontsize=11)
                    continue
                lines = range(65, 465, 25) if i != 3 else range(65, 153, 16)
                for y in lines:
                    page.insert_text((32, y), "A meaningful line in the fixture " * 2, fontsize=11)
            doc.save(self.pdf)
        r = inspect_pdf(self.pdf)
        f = {(x["page"], x["code"]) for x in r["findings"]}
        self.assertIn((3, "sparse_page"), f)
        self.assertIn((4, "large_whitespace_band"), f)
        self.assertEqual(set(r["font_resource_page_counts"]), {"Helvetica"})
        self.assertFalse(any(x["severity"] == "error" for x in r["findings"]))

    def test_tolerance(self):
        with fitz.open() as doc:
            p = doc.new_page(width=150, height=180)
            p.insert_text((125, 55), "x", fontsize=12)
            p.set_cropbox(fitz.Rect(0, 0, 131, 180))
            doc.save(self.pdf)
        self.assertFalse(any(f["code"] == "text_crosses_cropbox" for f in inspect_pdf(self.pdf)["findings"]))


if __name__ == "__main__":
    unittest.main()
