#!/usr/bin/env python3
"""Validate bilingual Markdown parity, source coverage, and runtime graph integrity."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from text_utils import dump_json, load_json, read_markdown


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
PUBLIC_DATA = ROOT / "public" / "data"
CATALOG = ROOT / "build" / "book_catalog.json"
REQUIRED_FIELDS = {
    "id", "lang", "name", "name_other", "name_cn", "name_en", "kind",
    "summary", "summary_cn", "summary_en", "content_path", "relations",
}


def discover(lang: str) -> dict[str, tuple[Path, dict[str, Any]]]:
    result: dict[str, tuple[Path, dict[str, Any]]] = {}
    root = CONTENT / lang
    if not root.is_dir():
        raise ValueError(f"Missing language directory: {root}")
    for path in sorted(root.rglob("*.md")):
        if path.name.startswith("_") or "_branches" in path.parts:
            continue
        metadata, _ = read_markdown(path)
        node_id = str(metadata.get("id") or "").strip()
        if not node_id:
            raise ValueError(f"Missing id: {path}")
        if node_id in result:
            raise ValueError(f"Duplicate id {node_id}: {path} and {result[node_id][0]}")
        result[node_id] = (path, metadata)
    return result


def source_expected(catalog: dict[str, Any]) -> tuple[set[str], set[str]]:
    articles: set[str] = set()
    sections: set[str] = set()
    for article in catalog.get("articles", []):
        articles.add(str(article["section"]))
        for section in article.get("subsections", []):
            sections.add(str(section["section"]))
    return articles, sections


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        corpora = {lang: discover(lang) for lang in ("cn", "en")}
    except (OSError, ValueError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 2

    cn_ids, en_ids = set(corpora["cn"]), set(corpora["en"])
    for node_id in sorted(cn_ids - en_ids):
        errors.append(f"Missing English entry: {node_id}")
    for node_id in sorted(en_ids - cn_ids):
        errors.append(f"Missing Chinese entry: {node_id}")
    common_ids = cn_ids & en_ids

    relation_counts: dict[str, int] = {}
    relation_types: Counter[str] = Counter()
    relation_layers: Counter[str] = Counter()
    kind_counts: Counter[str] = Counter()
    branch_counts: Counter[str] = Counter()
    translation_quality: Counter[str] = Counter()
    source_locations: dict[str, set[str]] = {"cn": set(), "en": set()}

    for lang in ("cn", "en"):
        relation_count = 0
        for node_id, (path, metadata) in corpora[lang].items():
            missing = REQUIRED_FIELDS - set(metadata)
            if missing:
                errors.append(f"Missing fields in {path}: {', '.join(sorted(missing))}")
            if metadata.get("lang") != lang:
                errors.append(f"Wrong lang field in {path}: {metadata.get('lang')!r}")
            content_path = str(metadata.get("content_path") or "").replace("\\", "/")
            if not content_path.startswith(f"{lang}/"):
                errors.append(f"Invalid content_path in {path}: {content_path!r}")
            if metadata.get("name_cn") != corpora["cn"].get(node_id, (None, {}))[1].get("name_cn"):
                errors.append(f"name_cn parity mismatch for {node_id}")
            if metadata.get("name_en") != corpora["en"].get(node_id, (None, {}))[1].get("name_en"):
                errors.append(f"name_en parity mismatch for {node_id}")

            location = str(metadata.get("section") or "")
            if location:
                source_locations[lang].add(location)
            relations = metadata.get("relations", []) or []
            if not isinstance(relations, list):
                errors.append(f"relations must be a list in {path}")
                continue
            seen_local: set[tuple[str, str, str]] = set()
            for relation in relations:
                target = str(relation.get("target") or "").strip()
                relation_type = str(relation.get("type") or "related")
                layer = str(relation.get("layer") or "curated")
                if target not in corpora[lang]:
                    errors.append(f"Unknown target {target!r} from {node_id} ({path})")
                if target == node_id:
                    errors.append(f"Self-loop from {node_id} with type {relation_type}")
                key = (target, relation_type, layer)
                if key in seen_local:
                    errors.append(f"Duplicate relation from {node_id}: {key}")
                seen_local.add(key)
                relation_types[relation_type] += 1
                relation_layers[layer] += 1
                relation_count += 1
        relation_counts[lang] = relation_count

    if relation_counts.get("cn") != relation_counts.get("en"):
        errors.append(f"Relation count mismatch: cn={relation_counts.get('cn')} en={relation_counts.get('en')}")

    for _, metadata in corpora["en"].values():
        kind_counts[str(metadata.get("kind") or "concept")] += 1
        branch_counts[str(metadata.get("branch") or "root")] += 1
        translation_quality[str(metadata.get("translation_quality") or "unspecified")] += 1

    coverage: dict[str, Any] = {}
    if CATALOG.is_file():
        catalog = load_json(CATALOG)
        expected_articles, expected_sections = source_expected(catalog)
        covered_articles = {
            value for value in source_locations["en"]
            if " §" not in value and value in expected_articles
        }
        covered_sections = expected_sections & source_locations["en"]
        missing_articles = sorted(expected_articles - covered_articles)
        missing_sections = sorted(expected_sections - covered_sections)
        coverage = {
            "expected_articles": len(expected_articles),
            "covered_articles": len(covered_articles),
            "expected_numbered_sections": len(expected_sections),
            "covered_numbered_sections": len(covered_sections),
            "missing_articles": missing_articles,
            "missing_numbered_sections": missing_sections,
        }
        if missing_articles:
            errors.append("Article coverage incomplete: " + ", ".join(missing_articles[:30]))
        if missing_sections:
            errors.append(f"Numbered subsection coverage incomplete: {len(missing_sections)} missing")
    else:
        warnings.append(f"Catalogue not found: {CATALOG}")

    runtime_stats: dict[str, tuple[int, int]] = {}
    for lang in ("cn", "en"):
        path = PUBLIC_DATA / f"mathGraph.{lang}.json"
        if not path.is_file():
            errors.append(f"Missing runtime graph: {path}")
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {path}: {exc}")
            continue
        nodes = payload.get("nodes", [])
        links = payload.get("links", [])
        runtime_stats[lang] = (len(nodes), len(links))
        if len(nodes) != len(corpora[lang]):
            errors.append(f"Runtime node count mismatch for {lang}: {len(nodes)} != {len(corpora[lang])}")
        if len(links) != relation_counts[lang]:
            errors.append(f"Runtime link count mismatch for {lang}: {len(links)} != {relation_counts[lang]}")
        runtime_ids = {str(node.get("id")) for node in nodes}
        if runtime_ids != set(corpora[lang]):
            errors.append(f"Runtime node IDs differ from Markdown IDs for {lang}")
        for node in nodes:
            content_path = str(node.get("contentPath") or "")
            if content_path and not content_path.startswith("/content/"):
                errors.append(f"Runtime contentPath is outside /content/: {content_path}")
                break
        for link in links:
            if str(link.get("source")) not in runtime_ids or str(link.get("target")) not in runtime_ids:
                errors.append(f"Runtime link endpoint missing in {lang}: {link.get('id')}")
                break

    report = {
        "ok": not errors,
        "nodes_per_language": len(common_ids),
        "relations_per_language": relation_counts.get("en", 0),
        "runtime_graphs": {key: list(value) for key, value in runtime_stats.items()},
        "coverage": coverage,
        "kind_counts": dict(kind_counts),
        "branch_counts": dict(branch_counts),
        "translation_quality": dict(translation_quality),
        "relation_type_count": len(relation_types),
        "relation_types": dict(relation_types),
        "relation_layers": {key: value // 2 for key, value in relation_layers.items()},
        "warnings": warnings,
        "errors": errors,
    }
    dump_json(ROOT / "reports" / "validation_report.json", report)

    if errors:
        print("Validation errors:", file=sys.stderr)
        for error in errors[:120]:
            print(f"  - {error}", file=sys.stderr)
        if len(errors) > 120:
            print(f"  ... plus {len(errors) - 120} more", file=sys.stderr)
        return 1

    print(f"Bilingual parity: {len(common_ids)} nodes per language")
    print(f"Relations: {relation_counts['en']} per language")
    if coverage:
        print(f"Source coverage: articles {coverage['covered_articles']}/{coverage['expected_articles']}; sections {coverage['covered_numbered_sections']}/{coverage['expected_numbered_sections']}")
    print("Kinds:", ", ".join(f"{key}={value}" for key, value in kind_counts.most_common()))
    print("Translation quality:", ", ".join(f"{key}={value}" for key, value in translation_quality.most_common()))
    print("Validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
