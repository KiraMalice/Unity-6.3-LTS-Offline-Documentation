#!/usr/bin/env python3
"""Read-only full-corpus audit of Unity 6000.3 HTML, Markdown, and live docs.

Images and other embedded media are deliberately excluded. The script does not
modify repository content; it writes reports under audit-results/.
"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html import unescape
import json
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup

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
TOKEN_RE = re.compile(r"\w+", re.UNICODE)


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


def main_content(raw: bytes) -> str:
    soup = BeautifulSoup(raw, "html.parser")
    main = soup.select_one(".content-block > .content")
    if main is None:
        main = soup.select_one(".content-block") or soup.select_one("main")
    if main is None:
        main = soup.body or soup
    main = BeautifulSoup(str(main), "html.parser")
    for selector in REMOVE_SELECTORS:
        for tag in main.select(selector):
            tag.decompose()
    for tag in main.select(MEDIA_SELECTORS):
        tag.decompose()
    return main.get_text(" ", strip=True)


def markdown_content(raw: str) -> str:
    text = re.sub(r"\A---\s*\n.*?\n---\s*\n?", "", raw, count=1, flags=re.S)
    # Ignore image syntax completely, including alt text and local asset paths.
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"!\[[^\]]*\]\[[^\]]*\]", " ", text)
    # Keep link labels and discard destinations.
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\[[^\]]*\]", r"\1", text)
    text = re.sub(r"<(?:br|hr)\s*/?>", " ", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"^\s*[-*_]{3,}\s*$", " ", text, flags=re.M)
    return unescape(text)


def tokens(text: str) -> Counter[str]:
    return Counter(x.casefold() for x in TOKEN_RE.findall(text))


def differences(expected: Counter[str], actual: Counter[str]) -> tuple[list[str], list[str], float]:
    missing = expected - actual
    extra = actual - expected
    missing_list = [f"{word}×{count}" for word, count in missing.most_common(30)]
    extra_list = [f"{word}×{count}" for word, count in extra.most_common(30)]
    expected_total = sum(expected.values())
    loss = sum(missing.values()) / max(1, expected_total) * 100
    return missing_list, extra_list, loss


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
        import hashlib
        expected_hash = hashlib.sha256(source_raw).hexdigest()
        recorded_hash = source_hash(md_raw)
        if recorded_hash != expected_hash:
            row["flags"].append("source_hash_mismatch")
        missing, extra, loss = differences(tokens(main_content(source_raw)), tokens(markdown_content(md_raw)))
        if missing or extra:
            row["flags"].append("text_token_difference")
            row.update({"missing_tokens": missing, "extra_tokens": extra, "token_loss_percent": round(loss, 4)})
        first_md_heading = re.search(r"(?m)^(#{1,6})\s+(.+?)\s*$", md_raw)
        if key.startswith("Manual/") and first_md_heading and len(first_md_heading.group(1)) > 1:
            row["flags"].append("manual_starts_below_h1")
            row["first_heading_level"] = len(first_md_heading.group(1))
    except Exception as exc:
        row["flags"].append("read_or_parse_error")
        row["error"] = f"{type(exc).__name__}: {exc}"
    return row


def online_text(key: str, workers: int) -> tuple[str | None, str | None]:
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
            return main_content(raw), None
        except HTTPError as exc:
            last_error = f"http_{exc.code}"
            if exc.code not in (408, 425, 429, 500, 502, 503, 504):
                return None, last_error
        except (URLError, TimeoutError, OSError) as exc:
            last_error = f"{type(exc).__name__}:{exc}"
        time.sleep(min(30, 2 ** attempt))
    return None, last_error or "unknown_fetch_error"


def online_row(key: str, source: Path) -> dict:
    row = {"page": key, "flags": []}
    try:
        local = tokens(main_content(source.read_bytes()))
        live_text, error = online_text(key, 0)
        if error:
            row["flags"].append("online_fetch_uncertain")
            row["error"] = error
            return row
        missing, extra, loss = differences(local, tokens(live_text or ""))
        if missing or extra:
            row["flags"].append("live_text_differs_from_archived_html")
            row.update({"missing_live_tokens": missing, "extra_live_tokens": extra, "token_loss_percent": round(loss, 4)})
    except Exception as exc:
        row["flags"].append("audit_error")
        row["error"] = f"{type(exc).__name__}: {exc}"
    return row


def write_rows(path: Path, rows, label: str, total: int) -> int:
    count = 0
    with path.open("w", encoding="utf-8") as stream:
        for count, row in enumerate(rows, 1):
            if row["flags"]:
                stream.write(json.dumps(row, ensure_ascii=False) + "\n")
            if count % 500 == 0 or count == total:
                stream.flush()
                print(f"{label}: {count}/{total}", flush=True)
    return count


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--online-workers", type=int, default=8)
    parser.add_argument("--skip-online", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    html = page_files(".html")
    md = page_files(".md")
    keys = sorted(set(html) | set(md))
    print(f"Local conversion audit: {len(html)} HTML, {len(md)} Markdown page files", flush=True)
    local_rows = (local_row(k, html.get(k), md.get(k)) for k in keys)
    local_total = write_rows(OUT / "local-fidelity-issues.jsonl", local_rows, "Local comparison", len(keys))

    online_total = 0
    if not args.skip_online:
        print(f"Live Unity 6000.3 comparison: {len(html)} pages, {args.online_workers} workers", flush=True)
        def fetch_one(key: str) -> dict:
            return online_row(key, html[key])
        with ThreadPoolExecutor(max_workers=max(1, args.online_workers)) as pool:
            online_rows = pool.map(fetch_one, sorted(html))
            online_total = write_rows(OUT / "live-docs-issues.jsonl", online_rows, "Online comparison", len(html))

    summary = {
        "unity_version": "6000.3",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "html_pages": len(html),
        "markdown_pages": len(md),
        "local_pages_processed": local_total,
        "online_pages_processed": online_total,
        "online_check_skipped": bool(args.skip_online),
        "image_media_checked": False,
        "issue_files": ["local-fidelity-issues.jsonl", "live-docs-issues.jsonl"],
        "interpretation": "Token differences are review candidates, not proof of missing content. The report ignores images and embedded media."
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
