#!/usr/bin/env python3
"""Compile bilingual Markdown knowledge cards into runtime graph JSON files."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from text_utils import copy_tree_contents, dump_json, load_json, markdown_to_html, read_markdown


ROOT = Path(__file__).resolve().parents[1]

KIND_LABELS = {
    "cn": {
        "root": "数学总图",
        "branch": "数学分支",
        "subfield": "数学领域",
        "core": "基础概念",
        "concept": "数学概念",
        "theorem": "定理",
        "conjecture": "猜想",
        "problem": "开放问题",
        "paradox": "悖论",
        "overview": "总览",
        "history": "历史脉络",
        "method": "方法与视角",
        "application": "应用领域",
        "section": "原文章节",
        "index_term": "原书索引词",
    },
    "en": {
        "root": "Mathematics map",
        "branch": "Mathematical branch",
        "subfield": "Mathematical field",
        "core": "Foundational concept",
        "concept": "Mathematical concept",
        "theorem": "Theorem",
        "conjecture": "Conjecture",
        "problem": "Open problem",
        "paradox": "Paradox",
        "overview": "Overview",
        "history": "Historical development",
        "method": "Method and perspective",
        "application": "Application area",
        "section": "Source section",
        "index_term": "Printed index term",
    },
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build localized 3D graph JSON from Markdown")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--lang", choices=["en", "cn"], help="Build one language")
    group.add_argument("--all", action="store_true", help="Build both English and Chinese")
    parser.add_argument("--content", type=Path, default=Path("content"), help="Markdown content root")
    parser.add_argument("--public", type=Path, default=Path("public"), help="Vite public directory")
    parser.add_argument("--dist", type=Path, default=Path("dist"), help="Built static site directory")
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def language_branch_meta(lang: str) -> dict[str, Any]:
    branches = load_json(ROOT / "config" / "branches.json")
    suffix = "cn" if lang == "cn" else "en"
    other = "en" if lang == "cn" else "cn"
    result: dict[str, Any] = {}
    for key, value in branches.items():
        result[key] = {
            "name": value[f"name_{suffix}"],
            "nameOther": value[f"name_{other}"],
            "nameEn": value["name_en"],
            "nameCn": value["name_cn"],
            "color": value["color"],
            "summary": value[f"summary_{suffix}"],
            "questions": value[f"questions_{suffix}"],
        }
    return result


def discover_entry_files(lang_root: Path) -> list[Path]:
    files: list[Path] = []
    for path in lang_root.rglob("*.md"):
        if path.name.startswith("_") or "_branches" in path.parts:
            continue
        files.append(path)
    return sorted(files)


def normalized_content_path(value: Any) -> str:
    path = str(value or "").replace("\\", "/").lstrip("/")
    if path.startswith("content/"):
        return "/" + path
    return "/content/" + path


def build_language(lang: str, content_root: Path, public_root: Path, dist_root: Path) -> dict[str, Any]:
    lang_root = content_root / lang
    if not lang_root.is_dir():
        raise FileNotFoundError(f"Markdown language folder not found: {lang_root}")

    nodes: list[dict[str, Any]] = []
    relations_by_source: dict[str, list[dict[str, Any]]] = {}
    seen_ids: set[str] = set()

    for path in discover_entry_files(lang_root):
        metadata, body = read_markdown(path)
        node_id = str(metadata.get("id", "")).strip()
        if not node_id:
            raise ValueError(f"Missing id in {path}")
        if node_id in seen_ids:
            raise ValueError(f"Duplicate node id {node_id}: {path}")
        seen_ids.add(node_id)

        kind = str(metadata.get("kind", "concept"))
        node = {
            "id": node_id,
            "name": metadata.get("name", node_id),
            "nameOther": metadata.get("name_other", ""),
            "nameAlt": metadata.get("name_other", ""),
            "nameEn": metadata.get("name_en", metadata.get("name", node_id)),
            "nameCn": metadata.get("name_cn", metadata.get("name", node_id)),
            "kind": kind,
            "kindLabel": metadata.get("kind_label") or KIND_LABELS[lang].get(kind, kind),
            "branch": metadata.get("branch"),
            "branchName": metadata.get("branch_name", "Mathematics" if lang == "en" else "数学总图"),
            "summary": metadata.get("summary", ""),
            "summaryEn": metadata.get("summary_en", ""),
            "summaryCn": metadata.get("summary_cn", ""),
            "intuition": metadata.get("intuition", ""),
            "objects": metadata.get("objects", []) or [],
            "examples": metadata.get("examples", []) or [],
            "keyIdeas": metadata.get("key_ideas", []) or [],
            "questions": metadata.get("questions", []) or [],
            "section": metadata.get("section"),
            "bookPage": metadata.get("book_page"),
            "pdfPage": metadata.get("pdf_page"),
            "pdfPageEnd": metadata.get("pdf_page_end"),
            "sourceAuthor": metadata.get("author"),
            "status": metadata.get("status"),
            "statusEn": metadata.get("status_en"),
            "statusCn": metadata.get("status_cn"),
            "level": metadata.get("level", 2),
            "val": metadata.get("value", 3.2),
            "color": metadata.get("color", "#94a3b8"),
            "keywords": metadata.get("keywords", []) or [],
            "sourceExcerptEn": metadata.get("source_excerpt_en", ""),
            "sourceSynopsisEn": metadata.get("source_synopsis_en", metadata.get("source_excerpt_en", "")),
            "outline": metadata.get("outline", []) or [],
            "contentStatus": metadata.get("content_status"),
            "translationQuality": metadata.get("translation_quality"),
            "parent": metadata.get("parent"),
            "parentArticle": metadata.get("parent_article"),
            "sourceKind": metadata.get("source_kind"),
            "sourceSha256": metadata.get("source_sha256"),
            "sourceCharacterCount": metadata.get("source_character_count"),
            "mathContentVersion": metadata.get("math_content_version"),
            "sourceCatalogId": metadata.get("source_catalog_id"),
            "definitionCount": metadata.get("definition_count", 0),
            "theoryStatementCount": metadata.get("theory_statement_count", 0),
            "formulaCount": metadata.get("formula_count", 0),
            "conceptMarkerCount": metadata.get("concept_marker_count", 0),
            "expandedReferenceCount": metadata.get("expanded_reference_count", 0),
            "formulaConfidence": metadata.get("formula_confidence", {}) or {},
            "indexPages": metadata.get("index_pages", []) or [],
            "indexContextCount": metadata.get("index_context_count", 0),
            "contentPath": normalized_content_path(metadata.get("content_path")),
            "contentHtml": markdown_to_html(body),
        }
        nodes.append(node)
        relations = metadata.get("relations", []) or []
        if not isinstance(relations, list):
            raise ValueError(f"relations must be a list in {path}")
        relations_by_source[node_id] = relations

    by_id = {node["id"]: node for node in nodes}
    links: list[dict[str, Any]] = []
    seen_links: set[tuple[str, str, str, str]] = set()
    serial = 1
    for source_id, relations in relations_by_source.items():
        for relation in relations:
            target_id = str(relation.get("target", "")).strip()
            relation_type = str(relation.get("type", "related")).strip()
            layer = str(relation.get("layer", "curated"))
            if target_id not in by_id:
                raise ValueError(f"Unknown relation target {target_id!r} from {source_id}")
            key = (source_id, target_id, relation_type, layer)
            if key in seen_links:
                continue
            seen_links.add(key)
            source = by_id[source_id]
            target = by_id[target_id]
            links.append(
                {
                    "id": f"e{serial}",
                    "source": source_id,
                    "target": target_id,
                    "sourceName": source["name"],
                    "targetName": target["name"],
                    "relation": relation_type,
                    "label": relation.get("label", relation_type),
                    "note": relation.get("note", ""),
                    "directed": bool(relation.get("directed", True)),
                    "weight": float(relation.get("weight", 1.0)),
                    "hidden": bool(relation.get("hidden", False)),
                    "layer": layer,
                    "evidenceEn": relation.get("evidence_en", []) or [],
                    "pdfPages": relation.get("pdf_pages", []) or [],
                    "count": relation.get("count"),
                }
            )
            serial += 1

    branch_meta = language_branch_meta(lang)
    unique_formula_count = None
    math_catalog_path = ROOT / "build" / "math_content_catalog.json"
    if math_catalog_path.is_file():
        try:
            unique_formula_count = int(load_json(math_catalog_path).get("meta", {}).get("formula_count") or 0)
        except (OSError, ValueError, TypeError):
            unique_formula_count = None
    formula_card_placements = sum(int(node.get("formulaCount") or 0) for node in nodes)
    payload = {
        "meta": {
            "title": "数学宇宙 3D 知识图谱" if lang == "cn" else "Math Universe - 3D Knowledge Graph",
            "version": "0.5.0",
            "language": lang,
            "source": "The Princeton Companion to Mathematics",
            "description": (
                "由中英文 Markdown 知识卡构建，包含人工语义关系与原书显式交叉引用。"
                if lang == "cn"
                else "Built from bilingual Markdown knowledge cards with curated semantic links and explicit cross-references from the book."
            ),
            "nodeCount": len(nodes),
            "linkCount": len(links),
            "curatedLinkCount": sum(link["layer"] == "curated" for link in links),
            "sourceStructureCount": sum(link["layer"] == "source-structure" for link in links),
            "sourceAlignmentCount": sum(link["layer"] == "source-alignment" for link in links),
            "bookCrossReferenceCount": sum(link["layer"] == "book-crossref" for link in links),
            "sectionNodeCount": sum(node["kind"] == "section" for node in nodes),
            "indexNodeCount": sum(node["kind"] == "index_term" for node in nodes),
            "definitionStatementCount": sum(int(node.get("definitionCount") or 0) for node in nodes),
            "theoryStatementCount": sum(int(node.get("theoryStatementCount") or 0) for node in nodes),
            "formulaCount": unique_formula_count if unique_formula_count is not None else formula_card_placements,
            "formulaCardPlacementCount": formula_card_placements,
            "sourceIndexLinkCount": sum(link["layer"] == "source-index" for link in links),
            "branches": branch_meta,
        },
        "nodes": nodes,
        "links": links,
    }

    public_data = public_root / "data" / f"mathGraph.{lang}.json"
    dump_json(public_data, payload)
    dist_root.mkdir(parents=True, exist_ok=True)
    dump_json(dist_root / "data" / f"mathGraph.{lang}.json", payload)

    public_content = public_root / "content" / lang
    copy_tree_contents(lang_root, public_content)
    copy_tree_contents(lang_root, dist_root / "content" / lang)

    print(f"[{lang}] {len(nodes)} nodes, {len(links)} links -> {public_data}")
    return payload


def main() -> int:
    args = parse_args()
    languages = [args.lang] if args.lang else ["en", "cn"]
    if args.all:
        languages = ["en", "cn"]
    content_root = resolve(args.content)
    public_root = resolve(args.public)
    dist_root = resolve(args.dist)
    public_root.mkdir(parents=True, exist_ok=True)

    try:
        reports = {lang: build_language(lang, content_root, public_root, dist_root) for lang in languages}
    except (FileNotFoundError, ValueError) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 2

    dump_json(
        ROOT / "build" / "graph_build_report.json",
        {
            lang: {
                "nodes": payload["meta"]["nodeCount"],
                "links": payload["meta"]["linkCount"],
                "book_cross_references": payload["meta"]["bookCrossReferenceCount"],
            }
            for lang, payload in reports.items()
        },
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
