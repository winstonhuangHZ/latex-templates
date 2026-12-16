"""Offline shortlist for the bundled template index. Does not build or fetch files."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import unicodedata

INDEX = Path(__file__).resolve().parents[1] / "references" / "template-index.json"
JOURNAL_INDEX = INDEX.with_name("journal-index.json")
OCW_INDEX = INDEX.with_name("ocw-index.json")
OCW_KINDS = ("source", "textbook", "handout", "assignment", "solution", "guide")
ENGINES = ("pdflatex", "xelatex", "lualatex")
STOP = {"a", "an", "and", "for", "in", "of", "the", "to", "use", "with", "template", "latex"}


def terms(text):
    cleaned = "".join(ch for ch in unicodedata.normalize("NFKD", text.casefold())
                      if not unicodedata.combining(ch))
    words = set(re.findall(r"[a-z0-9]+", cleaned)) - STOP
    for chunk in re.findall(r"[\u3400-\u9fff]+", cleaned):
        words.update([chunk] if len(chunk) < 2 else [chunk[i:i+2] for i in range(len(chunk)-1)])
    return words


def recommend(rows, query="", category=None, engines=(), verified_only=False,
              limit=5, template_id=None):
    query_terms = terms(query)
    matches = []
    for row in rows:
        if template_id and row["id"] != template_id:
            continue
        if category and not terms(category) <= terms(row["category"]):
            continue
        variants = row["variants"]
        if engines or verified_only:
            variants = [
                v for v in variants
                if set(engines) <= {e.casefold() for e in v["engines"]}
                and (not verified_only or v["verified"])
            ]
            if not variants:
                continue
        by_field = [(6, row["title"] + " " + row["id"]),
                    (3, row["summary"] + " " + row["when"]),
                    (2, row["category"]),
                    (1, row["look"])]
        score = sum(weight * len(query_terms & terms(field)) for weight, field in by_field)
        if query_terms and score == 0 and not template_id:
            continue
        if query_terms:
            score += 2 * max(0, len(query_terms & terms(" ".join(f for _, f in by_field))) - 1)
        matches.append((score, row["collection"] == "curated", row["title"].casefold(),
                        {**row, "variants": variants}))
    matches.sort(key=lambda x: (-x[0], -int(x[1]), x[2]))
    return [x[3] for x in matches[:limit]]


def journal_key(text):
    """Match full names/aliases without letting generic words select a journal."""
    normalized = "".join(ch for ch in unicodedata.normalize("NFKD", text.casefold())
                         if not unicodedata.combining(ch))
    return re.sub(r"[\W_]+", " ", normalized, flags=re.UNICODE).strip().removeprefix("the ")


def journal_results(rows, name, sector=None, official_only=False, limit=5):
    key = journal_key(name)
    lookup = []
    for r in rows:
        names = [r["id"], r["title"], *r["aliases"]]
        if key and not any(journal_key(n) == key for n in names):
            continue
        if sector and not terms(sector) <= terms(r["sector"]):
            continue
        if official_only and r["status"] != "official-template":
            continue
        lookup.append(r)
    return lookup[:limit]


def ocw_results(rows, query="", kind=None, limit=5):
    """Return ranked courses with matching downloaded materials, not outbound listings."""
    words=terms(query)
    matches=[]
    for row in rows:
        files=[f for f in row["files"] if not kind or f["kind"]==kind]
        if not files:
            continue
        course=terms(row["course"]+" "+row["title"]+" "+row["id"])
        descriptions=terms(" ".join(row[k] for k in ("description","when","look")))
        types=terms(" ".join(f["title"]+" "+f["kind"] for f in files))
        score=6*len(words&course)+3*len(words&descriptions)+2*len(words&types)
        if words and score==0:
            continue
        matches.append((score,row["course"],{**row,"files":files}))
    matches.sort(key=lambda x:(-x[0],x[1]))
    return [x[2] for x in matches[:limit]]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("query", nargs="?", default="", help="Brief keywords or Chinese text")
    p.add_argument("--id", dest="template_id", help="Exact index ID")
    p.add_argument("--journal", nargs="?", const="", help="Exact journal name, ID, or alias; omit value to browse")
    p.add_argument("--sector", help="Words from the publication sector (journal mode)")
    p.add_argument("--official-only", action="store_true", help="Exclude guidance-only records (journal mode)")
    p.add_argument("--ocw", nargs="?", const="", help="Search downloaded MIT OpenCourseWare materials")
    p.add_argument("--kind", choices=OCW_KINDS, help="Filter actual files returned (OCW mode)")
    p.add_argument("--category", help="Words from the document category")
    p.add_argument("--engine", type=str.casefold, choices=ENGINES, action="append", default=[],
                   help="Repeat to require every selected engine in one variant")
    p.add_argument("--verified-only", action="store_true", help="Require a local smoke-tested variant")
    p.add_argument("--limit", type=int, default=5)
    args = p.parse_args()
    if not 1 <= args.limit <= 20:
        p.error("--limit must be between 1 and 20; read the index for the full corpus")
    if args.ocw is not None:
        if args.journal is not None or args.query or args.template_id or args.category or args.engine or args.verified_only or args.sector or args.official_only:
            p.error("--ocw is a separate lookup; use only --kind and --limit with it")
        index=json.loads(OCW_INDEX.read_text(encoding="utf-8"))
        courses=ocw_results(index["courses"],args.ocw,args.kind,args.limit)
        print(json.dumps({"publisher":index["publisher"],"courses":courses},ensure_ascii=False,indent=2))
        return
    if args.kind:
        p.error("--kind requires --ocw")
    if args.journal is not None:
        if args.query or args.template_id or args.category or args.engine or args.verified_only:
            p.error("--journal uses publication evidence, not generic template or local-build filters")
        index = json.loads(JOURNAL_INDEX.read_text(encoding="utf-8"))
        rows = journal_results(index["records"], args.journal, args.sector, args.official_only, args.limit)
        print(json.dumps({"checked_on": index["checked_on"], "records": rows}, ensure_ascii=False, indent=2))
        return
    if args.sector or args.official_only:
        p.error("--sector and --official-only require --journal")
    items = json.loads(INDEX.read_text(encoding="utf-8"))["templates"]
    results = recommend(items, args.query, args.category, args.engine,
                        args.verified_only, args.limit, args.template_id)
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
