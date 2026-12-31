#!/usr/bin/env python3
"""Read-only, structure-aware Unity documentation fidelity audit (V2).

The archived HTML is the local authority. Live website comparisons are
deliberately excluded until independently validated.
"""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timezone
from difflib import SequenceMatcher
from html import unescape
import json
from pathlib import Path
import re
import sys
import unicodedata

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt

from audit_unity_docs import ROOT, page_files, source_hash

PARSER = MarkdownIt("commonmark", {"html": True}).enable("table")
REMOVE = ("script", "style", "noscript", "nav", "header", "footer",
          "aside", "form", ".breadcrumbs", ".nextprev", ".sidebar",
          ".feedback", ".scrollToFeedback", ".header-wrapper",
          ".footer-wrapper", ".search-form", ".api-search",
          ".lang-switcher", ".version-number", "#scrollToFeedback")
CONTENT = (".content-block > .content", ".content-block", "main article",
           "article", "main", "#content", ".content")
FRONT = re.compile(r"\\A---[ \\t]*\\r?\\n.*?\\r?\\n---[ \\t]*\\r?\\n", re.S)

def document(raw: str | bytes, *, markdown: bool = False) -> BeautifulSoup:
    if markdown:
        raw = PARSER.render(FRONT.sub("", raw if isinstance(raw, str) else raw.decode("utf-8")))
    soup = BeautifulSoup(raw, "html.parser")
    if not markdown:
        main = next((soup.select_one(s) for s in CONTENT if soup.select_one(s)), None)
        if main is None:
            raise ValueError("No recognizable documentation content root")
        soup = BeautifulSoup(str(main), "html.parser")
    for selector in REMOVE:
        for node in soup.select(selector):
            node.decompose()
    for node in soup.select("img, picture, svg, video, audio, source"):
        node.decompose()
    return soup

def canonical(soup: BeautifulSoup) -> dict:
    """Separate prose, headings, code, and tables; preserve C# <T> text."""
    def norm(s):
        return " ".join(unicodedata.normalize("NFC", unescape(s).replace("\\xa0", " ")).split())
    headings = [norm(t.get_text(" ", strip=True)) for t in soup.select("h1,h2,h3,h4,h5,h6")]
    code = [norm(t.get_text(" ", strip=False)) for t in soup.select("pre")]
    tables = [[norm(c.get_text(" ", strip=True)) for c in tr.select("th,td")]
              for tr in soup.select("tr")]
    # Block structure is not treated as extra visible text. Compare rendered
    # visible text with formatting tokens removed by the HTML parser.
    for t in soup.select("pre,table"):
        t.decompose()
    prose = norm(soup.get_text(" ", strip=True))
    return {"prose":prose, "headings":headings, "code":code, "tables":tables}

def compare(expected: dict, actual: dict) -> dict:
    differences = {}
    for section in ("prose", "headings", "code", "tables"):
        if expected[section] == actual[section]:
            continue
        a, b = expected[section], actual[section]
        if isinstance(a, str):
            # Word-level comparison gives bounded, actionable change spans.
            a, b = a.split(), b.split()
        edits = []
        for tag, i, j, k, l in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag != "equal":
                edits.append({"type":tag, "expected":a[i:j], "actual":b[k:l],
                              "expected_index":i, "actual_index":k})
        differences[section] = {"edit_count":len(edits), "edits":edits[:30],
                                "truncated":len(edits)>30}
    return differences

def audit_page(key, source, md):
    row={"page":key,"flags":[]}
    if source is None or md is None:
        row["flags"].append("source_html_missing" if source is None else "markdown_missing")
        return row
    try:
        html_bytes=source.read_bytes()
        markdown=md.read_text(encoding="utf-8")
        import hashlib
        if source_hash(markdown) != hashlib.sha256(html_bytes).hexdigest():
            row["flags"].append("source_hash_mismatch")
        expected=canonical(document(html_bytes))
        actual=canonical(document(markdown,markdown=True))
        differences=compare(expected,actual)
        if differences:
            row["flags"].append("content_difference")
            row["differences"]=differences
    except Exception as exc:
        row["flags"].append("audit_error")
        row["error"]=f"{type(exc).__name__}: {exc}"
    return row

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--sample",type=int,default=0,help="First N sorted pages; 0 means full corpus")
    parser.add_argument("--output",default="audit-results-v2")
    args=parser.parse_args()
    html,md=page_files(".html"),page_files(".md")
    keys=sorted(set(html)|set(md))
    if args.sample: keys=keys[:args.sample]
    out=ROOT/args.output
    out.mkdir(parents=True,exist_ok=True)
    counts=Counter()
    with (out/"local-issues.jsonl").open("w",encoding="utf-8") as f:
        for i,key in enumerate(keys,1):
            row=audit_page(key,html.get(key),md.get(key))
            for flag in row["flags"]: counts[flag]+=1
            if row["flags"]: f.write(json.dumps(row,ensure_ascii=False)+"\\n")
            if i%500==0: print(f"Processed {i}/{len(keys)}",flush=True)
    summary={"version":2,"generated_utc":datetime.now(timezone.utc).isoformat(),
             "html_pages":len(html),"markdown_pages":len(md),
             "processed":len(keys),"flag_counts":dict(counts),
             "online_check_skipped":True,"read_only":True,
             "note":"Content differences require review; no files were repaired."}
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\\n",encoding="utf-8")
    print(json.dumps(summary,indent=2))
    return 0

if __name__=="__main__":
    sys.exit(main())
