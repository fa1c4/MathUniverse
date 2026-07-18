#!/usr/bin/env python3
"""Re-extract formulae in parallel and merge them into math_content_catalog.json.

This utility is intentionally separate from the full statement/index extraction:
formula typography is page-local, so it can be distributed safely across worker
processes.  It is useful when improving the PDF-to-LaTeX transcriber without
re-running the much slower definition and printed-index passes.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import fitz

from extract_math_content import (
    PageCache,
    Position,
    SourceInterval,
    article_for_position,
    direct_interval_for_position,
    formula_candidates_for_page,
    formula_kind,
    interval_positions,
    spans_to_latex,
    clean_text,
    MATH_OPERATORS,
    write_report,
)
from text_utils import dump_json, load_json

ROOT = Path(__file__).resolve().parents[1]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Parallel formula re-extraction")
    parser.add_argument("--pdf", type=Path, default=ROOT / "source" / "The-Princeton-Companion-to-Mathematics.pdf")
    parser.add_argument("--book-catalog", type=Path, default=ROOT / "build" / "book_catalog.full.json")
    parser.add_argument("--math-catalog", type=Path, default=ROOT / "build" / "math_content_catalog.json")
    parser.add_argument("--report", type=Path, default=ROOT / "reports" / "math_content_extraction_report.md")
    parser.add_argument("--workers", type=int, default=max(2, min(8, (os.cpu_count() or 4) // 2)))
    parser.add_argument("--chunk-pages", type=int, default=80)
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def serialize_interval(interval: SourceInterval) -> dict[str, Any]:
    return {
        "node_id": interval.node_id,
        "section": interval.section,
        "title_en": interval.title_en,
        "title_cn": interval.title_cn,
        "branch": interval.branch,
        "kind": interval.kind,
        "start": [interval.start.page_index, interval.start.column, interval.start.y],
        "end": [interval.end.page_index, interval.end.column, interval.end.y],
        "article_id": interval.article_id,
        "is_article": interval.is_article,
        "source_cache": interval.source_cache,
    }


def deserialize_interval(item: dict[str, Any]) -> SourceInterval:
    return SourceInterval(
        node_id=item["node_id"],
        section=item["section"],
        title_en=item["title_en"],
        title_cn=item["title_cn"],
        branch=item["branch"],
        kind=item["kind"],
        start=Position(int(item["start"][0]), int(item["start"][1]), float(item["start"][2])),
        end=Position(int(item["end"][0]), int(item["end"][1]), float(item["end"][2])),
        article_id=item["article_id"],
        is_article=bool(item["is_article"]),
        source_cache=item.get("source_cache"),
    )


def process_chunk(args: tuple[str, int, int, list[dict[str, Any]]]) -> tuple[int, int, list[dict[str, Any]]]:
    pdf_path, start_page, end_page, serialized = args
    intervals = [deserialize_interval(item) for item in serialized]
    article_intervals = sorted([item for item in intervals if item.is_article], key=lambda item: item.start)
    sections_by_article: dict[str, list[SourceInterval]] = {}
    for item in intervals:
        if not item.is_article:
            sections_by_article.setdefault(item.article_id, []).append(item)
    for values in sections_by_article.values():
        values.sort(key=lambda item: item.start)

    doc = fitz.open(pdf_path)
    cache = PageCache(doc)
    output: list[dict[str, Any]] = []
    try:
        for page_index in range(start_page, end_page):
            for candidate in formula_candidates_for_page(cache, page_index):
                pos = Position(page_index, candidate.column, float(candidate.bbox[1]))
                article = article_for_position(pos, article_intervals)
                if article is None:
                    continue
                direct = direct_interval_for_position(pos, article, sections_by_article)
                latex, confidence, reason = spans_to_latex(candidate.spans)
                raw = clean_text(candidate.raw)
                normalized = "".join((latex or raw).split()).casefold()
                if len(normalized) < 3:
                    continue
                if not any(ch in raw for ch in MATH_OPERATORS) and not any(token in latex for token in ("\\sum", "\\int", "\\to", "\\in")):
                    continue
                digest = hashlib.sha1(f"{direct.node_id}|{page_index}|{normalized}".encode("utf-8")).hexdigest()[:12]
                output.append({
                    "id": f"formula-{digest}",
                    "latex": latex,
                    "source_unicode": raw,
                    "kind": formula_kind(latex, candidate.context_en),
                    "display": candidate.display,
                    "context_en": candidate.context_en,
                    "context_cn": "该公式从原 PDF 数学字体与版面位置自动转写；变量、量词、上下标与积分/求和符号应结合原页复核。",
                    "pdf_page": page_index + 1,
                    "bbox": [round(value, 2) for value in candidate.bbox],
                    "confidence": confidence,
                    "transcription_note": reason,
                    "source_node": direct.node_id,
                    "source_article": article.node_id,
                })
        return start_page, end_page, output
    finally:
        doc.close()


def main() -> int:
    args = parse_args()
    pdf_path = resolve(args.pdf).resolve()
    book_path = resolve(args.book_catalog)
    math_path = resolve(args.math_catalog)
    if not pdf_path.is_file() or not book_path.is_file() or not math_path.is_file():
        print("Missing PDF or catalogue input.", file=sys.stderr)
        return 2

    book = load_json(book_path)
    payload = load_json(math_path)
    intervals, _, _ = interval_positions(book)
    article_intervals = [item for item in intervals if item.is_article]
    first = min(item.start.page_index for item in article_intervals)
    last = max(min(item.end.page_index, fitz.open(pdf_path).page_count - 1) for item in article_intervals) + 1
    serialized = [serialize_interval(item) for item in intervals]
    chunks = [(str(pdf_path), start, min(last, start + args.chunk_pages), serialized) for start in range(first, last, args.chunk_pages)]

    print(f"Formula pages {first + 1}-{last}; chunks={len(chunks)}; workers={args.workers}", flush=True)
    raw_items: list[dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(process_chunk, chunk) for chunk in chunks]
        for future in as_completed(futures):
            start, end, items = future.result()
            raw_items.extend(items)
            print(f"  completed PDF pages {start + 1}-{end}: {len(items)} candidates", flush=True)

    # Stable per-node de-duplication.
    raw_items.sort(key=lambda item: (item["source_node"], item["pdf_page"], item["bbox"][1], item["id"]))
    formulas: list[dict[str, Any]] = []
    seen: dict[str, set[str]] = {}
    for item in raw_items:
        node_id = str(item["source_node"])
        marker = "".join((item.get("latex") or item.get("source_unicode") or "").split()).casefold()
        if marker in seen.setdefault(node_id, set()):
            continue
        seen[node_id].add(marker)
        formulas.append(item)

    entries = payload["entries"]
    for entry in entries.values():
        entry["formulas"] = []
        entry["formula_rollup"] = []
    for item in formulas:
        direct = str(item["source_node"])
        article = str(item["source_article"])
        if direct in entries:
            entries[direct]["formulas"].append(item)
        if direct != article and article in entries:
            entries[article]["formula_rollup"].append(item["id"])

    payload["formulas"] = formulas
    payload["meta"]["formula_count"] = len(formulas)
    payload["meta"]["formula_extraction"] = {
        "method": "parallel PDF typography and geometry pass",
        "workers": args.workers,
        "chunk_pages": args.chunk_pages,
    }
    dump_json(math_path, payload)
    write_report(resolve(args.report), payload)
    print(f"Merged {len(formulas)} formulae into {math_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
