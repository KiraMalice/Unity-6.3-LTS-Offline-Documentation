#!/usr/bin/env python3
"""Convert the checked-in Unity 6000.3 offline HTML corpus to linked Markdown.

The original HTML is never modified. Output goes to Markdown/Manual and
Markdown/ScriptReference. Python 3.11+, beautifulsoup4, markdownify.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, unquote

from bs4 import BeautifulSoup, NavigableString
from markdownify import MarkdownConverter

ROOT = Path(__file__).resolve().parent.parent
PARTS = ("Manual", "ScriptReference")
OUTPUT = ROOT / "Markdown"
REMOVALS = (
    ".breadcrumbs", ".nextprev", ".scrollToFeedback", ".suggest",
    ".feedback", ".footer-wrapper", ".header-wrapper", ".sidebar",
    ".search-form", ".lang-switcher", ".version-number",
    "#_content", "#scrollToFeedback", ".api-search",
    "script", "style", "noscript", "form",
)

class UnityMarkdown(MarkdownConverter):
    def convert_pre(self, el, text, parent_tags):
        # Source documentation often includes HTML links within code examples.
        # text supplied by markdownify has already been processed and can be
        # reformatted; take the original plain-text code instead.
        language = "csharp" if any("CS" in str(x) for x in el.get("class", [])) else ""
        clone = BeautifulSoup(str(el), "html.parser")
        for br in clone.find_all("br"):
            br.replace_with("\n")
        raw = clone.get_text("", strip=False).strip("\n")
        fence = chr(96) * max(3, max((len(m.group(0)) + 1 for m in re.finditer(chr(96) + "+", raw)), default=3))
        return "\n\n" + fence + language + "\n" + raw + "\n" + fence + "\n\n"

def source_pages():
    return sorted(p for part in PARTS for p in (ROOT / part).rglob("*.html") if p.is_file())

def output_path(source: Path) -> Path:
    return OUTPUT / source.relative_to(ROOT).with_suffix(".md")

def rewrite_target(raw: str, source: Path, dest: Path) -> str:
    if not raw or raw.startswith(("javascript:", "data:", "mailto:", "#", "//")):
        return raw
    u = urlsplit(raw)
    if u.scheme or u.netloc:
        return raw
    clean_path = unquote(u.path)
    if not clean_path:
        return raw
    if clean_path.startswith("/"):
        # The offline archive uses /Manual/ and /ScriptReference/ paths.
        candidate = ROOT / clean_path.lstrip("/")
    else:
        candidate = source.parent / clean_path
    candidate = Path(os.path.normpath(str(candidate)))
    try:
        relative = candidate.relative_to(ROOT)
    except ValueError:
        return raw
    if relative.suffix.lower() in (".htm", ".html"):
        target = OUTPUT / relative.with_suffix(".md")
    elif relative.parts and relative.parts[0] in PARTS and not relative.suffix:
        target = OUTPUT / relative
    else:
        target = ROOT / relative
    rel = Path(os.path.relpath(target, dest.parent)).as_posix()
    return urlunsplit(("", "", rel, u.query, u.fragment))

def convert(source: Path):
    dest = output_path(source)
    try:
        blob = source.read_bytes()
        soup = BeautifulSoup(blob, "html.parser")
        main = soup.select_one(".content-block > .content")
        if main is None:
            main = soup.select_one(".content-block") or soup.select_one("main")
        if main is None:
            main = soup.body or soup
        # Work on a copy so reference extraction doesn't alter the source.
        main = BeautifulSoup(str(main), "html.parser")
        for selector in REMOVALS:
            for tag in main.select(selector):
                tag.decompose()
        for tag in main.select(".tooltiptext, .tooltipGlossaryLink"):
            tag.decompose()
        for tag in main.find_all(["pre"]):
            for br in tag.find_all("br"):
                br.replace_with("\n")
        for tag in main.find_all(["a", "img", "video", "source"]):
            attr = "href" if tag.name == "a" else "src"
            if tag.get(attr):
                tag[attr] = rewrite_target(tag[attr], source, dest)
        # The API's signature uses divs rather than pre, and must preserve
        # the exact declaration text and order.
        for tag in main.select(".signature-CS"):
            if tag.find("pre"):
                continue
            clone = BeautifulSoup(str(tag), "html.parser")
            heading = clone.find(["h2", "h3"])
            if heading:
                heading.decompose()
            declaration = clone.get_text("", strip=False).strip()
            replacement = soup.new_tag("div")
            h = soup.new_tag("h2")
            h.string = "Declaration"
            replacement.append(h)
            pre = soup.new_tag("pre")
            pre["class"] = ["codeExampleCS"]
            pre.string = declaration
            replacement.append(pre)
            tag.replace_with(replacement)
        title_tag = soup.find("title")
        title = title_tag.get_text(" ", strip=True) if title_tag else source.stem
        canonical = soup.find("link", rel="canonical")
        source_url = canonical.get("href") if canonical else (
            "https://docs.unity3d.com/6000.3/Documentation/" +
            source.relative_to(ROOT).as_posix()
        )
        body = UnityMarkdown(
            heading_style="ATX",
            bullets="-",
            strip=["span"],
            table_infer_header=True,
        ).convert_soup(main)
        body = re.sub(r"\n{4,}", "\n\n\n", body).strip()
        if len(body) < 30:
            # Short utility pages still require a faithful representation.
            body = body or main.get_text(" ", strip=True)
            if not body:
                body = soup.get_text(" ", strip=True)
            if not body:
                raise ValueError("No recoverable source text")
        output = (
            "---\n"
            "unity_version: \"6000.3\"\n"
            "documentation_set: " + json.dumps(source.relative_to(ROOT).parts[0]) + "\n"
            "source_html: " + json.dumps(source.relative_to(ROOT).as_posix(), ensure_ascii=False) + "\n"
            "source_url: " + json.dumps(source_url, ensure_ascii=False) + "\n"
            "source_sha256: " + hashlib.sha256(blob).hexdigest() + "\n"
            "---\n\n" + body + "\n"
        )
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(output, encoding="utf-8", newline="\n")
        return {
            "source": source.relative_to(ROOT).as_posix(),
            "markdown": dest.relative_to(ROOT).as_posix(),
            "bytes": len(output.encode("utf-8")),
            "source_sha256": hashlib.sha256(blob).hexdigest(),
            "markdown_sha256": hashlib.sha256(output.encode("utf-8")).hexdigest(),
        }, None
    except Exception as exc:
        return None, {"source": source.relative_to(ROOT).as_posix(),
                      "error": type(exc).__name__ + ": " + str(exc)}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=min(12, os.cpu_count() or 4))
    ap.add_argument("--strict", action="store_true", help="fail if pages are missing or unreadable")
    args = ap.parse_args()
    pages = source_pages()
    if not pages:
        sys.exit("No HTML pages found in Manual/ or ScriptReference/")
    manifest = []
    failures = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for index, (entry, err) in enumerate(pool.map(convert, pages), 1):
            if entry:
                manifest.append(entry)
            if err:
                failures.append(err)
            if index % 2000 == 0:
                print(f"Converted {index}/{len(pages)} HTML pages", flush=True)
    md_files = list(OUTPUT.rglob("*.md"))
    expected = {output_path(s).resolve() for s in pages}
    actual = {p.resolve() for p in md_files}
    # Exclude INDEX.md from the per-source correspondence test.
    actual.discard((OUTPUT / "INDEX.md").resolve())
    missing = sorted(str(p.relative_to(ROOT)) for p in expected - actual)
    # Verify UTF-8 readability and content of every output.
    invalid = []
    for entry in manifest:
        p = ROOT / entry["markdown"]
        try:
            text = p.read_text(encoding="utf-8")
            if not text.strip() or hashlib.sha256(text.encode()).hexdigest() != entry["markdown_sha256"]:
                invalid.append(entry["markdown"])
        except Exception:
            invalid.append(entry["markdown"])
    counts = {name: sum(x["source"].startswith(name + "/") for x in manifest) for name in PARTS}
    report = {
        "unity_version": "6000.3",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "source_html_pages": len(pages),
        "converted_markdown_pages": len(manifest),
        "by_set": counts,
        "failures": failures,
        "missing": missing,
        "invalid": invalid,
        "success": len(manifest) == len(pages) and not failures and not missing and not invalid,
        "note": "Markdown conversion preserves documentary text, not original page styling. This is not a character-for-character HTML reproduction."
    }
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUTPUT / "validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUTPUT / "INDEX.md").write_text(
        "# Unity 6.3 LTS (6000.3) Markdown documentation\n\n"
        "Generated from the offline HTML documentation committed to this repository.\n\n"
        f"- Source HTML pages: **{len(pages):,}**\n"
        f"- Converted Markdown pages: **{len(manifest):,}**\n"
        f"- Manual pages: **{counts['Manual']:,}**\n"
        f"- Scripting API pages: **{counts['ScriptReference']:,}**\n"
        f"- Validation: **{'PASS' if report['success'] else 'FAIL'}**\n\n"
        "Content: [Manual](Manual/index.md) · [Scripting API](ScriptReference/index.md)\n\n"
        "Source links, filenames and SHA-256 digests: [manifest.json](manifest.json).\n"
        "Validation details: [validation.json](validation.json).\n\n"
        "The original HTML files remain the authoritative source for exact HTML markup, "
        "layout and any elements not representable in Markdown.\n",
        encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in report.items() if k not in ("failures", "missing", "invalid")}, indent=2))
    if failures:
        print(json.dumps(failures, ensure_ascii=False, indent=2), flush=True)
    if args.strict and not report["success"]:
        sys.exit(1)

if __name__ == "__main__":
    main()
