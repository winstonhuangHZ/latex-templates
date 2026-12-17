"""Deterministic diagnostics; integration fixtures are compiled separately."""
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from audit_latex import document_layout_checks, float_audit, log_audit, read_aux, read_aux_tree
try:
    import pymupdf as fitz
except ImportError:
    try:
        import fitz
    except ImportError:
        fitz=None

class LogTests(unittest.TestCase):
    def test_severity_and_attribution(self):
        result=log_audit(r"""
This is XeTeX, Version 1
Overfull \hbox (2.1pt too wide) in paragraph at lines 23--25
Overfull \hbox (0.1pt too wide) in paragraph at lines 27--27
Underfull \vbox (badness 1500) has occurred while \output is active
Underfull \hbox (badness 9000) in paragraph at lines 32--34
LaTeX Warning: Reference `eq:none' on page 2 undefined on input line 51.
Package natbib Warning: Citation `none' on page 2 undefined on input line 51.
Missing character: There is no 題 in font Latin Modern Roman!
LaTeX Warning: Label(s) may have changed. Rerun to get cross-references right.
LaTeX Font Warning: Font shape `test' undefined
Output written on build/main.pdf (2 pages, 1000 bytes).
""")
        self.assertEqual(result["engine"],"xelatex")
        self.assertEqual(result["pages"],2)
        by_code=[(f["severity"],f["code"]) for f in result["findings"]]
        self.assertIn(("error","overfull-hbox"),by_code)
        self.assertIn(("review","overfull-hbox"),by_code)
        self.assertIn(("review","underfull-hbox"),by_code)
        self.assertNotIn(("review","underfull-vbox"),by_code)
        self.assertEqual(by_code.count(("error","unresolved-reference")),2)
        self.assertIn(("error","missing-glyph"),by_code)
        self.assertIn(("error","rerun-needed"),by_code)
        self.assertIn(("review","font-substitution"),by_code)
        self.assertEqual(result["findings"][0]["source_lines"],[23,25])

    def test_float_saturation_and_bibliography_failure(self):
        a=log_audit("! LaTeX Error: Too many unprocessed floats.\nNo pages of output.")
        self.assertEqual(a["findings"][0]["code"],"float-placement-failed")
        self.assertIsNone(a["pages"])
        b=log_audit("WARN - I didn't find a database entry for 'smith'",source="main.blg")
        self.assertEqual(b["findings"][0]["code"],"unresolved-reference")
        self.assertEqual(b["findings"][0]["log"],"main.blg")

    def test_nested_aux_labels(self):
        rows=read_aux(r"\newlabel{fig:test}{{2}{iv}{A {nested} caption}{figure.2}{}}")
        self.assertEqual(rows["fig:test"],{"number":"2","logical_page":"iv","anchor":"figure.2"})

    def test_include_aux_and_refuse_traversal_and_cycles(self):
        with tempfile.TemporaryDirectory() as temp:
            d=Path(temp); (d/"chapters").mkdir()
            (d/"main.aux").write_text(r"\@input{chapters/ch1.aux}"+"\n"+r"\@input{../other.aux}")
            (d/"chapters/ch1.aux").write_text(r"\newlabel{tab:codes}{{2}{5}{Codes}{table.2}{}}"+"\n"+r"\@input{main.aux}")
            labels, findings=read_aux_tree(d/"main.aux")
            self.assertEqual(labels["tab:codes"]["anchor"],"table.2")
            self.assertEqual({f["code"] for f in findings},{"aux-include-cycle","unsafe-aux-include"})

    def test_declared_layout_politely_flags_exceptions(self):
        r={"page_metrics":[{"page":1,"frame_pt":[0,0,600,800],"text_bounds_pt":[48,51,552,696],
                              "substantial_image_bounds_pt":[[25,100,600,500]]},
                             {"page":2,"frame_pt":[0,0,800,600],"text_bounds_pt":None}],
           "font_resource_page_counts":{"LMRoman-Regular":2}}
        out=document_layout_checks(r,{"expected_page_size_pt":[600,800],
                     "expected_content_x_pt":[45,555],"layout_exception_pages":[2],
                     "required_font_patterns":["CMU"]})
        self.assertEqual({f["code"] for f in out},{"expected-font-unseen","image_outside_expected_width"})


@unittest.skipUnless(fitz,"requires PyMuPDF")
class HeadingTests(unittest.TestCase):
    def test_stranded_heading_and_known_callout(self):
        with fitz.open() as doc:
            p=doc.new_page(width=612,height=792)
            p.insert_text((70,650),"Methods",fontsize=15)
            p=doc.new_page(width=612,height=792)
            p.insert_text((70,300),"Figure 1. Verified signal.",fontsize=12)
            doc.set_page_labels([{"startpage":0,"prefix":"","style":"D","firstpagenum":1}])
            labels=read_aux(r"""\newlabel{sec:test}{{1}{1}}
\newlabel{at:chart}{{1}{1}}
\newlabel{fig:chart}{{1}{2}}""")
            rows,findings=float_audit(doc,labels,{"headings":[{"label":"sec:test","text":"Methods"}],
               "floats":[{"label":"fig:chart","callout":"at:chart","max_lag_pages":0,
                          "caption_contains":"Verified signal"}]})
            self.assertEqual(rows[0]["callout_page"],1)
            self.assertEqual(rows[0]["page"],2)
            self.assertEqual({f["code"] for f in findings},{"float-drift","possible-orphan-heading"})

if __name__=="__main__":
    unittest.main()
