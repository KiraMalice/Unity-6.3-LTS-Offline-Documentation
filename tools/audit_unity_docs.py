#!/usr/bin/env python3
"""Read-only full-corpus audit of Unity 6000.3 HTML, Markdown, and live docs.

Visible text is compared in sequence after Unicode NFC and whitespace
normalization. Images and embedded media are excluded. Repository content is
never modified; reports go under audit-results/.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html import unescape
import hashlib
import json
import re
import sys
import time
import unicodedata
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
PARTS = ("Manual", "ScriptReference")
OUT = ROOT / "audit-results"
REMOVE_SELECTORS = (
    ".breadcrumbs", ".nextprev", ".scrollToFeedback", ".suggest",
    ".feedback", ".footer-wrapper", ".header-wrapper", ".sidebar",
    ".search-form", ".lang-switcher", ".version-number",
    "#_content", "#scrollToFeedback", ".api-search",
    ".tooltiptext", ".tooltipGlossaryLink", "script", "style",
    "noscript", "form",
)
MEDIA_SELECTORS = "img, picture, svg, video, audio, source"
MD_PARSER = MarkdownIt("commonmark", {"html": True}).enable("table")


def page_files(suffix: str) -> dict[str, Path]:
    found = {}
    for part in PARTS:
        base = ROOT / part if suffix == ".html" else ROOT / "Markdown" / part
        if base.exists():
            for path in base.rglob("*" + suffix):
                if path.is_file():
                    rel = path.relative_to(base).with_suffix("").as_posix()
                    found[f"{part}/{rel}"] = path
    return found


def clean_html(raw: bytes) -> tuple[str, str]:
    soup = BeautifulSoup(raw, "html.parser")
    main = soup.select_one(".content-block > .content")
    if main is None:
        main = soup.select_one(".content-block") or soup.select_one("main")
    if main is None:
        main = soup.body or soup
    main = BeautifulSoup(str(main), "html.parser")
    headings = [(len(tag.name), tag.get_text(" ", strip=True)) for tag in main.find_all(re.compile(r"^h[1-6]$"))]
    for selector in REMOVE_SELECTORS:
        for tag in main.select(selector):
            tag.decompose()
    for tag in main.select(MEDIA_SELECTORS):
        tag.decompose()
    return main.get_text(" ", strip=True), headings


def markdown_visible_text(raw: str) -> tuple[str, list[tuple[int, str]]]:
    text = re.sub(r"\A---\s*\n.*?\n---\s*\n?", "", raw, count=1, flags=re.S)
    headings = []
    for m in re.finditer(r"(?m)^(#{1,6})\s+(.+?)\s*$", text):
        headings.append((len(m.group(1)), m.group(2)))
    parts = []
    for token in MD_PARSER.parse(text):
        if token.type == "inline" and token.children:
            for child in token.children:
                if child.type == "image":
                    continue
                if child.type in ("text", "code_inline"):
                    parts.append(child.content)
                elif child.type in ("softbreak", "hardbreak"):
                    parts.append(" ")
                elif child.type == "html_inline":
                    parts.append(re.sub(r"<[^>]+>", " ", child.content))
        elif token.type in ("fence", "code_block"):
            parts.append(token.content)
    return " ".join(parts), headings


def normalize_visible(text: str) -> str:
    text = unescape(text).replace("\u00a0", " ")
    text = unicodedata.normalize("NFC", text)
    return " ".join(text.split())


def first_difference(expected: str, actual: str) -> dict:
    limit = min(len(expected), len(actual))
    offset = 0
    while offset < limit and expected[offset] == actual[offset]:
        offset += 1
    start = max(0, offset - 100)
    end_expected = min(len(expected), offset + 180)
    end_actual = min(len(actual), offset + 180)
    return {
        "first_difference_offset": offset,
        "expected_length": len(expected),
        "actual_length": len(actual),
        "expected_context": expected[start:end_expected],
        "actual_context": actual[start:end_actual],
    }


def source_hash(markdown: str) -> str | None:
    m = re.search(r"(?m)^source_sha256:\s*([0-9a-f]{64})\s*$", markdown)
    return m.group(1) if m else None


def local_row(key: str, source: Path | None, md: Path | None) -> dict:
    row = {"page": key, "flags": []}
    if source is None:
        row["flags"].append("source_html_missing")
        return row
    if md is None:
        row["flags"].append("markdown_missing")
        return row
    try:
        source_raw = source.read_bytes()
        md_raw = md.read_text(encoding="utf-8")
        expected_hash = hashlib.sha256(source_raw).hexdigest()
        if source_hash(md_raw) != expected_hash:
            row["flags"].append("source_hash_mismatch")
        html_text, html_headings = clean_html(source_raw)
        md_text, md_headings = markdown_visible_text(md_raw)
        expected, actual = normalize_visible(html_text), normalize_visible(md_text)
        if expected != actual:
            row["flags"].append("markdown_visible_text_not_identical")
            row.update(first_difference(expected, actual))
        if key.startswith("Manual/") and html_headings:
            source_h1 = next((t for level, t in html_headings if level == 1), None)
            first_md = md_headings[0] if md_headings else None
            if source_h1 and first_md and first_md[0] > 1:
                row["flags"].append("manual_starts_below_h1")
                row["first_heading_level"] = first_md[0]
    except Exception as exc:
        row["flags"].append("read_or_parse_error")
        row["error"] = f"{type(exc).__name__}: {exc}"
    return row


def online_text(key: str) -> tuple[str | None, str | None]:
    path = quote(key + ".html", safe="/")
    url = "https://docs.unity3d.com/6000.3/Documentation/" + path
    last_error = None
    for attempt in range(5):
        try:
            request = Request(url, headers={
                "User-Agent": "Unity-6000.3-documentation-audit/1.0",
                "Accept": "text/html",
            })
            with urlopen(request, timeout=45) as response:
                content_type = response.headers.get("Content-Type", "")
                if "html" not in content_type.lower():
                    return None, "unexpected_content_type:" + content_type
                raw = response.read()
            return clean_html(raw)[0], None
        except HTTPError as exc:
            last_error = f"http_{exc.code}"
            if exc.code not in (408, 425, 429, 500, 502, 503, 504):
                return None, last_error
        except Exception as exc:
            last_error = f"{type(exc).__name__}:{exc}"
        time.sleep(min(30, 2 ** attempt))
    return None, last_error or "unknown_fetch_error"


def online_row(key: str, source: Path) -> dict:
    row = {"page": key, "flags": []}
    try:
        archived = normalize_visible(clean_html(source.read_bytes())[0])
        live_text, error = online_text(key)
        if error:
            row["flags"].append("online_fetch_uncertain")
            row["error"] = error
            return row
        live = normalize_visible(live_text or "")
        if archived != live:
            row["flags"].append("online_visible_text_not_identical")
            row.update(first_difference(archived, live))
    except Exception as exc:
        row["flags"].append("audit_error")
        row["error"] = f"{type(exc).__name__}: {exc}"
    return row


def write_rows(path: Path, rows, label: str, total: int) -> tuple[int, int]:
    processed = issues = 0
    with path.open("w", encoding="utf-8") as stream:
        for processed, row in enumerate(rows, 1):
            if row["flags"]:
                stream.write(json.dumps(row, ensure_ascii=False) + "\n")
                issues += 1
            if processed % 500 == 0 or processed == total:
                stream.flush()
                print(f"{label}: {processed}/{total} pages; {issues} flagged so far", flush=True)
    return processed, issues


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--online-workers", type=int, default=4)
    parser.add_argument("--skip-online", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    html = page_files(".html")
    md = page_files(".md")
    keys = sorted(set(html) | set(md))
    print(f"Local text audit: {len(html)} HTML, {len(md)} Markdown page files", flush=True)
    local_rows = (local_row(k, html.get(k), md.get(k)) for k in keys)
    local_processed, local_issues = write_rows(
        OUT / "local-fidelity-issues.jsonl", local_rows, "Local comparison", len(keys)
    )

    online_processed = online_issues = 0
    if not args.skip_online:
        page_keys = sorted(html)
        print(f"Live Unity 6000.3 text audit: {len(page_keys)} pages, {args.online_workers} workers", flush=True)
        with ThreadPoolExecutor(max_workers=max(1, args.online_workers)) as pool:
            online_rows = pool.map(lambda key: online_row(key, html[key]), page_keys)
            online_processed, online_issues = write_rows(
                OUT / "live-docs-issues.jsonl", online_rows, "Online comparison", len(page_keys)
            )

    summary = {
        "unity_version": "6000.3",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "html_pages": len(html),
        "markdown_pages": len(md),
        "local_pages_processed": local_processed,
        "local_pages_flagged": local_issues,
        "online_pages_processed": online_processed,
        "online_pages_flagged": online_issues,
        "online_check_skipped": bool(args.skip_online),
        "comparison": "Ordered visible text equality after Unicode NFC and whitespace normalization",
        "images_checked": False,
        "interpretation": "Differences are candidates for review. Whitespace is normalized; visible text case and punctuation are retained.",
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
