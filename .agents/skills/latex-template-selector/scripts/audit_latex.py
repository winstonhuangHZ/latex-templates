"""Inspect an existing LaTeX build; never runs TeX or edits its inputs."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


def issue(severity, code, message, **info):
    return dict(severity=severity, code=code, message=message, **info)


def log_audit(text, *, overfull_pt=1.0, underfull_badness=3000, source="log"):
    hits=[]
    engine=None
    for pattern,name in [(r"This is pdfTeX","pdflatex"),(r"This is XeTeX","xelatex"),(r"This is (?:LuaHBTeX|LuaTeX)","lualatex")]:
        if re.search(pattern,text,re.I):engine=name;break
    pages=None
    output=None
    for m in re.finditer(r"Output written on\s+(.+?)\s*\((\d+)\s+pages?\b",text,re.I|re.S):
        output=m[1].strip();pages=int(m[2])
    pending=False
    for n,line in enumerate(text.splitlines(),1):
        line=line.strip()
        find=lambda s,c,m,**kw: hits.append(issue(s,c,m,log=source,log_line=n,**kw))
        over=re.search(r"Overfull\s+\\([hv])box\s*\(([0-9.]+)pt\s+too\s+(?:wide|high)\)",line,re.I)
        under=re.search(r"Underfull\s+\\([hv])box\s*\(badness\s+(\d+)\)",line,re.I)
        location=re.search(r"(?:at lines?|on input line)\s+(\d+)(?:--(\d+))?",line,re.I)
        fields={"source_lines":[int(k) for k in location.groups() if k]} if location else {}
        if over:
            amount=float(over[2])
            find("error" if amount>=overfull_pt else "review",f"overfull-{over[1].lower()}box",line,overflow_pt=amount,**fields)
        elif under and int(under[2])>=underfull_badness:
            find("review",f"underfull-{under[1].lower()}box",line,badness=int(under[2]),**fields)
        elif re.search(r"Missing character:",line,re.I):
            find("error","missing-glyph",line)
        elif re.search(r"Float too large|Too many unprocessed floats|Float\(s\) lost|Float lost",line,re.I):
            find("error","float-placement-failed",line)
        elif re.search(r"Float specifier .*changed|Float too large",line,re.I):
            find("review","float-placement-changed",line)
        elif re.search(r"(?:undefined (?:references?|citations?)|(?:citation|reference)\s+.*\bundefined|didn.t find a database entry|did not find a database entry)",line,re.I):
            find("error","unresolved-reference",line,**fields)
        elif re.search(r"^(?:!\s|[A-Za-z0-9_. /-]+\.tex:\d+:\s*(?:LaTeX Error|Undefined control sequence)|ERROR\s+-)|Emergency stop|Fatal error occurred|No pages of output|^(?:LaTeX|Package \S+|Class \S+) Error:",line,re.I):
            find("error","compilation-error",line)
        elif re.search(r"Label\(s\) may have changed|Rerun to get|Please .*rerun|Please .*run Biber|Rerun LaTeX|rerunfilecheck Warning",line,re.I):
            pending=True
            find("error","rerun-needed",line)
        elif re.search(r"Font shape .+ undefined|Some font shapes were not available|substituted.*font|font.*substituted",line,re.I):
            find("review","font-substitution",line)
        elif re.search(r"multiply[- ]defined (?:labels?|references?)|Label .+ multiply defined|destination with the same identifier",line,re.I):
            find("error","duplicate-label",line)
    return {"engine":engine,"output":output,"pages":pages,"rerun_pending":pending,"findings":hits}


def groups(value):
    """Return raw top-level TeX groups, respecting escaped braces."""
    out=[];depth=0;start=0;escape=False
    for i,c in enumerate(value):
        if escape:
            escape=False
            continue
        if c=="\\":
            escape=True
            continue
        if c=="{":
            if depth==0:start=i+1
            depth+=1
        elif c=="}" and depth:
            depth-=1
            if depth==0:out.append(value[start:i])
    return out


def read_aux(text):
    labels={}
    for line in text.splitlines():
        m=re.match(r"\s*\\newlabel\{([^{}]+)\}(.*)",line)
        if not m:continue
        values=groups(m[2])
        fields=groups(values[0]) if values else []
        if len(fields)<2:continue
        labels[m[1]]={"number":fields[0],"logical_page":fields[1],"anchor":fields[3] if len(fields)>3 else None}
    return labels



def read_aux_tree(main, *, max_files=100, max_bytes=8_000_000):
    r"""Read label data from LaTeX \include files without following external paths."""
    main=Path(main).resolve()
    root=main.parent
    visited=set()
    active=set()
    labels={}
    findings=[]
    size=0

    def visit(path,depth=0):
        nonlocal size
        path=path.resolve()
        if path in active:
            findings.append(issue("review","aux-include-cycle",f"Ignored an auxiliary include cycle at {path.name}."))
            return
        if path in visited:
            return
        if not path.is_relative_to(root) or path.suffix.lower()!=".aux":
            findings.append(issue("review","unsafe-aux-include","Ignored auxiliary include outside the build directory."))
            return
        if depth>16 or len(visited)>=max_files:
            findings.append(issue("review","aux-read-limit","Auxiliary file depth or count exceeds the audit cap."))
            return
        if not path.is_file():
            findings.append(issue("review","missing-child-aux",f"Referenced auxiliary file is missing: {path.relative_to(root)}."))
            return
        size+=path.stat().st_size
        if size>max_bytes:
            findings.append(issue("review","aux-read-limit","Auxiliary text exceeds the audit byte cap."))
            return
        text=path.read_text(errors="replace")
        active.add(path);visited.add(path)
        for label,detail in read_aux(text).items():
            if label in labels and labels[label]!=detail:
                findings.append(issue("error","conflicting-aux-label",f"{label} has different targets in the auxiliary files."))
            else:
                labels[label]=detail
        for m in re.finditer(r"(?m)^\s*\\@input\s*\{([^{}\r\n]+)\}",text):
            name=m[1].strip()
            q=Path(name)
            if q.is_absolute() or ".." in q.parts or "\\" in name or ":" in name or q.suffix.lower()!=".aux":
                findings.append(issue("review","unsafe-aux-include","Ignored an absolute, traversal, or non-AUX auxiliary include."))
                continue
            candidate=root/q
            if not candidate.exists() and path.parent!=root:
                candidate=path.parent/q
            visit(candidate,depth+1)
        active.remove(path)
    visit(main)
    return labels,findings


def norm_text(value):
    return " ".join(re.findall(r"\w+",value.casefold(),flags=re.UNICODE))


def float_audit(document, labels, manifest):
    hits=[]
    records=[]
    names=document.resolve_names() if hasattr(document,"resolve_names") else {}
    printed={}
    for page in document:
        label=page.get_label()
        # A PDF with no PageLabels cannot safely map TeX page labels after frontmatter.
        if label:printed.setdefault(label,[]).append(page.number+1)

    def physical(label):
        data=labels.get(label)
        if not data:return None
        page=names.get(data.get("anchor"),{}).get("page")
        if isinstance(page,int) and 0<=page<len(document):return page+1
        candidates=printed.get(data["logical_page"],[])
        return candidates[0] if len(candidates)==1 else None

    for f in manifest.get("floats",[]):
        label=f["label"]
        page=physical(label)
        callout=f.get("callout")
        near=physical(callout) if callout else None
        information={"label":label,"page":page,"callout":callout,"callout_page":near}
        records.append(information)
        if label not in labels:
            hits.append(issue("error","missing-float-label",f"{label} was not emitted by LaTeX.",**information))
        elif page is None:
            hits.append(issue("review","unresolved-physical-page",f"Cannot independently map {label} to a physical PDF page. Enable hyperref or unambiguous PDF page labels.",**information))
        if callout and callout not in labels:
            hits.append(issue("error","missing-callout-label",f"First-callout label {callout} is missing.",**information))
        if page and near:
            delta=page-near
            information["drift_pages"]=delta
            if delta>f.get("max_lag_pages",2):
                hits.append(issue("review","float-drift",f"{label} lands {delta} pages after its first callout.",**information))
            if delta<0 and not f.get("allow_before",False):
                hits.append(issue("review","float-before-callout",f"{label} lands {-delta} pages before its first callout.",**information))
        elif callout in labels and near is None:
            hits.append(issue("review","unresolved-callout-page",f"Could not map {callout} to a physical PDF page.",**information))
        if page and f.get("caption_contains"):
            sample=norm_text(f["caption_contains"])
            words=norm_text(document[page-1].get_text())
            if not sample or sample not in words:
                hits.append(issue("review","caption-not-found-on-float-page",f"Could not find expected caption text on the float page: {f['caption_contains']}",**information))

    for h in manifest.get("headings",[]):
        page=physical(h["label"])
        if page is None:
            hits.append(issue("review","unresolved-heading-page",f"Cannot map {h['label']} to a physical PDF page.",label=h["label"]))
            continue
        p=document[page-1]
        text_lines=[]
        for block in p.get_text("dict",sort=True).get("blocks",[]):
            for line in block.get("lines",[]):
                value=norm_text(" ".join(s["text"] for s in line.get("spans",[])))
                if value:text_lines.append((fitz_rotated(p,line["bbox"]),value))
        target=norm_text(h["text"])
        indexed=[i for i,(_,v) in enumerate(text_lines) if target and target in v]
        if not indexed:
            hits.append(issue("review","heading-text-not-found",f"Could not match heading {h['text']} as a single line.",page=page,label=h["label"]))
            continue
        # Ignore running folios, headers and the bottom 30 pt. This is a review cue, not a semantic proof.
        i=next((i for i in indexed if text_lines[i][0][1]>36),indexed[0])
        box=text_lines[i][0]
        following=sum(
            b[1]>box[3]+0.4 and b[1]<p.rect.height-30 and len(v.split())>=3
            for b,v in text_lines[i+1:]
        )
        if following<h.get("min_body_lines",2) and box[1]>p.rect.height*.62:
            hits.append(issue("review","possible-orphan-heading",f"{h['text']} has only {following} apparent body lines below it.",page=page,label=h["label"]))
    return records,hits


def fitz_rotated(page,bbox):
    try:
        import pymupdf as fitz
    except ImportError:
        import fitz
    r=fitz.Rect(bbox)*page.rotation_matrix
    return tuple(r)


def document_layout_checks(pdf, policy):
    found=[]
    widths=policy.get("expected_content_x_pt")
    page_size=policy.get("expected_page_size_pt")
    exempt=set(policy.get("layout_exception_pages",[]))
    required=policy.get("required_font_patterns",[])
    resources=pdf.get("font_resource_page_counts",{})
    for pattern in required:
        if not any(re.search(pattern,font,re.I) for font in resources):
            found.append(issue("review","expected-font-unseen",f"No PDF font resource matches {pattern!r}.",available_fonts=sorted(resources)))
    for page in pdf.get("page_metrics",[]):
        n=page["page"]
        if n in exempt:
            continue
        frame=page["frame_pt"]
        w,h=frame[2]-frame[0],frame[3]-frame[1]
        if page_size and max(abs(w-page_size[0]),abs(h-page_size[1]))>3:
            found.append(issue("review","expected-page-size-mismatch","Page is not the declared size or orientation.",page=n,actual_pt=[w,h],expected_pt=page_size))
        if widths:
            for code,boxes in (("text_outside_expected_width",[page.get("text_bounds_pt")]),
                               ("image_outside_expected_width",page.get("substantial_image_bounds_pt",[]))):
                for bounds in boxes:
                    if bounds and (bounds[0]<widths[0]-2 or bounds[2]>widths[1]+2):
                        found.append(issue("review",code,"Rendered content extends beyond the supplied horizontal layout bounds.",page=n,bounds_pt=bounds,expected_x_pt=widths))
    return found


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--pdf",type=Path,required=True)
    p.add_argument("--log",type=Path,required=True,help="Final log from the same build")
    p.add_argument("--bib-log",type=Path,action="append",default=[])
    p.add_argument("--aux",type=Path,help="Root .aux file if checking labeled floats/headings")
    p.add_argument("--manifest",type=Path,help="JSON policy for specific floats and headings")
    p.add_argument("--expect-engine",choices=["pdflatex","xelatex","lualatex"])
    p.add_argument("--overfull-pt",type=float,default=1.0)
    p.add_argument("--underfull-badness",type=int,default=3000)
    p.add_argument("--strict",action="store_true",help="Fail on layout review items as well as hard errors")
    p.add_argument("--render-dir",type=Path,help="Write representative and flagged page renders")
    p.add_argument("--render-all",action="store_true",help="Write every rendered page, not only the review set")
    p.add_argument("--compare",type=Path,help="Prior JSON audition from a different engine or revision")
    p.add_argument("--json",type=Path,dest="json_out",help="Save all structured evidence to a file")
    a=p.parse_args(argv)
    if a.render_all and not a.render_dir:p.error("--render-all requires --render-dir")
    if a.overfull_pt<0 or not 0<=a.underfull_badness<=10000:p.error("thresholds must be nonnegative, and TeX badness <= 10000")
    if a.manifest and not a.aux:
        opt=json.loads(a.manifest.read_text()) if a.manifest.is_file() else {}
        if opt.get("floats") or opt.get("headings"):p.error("float or heading manifest requires --aux")
    for x in [a.pdf,a.log,a.aux,a.manifest,a.compare,*a.bib_log]:
        if x is not None and not x.is_file():p.error(f"missing input: {x}")
    log=log_audit(a.log.read_text(errors="replace"),overfull_pt=a.overfull_pt,underfull_badness=a.underfull_badness,source=a.log.name)
    findings=log.pop("findings")
    if not log["pages"]:
        findings.append(issue("error","no-final-output","Final log does not record a successful nonempty TeX output."))
    if a.expect_engine and log["engine"]!=a.expect_engine:
        findings.append(issue("error","wrong-engine",f"Expected {a.expect_engine}; log reports {log['engine'] or 'unknown'}."))
    if log["output"] and Path(log["output"]).stem != a.pdf.stem:
        findings.append(issue("review","output-name-mismatch","PDF basename differs from the final TeX output name."))
    if a.pdf.stat().st_mtime < a.log.stat().st_mtime-10:
        findings.append(issue("review","possible-stale-pdf","PDF predates the final log by more than ten seconds. Check they are from the same run."))
    for b in a.bib_log:
        findings.extend(log_audit(b.read_text(errors="replace"),source=b.name)["findings"])

    from pdf_audit import inspect_pdf,render_review_pages
    try:
        pdf=inspect_pdf(a.pdf,tolerance=1.5)
    except Exception as e:
        p.exit(2,f"PDF inspection could not complete: {e}\n")
    manifest=json.loads(a.manifest.read_text()) if a.manifest else {}
    blanks=set(manifest.get("intentional_blank_pages",[]))
    for finding in pdf.pop("findings",[]):
        if finding.get("page") in blanks and any(x in finding.get("code","") for x in ("empty","blank","sparse","whitespace")):
            continue
        findings.append(finding)
    if log["pages"] and pdf["pages"]!=log["pages"]:
        findings.append(issue("error","page-count-mismatch",f"PDF has {pdf['pages']} pages; final log accounts for {log['pages']}."))
    float_rows=[]
    if a.aux:
        labels, aux_findings=read_aux_tree(a.aux)
        findings.extend(aux_findings)
        try:
            import pymupdf as fitz
        except ImportError:
            import fitz
        with fitz.open(a.pdf) as doc:
            float_rows, extra=float_audit(doc,labels,manifest)
            findings.extend(extra)
    findings.extend(document_layout_checks(pdf,manifest))
    if a.compare:
        prior=json.loads(a.compare.read_text())
        if prior["pdf"]["pages"]!=pdf["pages"]:
            findings.append(issue("review","pagination-changed",f"Previous audition: {prior['pdf']['pages']} pages; current: {pdf['pages']}. Retest affected page breaks."))
    if a.render_dir:
        pdf["renders"]=render_review_pages(a.pdf,a.render_dir,findings,all_pages=a.render_all)
    result={"schema":1,"pdf_sha256":digest(a.pdf),"log_sha256":digest(a.log),"build":log,"pdf":pdf,
            "manifest_checked":bool(a.manifest),"floats":float_rows,"findings":findings}
    if a.json_out:
        a.json_out.parent.mkdir(parents=True,exist_ok=True)
        a.json_out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    for f in findings:
        where=(" page "+str(f["page"])) if f.get("page") else (" "+f["log"]+":"+str(f["log_line"])) if f.get("log") else ""
        print(f"{f['severity'].upper()} {f['code']}{where}: {f['message']}")
    errors=sum(f["severity"]=="error" for f in findings)
    reviews=sum(f["severity"]=="review" for f in findings)
    print(f"{pdf['pages']} rendered pages; engine {log['engine'] or 'unknown'}; {len(float_rows)} declared floats; {errors} errors, {reviews} review items.")
    if not a.manifest:
        print("No callout/heading manifest supplied. Relative float placement and semantic heading checks were not run.")
    print("Visually inspect the flagged and representative rendered pages; a clean machine result is not visual approval.")
    return int(bool(errors or (a.strict and reviews)))


if __name__=="__main__":
    sys.exit(main())
