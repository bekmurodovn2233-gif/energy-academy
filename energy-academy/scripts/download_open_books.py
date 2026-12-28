#!/usr/bin/env python3
"""Download all 12 verified open-access energy engineering PDF textbooks.

Usage:
    python3 scripts/download_open_books.py
"""

from __future__ import annotations

import concurrent.futures
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "backend"))

from app.db.open_books_catalog import OPEN_ACCESS_BOOKS_CATALOG  # noqa: E402

OUT_DIR = ROOT / "backend" / "storage" / "documents" / "open_books"
OUT_DIR.mkdir(parents=True, exist_ok=True)
USER_AGENT = "EnergyEngineeringAcademy/1.0 (Open-Access Educational Library)"


def download_book(book: dict) -> dict:
    dest = OUT_DIR / book["filename"]
    result = dict(book)
    if dest.exists() and dest.stat().st_size > 10_000:
        result["status"] = "already_exists"
        result["size_bytes"] = dest.stat().st_size
        return result
    try:
        req = urllib.request.Request(book["url"], headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
        if not data.startswith(b"%PDF"):
            result["status"] = "invalid_pdf"
            result["size_bytes"] = len(data)
            return result
        dest.write_bytes(data)
        result["status"] = "downloaded"
        result["size_bytes"] = len(data)
    except Exception as exc:
        result["status"] = f"error: {type(exc).__name__}"
        result["size_bytes"] = 0
    return result


def main() -> None:
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(download_book, OPEN_ACCESS_BOOKS_CATALOG))
    manifest_path = OUT_DIR / "manifest.json"
    manifest_path.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    ok = sum(1 for r in results if r["status"] in {"downloaded", "already_exists"})
    total_mb = sum(r.get("size_bytes", 0) for r in results) / (1024 * 1024)
    print(f"Open-access library ready: {ok}/{len(results)} PDFs ({total_mb:.2f} MB)")
    for r in results:
        print(f"  [{r['status']}] {r['filename']}")


if __name__ == "__main__":
    main()
