#!/usr/bin/env python3
"""Repair abbreviated printed-page ranges and rebuild index-to-source links."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from bilingual import load_exact_map, translate_title
from extract_math_content import Position, article_for_position, direct_interval_for_position, interval_positions, parse_printed_pages
from text_utils import dump_json, load_json, normalize_space, slugify

ROOT = Path(__file__).resolve().parents[1]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--book-catalog", type=Path, default=ROOT / "build" / "book_catalog.full.json")
    parser.add_argument("--math-catalog", type=Path, default=ROOT / "build" / "math_content_catalog.json")
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def main() -> int:
    args = parse_args()
    book = load_json(resolve(args.book_catalog))
    math = load_json(resolve(args.math_catalog))
    exact = load_exact_map()
    intervals, _, _ = interval_positions(book)
    articles = sorted([item for item in intervals if item.is_article], key=lambda item: item.start)
    sections_by_article: dict[str, list[Any]] = {}
    for item in intervals:
        if not item.is_article:
            sections_by_article.setdefault(item.article_id, []).append(item)
    for values in sections_by_article.values():
        values.sort(key=lambda item: item.start)
    old_by_id = {str(item.get("id")): item for item in math.get("index_entries") or []}
    offset = int(book.get("meta", {}).get("book_page_offset", 23))
    rebuilt = []
    for raw in book.get("index_terms") or []:
        term_en = normalize_space(str(raw.get("term_en") or ""))
        if not term_en or len(term_en) > 180:
            continue
        node_id = str(raw.get("id") or f"index-{slugify(term_en)}")
        pages = parse_printed_pages(str(raw.get("pages") or ""))
        links = []
        seen = set()
        branch = "foundations"
        for printed in pages:
            page_index = printed + offset - 1
            candidates = []
            for col in (0, 1):
                article = article_for_position(Position(page_index, col, 300.0), articles)
                if article:
                    direct = direct_interval_for_position(Position(page_index, col, 300.0), article, sections_by_article)
                    candidates.append(direct)
            for direct in candidates:
                key = (direct.node_id, printed)
                if key in seen:
                    continue
                seen.add(key)
                branch = direct.branch
                links.append({
                    "target_id": direct.node_id,
                    "target_section": direct.section,
                    "target_title_en": direct.title_en,
                    "target_title_cn": direct.title_cn,
                    "pdf_page": printed + offset,
                    "book_page": printed,
                })
        old = old_by_id.get(node_id, {})
        term_cn, quality = translate_title(term_en, exact)
        rebuilt.append({
            "id": node_id,
            "term_en": term_en,
            "term_cn": old.get("term_cn") or term_cn,
            "translation_quality": old.get("translation_quality") or quality,
            "pages": str(raw.get("pages") or ""),
            "printed_pages": pages,
            "source_pdf_page": raw.get("source_pdf_page"),
            "branch": branch,
            "linked_sources": links[:40],
            "contexts": old.get("contexts") or [],
            "review_status": "machine-extracted-index-entry",
        })
    math["index_entries"] = rebuilt
    math["meta"]["index_entry_count"] = len(rebuilt)
    math["meta"]["index_page_range_parser"] = "supports abbreviated ranges such as 249-50 and 1015-17"
    dump_json(resolve(args.math_catalog), math)
    print(f"Rebuilt {len(rebuilt)} index entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
