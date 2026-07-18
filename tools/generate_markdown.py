#!/usr/bin/env python3
"""Generate bilingual, branch-organized Markdown for MathUniverse.

The generator merges three layers:

1. a curated seed graph (concepts, fields, results, applications, and semantic links),
2. every selected Companion article and every numbered subsection extracted by
   ``tools/extract_book.py``,
3. every explicit bracketed cross-reference in the source catalogue.

The release corpus contains original structural synopses and source coordinates,
not a reproduction or paragraph-by-paragraph translation of the book. Users can
optionally run ``tools/enrich_ollama.py`` to review Chinese headings and
``tools/enrich_content_ollama.py`` to create richer private bilingual summaries
with a locally installed model.
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable

from bilingual import load_exact_map, section_summary_cn, translate_title
from text_utils import article_code, dump_json, load_json, normalize_space, unique, write_markdown


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SEED = ROOT / "data" / "seedGraph.json"
DEFAULT_CATALOG = ROOT / "build" / "book_catalog.json"
DEFAULT_OUT = ROOT / "content"
DEFAULT_CONTENT_ENRICHMENT = ROOT / "config" / "content_enrichment.user.json"

KIND_CN = {
    "root": "数学总图",
    "branch": "主要分支",
    "core": "基础概念",
    "concept": "数学概念",
    "subfield": "数学领域",
    "theorem": "定理",
    "conjecture": "猜想",
    "problem": "问题",
    "paradox": "悖论",
    "application": "应用领域",
    "overview": "总览",
    "history": "历史脉络",
    "method": "方法与视角",
    "section": "原文章节",
}
KIND_EN = {
    "root": "Mathematics map",
    "branch": "Major branch",
    "core": "Foundational concept",
    "concept": "Mathematical concept",
    "subfield": "Mathematical field",
    "theorem": "Theorem",
    "conjecture": "Conjecture",
    "problem": "Problem",
    "paradox": "Paradox",
    "application": "Application area",
    "overview": "Overview",
    "history": "Historical development",
    "method": "Method and perspective",
    "section": "Source section",
}

STATUS_EN = {
    "已证明": "Proved",
    "开放问题": "Open problem",
    "理论主题": "Theoretical topic",
    "部分已证明 / 核心猜想开放": "Partly proved; central conjecture remains open",
    "研究领域": "Research area",
    "已建立理论": "Established theory",
    "特征零已证明；一般情形仍有开放问题": "Proved in characteristic zero; open cases remain in general",
    "持续研究": "Active research",
}

PART_CN = {
    "I": "导论",
    "II": "现代数学的起源",
    "III": "数学概念",
    "IV": "数学分支",
    "V": "定理与问题",
    "VI": "数学家",
    "VII": "数学的影响",
    "VIII": "最终视角",
}
PART_EN = {
    "I": "Introduction",
    "II": "Origins of Modern Mathematics",
    "III": "Mathematical Concepts",
    "IV": "Branches of Mathematics",
    "V": "Theorems and Problems",
    "VI": "Mathematicians",
    "VII": "The Influence of Mathematics",
    "VIII": "Final Perspectives",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate bilingual Markdown knowledge cards")
    parser.add_argument("--seed", type=Path, default=DEFAULT_SEED)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument(
        "--content-enrichment",
        type=Path,
        default=DEFAULT_CONTENT_ENRICHMENT,
        help="Optional local bilingual enrichment JSON produced by enrich_content_ollama.py",
    )
    parser.add_argument(
        "--enrichment",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Apply optional content enrichment when the configured file exists",
    )
    parser.add_argument("--clean", action="store_true", help="Remove existing cn/en folders before generation")
    parser.add_argument(
        "--sections",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Create one graph node for every numbered subsection",
    )
    parser.add_argument(
        "--crossrefs",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Create relations for every explicit bracketed cross-reference",
    )
    parser.add_argument(
        "--max-crossrefs-per-source",
        type=int,
        default=0,
        help="Optional safety cap; 0 keeps every extracted reference",
    )
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def load_content_enrichment(path: Path, enabled: bool = True) -> dict[str, dict[str, Any]]:
    """Load a private, user-reviewed bilingual enrichment map.

    The accepted file form is either ``{"entries": {id: payload}}`` or a plain
    ``{id: payload}`` object. Unknown fields are ignored by the generator.
    """

    if not enabled or not path.is_file():
        return {}
    payload = load_json(path)
    if isinstance(payload, dict) and isinstance(payload.get("entries"), dict):
        payload = payload["entries"]
    if not isinstance(payload, dict):
        raise ValueError(f"Content enrichment must be a JSON object: {path}")
    result: dict[str, dict[str, Any]] = {}
    for node_id, value in payload.items():
        if isinstance(value, dict):
            result[str(node_id)] = value
    return result


def string_list(value: Any, limit: int = 12) -> list[str]:
    if not isinstance(value, list):
        return []
    return unique([normalize_space(str(item)) for item in value if normalize_space(str(item))])[:limit]


def apply_content_enrichment(node: dict[str, Any], enrichment: dict[str, Any] | None) -> None:
    """Apply reviewed local-model fields without changing IDs or provenance."""

    if not enrichment:
        return
    scalar_fields = {
        "summary_cn": "summaryCn",
        "summary_en": "summaryEn",
        "intuition_cn": "intuitionCn",
        "intuition_en": "intuitionEn",
    }
    for source_key, target_key in scalar_fields.items():
        value = normalize_space(str(enrichment.get(source_key) or ""))
        if value:
            node[target_key] = value
    list_fields = {
        "objects_cn": "objectsCn",
        "objects_en": "objectsEn",
        "key_ideas_cn": "keyIdeasCn",
        "key_ideas_en": "keyIdeasEn",
        "questions_cn": "questionsCn",
        "questions_en": "questionsEn",
    }
    for source_key, target_key in list_fields.items():
        values = string_list(enrichment.get(source_key))
        if values:
            node[target_key] = values
    node["contentStatus"] = str(enrichment.get("content_status") or "local-model-bilingual-paraphrase")
    node["sourceSynopsisEn"] = str(enrichment.get("summary_en") or node.get("sourceSynopsisEn") or "")


def normalized_title(value: str) -> str:
    value = normalize_space(value).strip(' "“”‘’')
    value = value.replace("–", "-").replace("—", "-").replace("&", "and")
    value = re.sub(r"^the\s+", "", value, flags=re.IGNORECASE)
    value = re.sub(r"[^A-Za-z0-9π]+", " ", value)
    return normalize_space(value).casefold()


def source_tokens(value: str | None) -> set[str]:
    if not value:
        return set()
    result: set[str] = set()
    for match in re.finditer(r"((?:I|II|III|IV|V|VI|VII|VIII)\.\d+)(?:\s*§\s*([0-9.]+))?", value):
        code, subsection = match.groups()
        result.add(f"{code} §{subsection}" if subsection else code)
    return result


def safe_relation_note_en(source: dict[str, Any], target: dict[str, Any], label: str) -> str:
    return f"{source['nameEn']} {label} {target['nameEn']}."


def article_synopsis_en(article: dict[str, Any], node: dict[str, Any], branch_name: str) -> str:
    title = node.get("nameEn") or article.get("title_en") or node["id"]
    part = article.get("part") or article.get("section", "").split(".", 1)[0]
    if part == "I":
        return (
            f"This introductory article places {title} in the common language of mathematics. "
            "It organizes the objects, structures, questions, and methods needed to navigate later entries."
        )
    if part == "II":
        return (
            f"This historical article traces the development of {title}. It highlights the problems and conceptual "
            f"changes that helped shape modern {branch_name}."
        )
    if part == "III":
        return (
            f"{title} is presented as a central concept associated with {branch_name}. The knowledge card records "
            "its mathematical role, motivating questions, representative structure, and links to neighboring topics."
        )
    if part == "IV":
        return (
            f"This branch survey maps the central objects, questions, methods, and representative results of {title}. "
            f"It also shows how the field interacts with the wider landscape of {branch_name} and other branches."
        )
    if part == "V":
        return (
            f"This result entry situates {title} in its mathematical setting. It records whether the item is a theorem, "
            "conjecture, paradox, or problem, why it matters, and which concepts and fields it connects."
        )
    if part == "VII":
        return (
            f"This application article explains how mathematical structures and methods enter {title}. It links abstract "
            "ideas to modeling, inference, computation, or practical decision making."
        )
    if part == "VIII":
        return (
            f"This perspective article reflects on {title}. It is included as a guide to mathematical practice, learning, "
            "experimentation, communication, or the place of mathematics in culture."
        )
    return f"This source article organizes {title} within {branch_name} and records its direct connections in the atlas."


def article_synopsis_cn(article: dict[str, Any], node: dict[str, Any], branch_name: str) -> str:
    title = node.get("nameCn") or article.get("title_cn") or node["id"]
    part = article.get("part") or article.get("section", "").split(".", 1)[0]
    if part == "I":
        return f"这篇导论围绕“{title}”建立阅读现代数学所需的共同语言，并组织数学对象、结构、问题与方法。"
    if part == "II":
        return f"这篇历史文章追踪“{title}”的发展，说明关键问题和观念变化如何塑造现代{branch_name}。"
    if part == "III":
        return f"“{title}”是{branch_name}中的重要概念。本知识卡记录它的基本角色、研究问题、典型结构及跨领域联系。"
    if part == "IV":
        return f"这篇分支综述梳理“{title}”的核心对象、问题、方法和代表性结果，并标出它与其他数学分支的接口。"
    if part == "V":
        return f"该条目把“{title}”放回其数学背景中，说明它属于定理、猜想、悖论或问题中的哪一类，以及为何重要。"
    if part == "VII":
        return f"这篇应用文章说明数学结构和方法如何进入“{title}”，并连接建模、推断、计算或实际决策。"
    if part == "VIII":
        return f"这篇视角文章反思“{title}”，用于指导数学学习、解题、实验、交流和研究实践。"
    return f"该原书条目围绕“{title}”组织知识，并在{branch_name}地图中标出直接联系。"


def base_synopsis_en(node: dict[str, Any], branch_name: str) -> str:
    name = node.get("nameEn") or node.get("name") or node["id"]
    kind = KIND_EN.get(node.get("kind", "concept"), "Mathematical topic").lower()
    if node.get("kind") == "root":
        return "Mathematics is represented here as a connected system of objects, structures, transformations, questions, proofs, algorithms, and applications."
    if node.get("kind") == "branch":
        return node.get("summaryEn") or f"{name} is one of the major regions in the mathematical knowledge map."
    return (
        f"{name} is a {kind} in {branch_name}. This card records a concise conceptual role, source coordinates, "
        "guiding questions, and direct semantic relationships."
    )


def base_synopsis_cn(node: dict[str, Any], branch_name: str) -> str:
    if node.get("summary"):
        return str(node["summary"])
    name = node.get("name") or node.get("nameCn") or node["id"]
    kind = KIND_CN.get(node.get("kind", "concept"), "数学主题")
    return f"“{name}”是{branch_name}中的{kind}。本知识卡记录其基本作用、来源坐标、核心问题和直接关系。"


def section_synopsis_en(section: dict[str, Any], article: dict[str, Any], branch_name: str) -> str:
    title = section["title_en"]
    article_title = article["title_en"]
    lower = title.casefold()
    if lower.startswith("introduction") or lower == "background":
        action = "introduces the setting, motivation, and vocabulary"
    elif "example" in lower:
        action = "organizes representative examples and shows what they reveal"
    elif "application" in lower:
        action = "develops applications and explains how the underlying ideas are used"
    elif "theorem" in lower or "conjecture" in lower:
        action = "situates a major result or conjecture and its role in the surrounding theory"
    elif "proof" in lower:
        action = "organizes the proof strategy, supporting ideas, and mathematical dependencies"
    elif "classification" in lower:
        action = "studies classification, equivalence, and the invariants used to distinguish objects"
    elif "algorithm" in lower or "computation" in lower:
        action = "focuses on computation, algorithms, efficiency, or constructive procedures"
    else:
        action = "develops the topic's definitions, questions, examples, and conceptual relationships"
    return (
        f"Within “{article_title},” this section {action} for “{title}.” It is indexed as part of {branch_name} "
        "and connected to the source hierarchy and every explicit cross-reference detected in the book."
    )


def add_extra_articles(
    graph: dict[str, Any],
    articles: dict[str, dict[str, Any]],
    extras: dict[str, dict[str, Any]],
    branches: dict[str, Any],
) -> None:
    existing = {node["id"] for node in graph["nodes"]}
    for code, extra in extras.items():
        if code not in articles or extra["id"] in existing:
            continue
        article = articles[code]
        branch = extra["branch"]
        graph["nodes"].append(
            {
                "id": extra["id"],
                "name": extra["title_cn"],
                "nameEn": extra.get("title_en") or article["title_en"],
                "kind": extra.get("kind", article.get("kind", "method")),
                "branch": branch,
                "summary": extra.get("summary_cn", ""),
                "level": 1,
                "val": 5.0,
                "section": code,
                "bookPage": article.get("book_page_start"),
                "pdfPage": article.get("pdf_page_start"),
                "keywords": [extra["title_cn"], extra.get("title_en") or article["title_en"], code],
                "branchName": branches[branch]["name_cn"],
                "color": branches[branch]["color"],
                "questions": branches[branch]["questions_cn"][:3],
                "articleOverview": True,
            }
        )
        existing.add(extra["id"])


def choose_article_nodes(
    nodes: list[dict[str, Any]],
    articles: dict[str, dict[str, Any]],
    extras: dict[str, dict[str, Any]],
) -> dict[str, str]:
    by_code: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for node in nodes:
        for token in source_tokens(str(node.get("section") or "")):
            if " §" not in token:
                by_code[token].append(node)
    result: dict[str, str] = {}
    for code in articles:
        if code in extras:
            result[code] = extras[code]["id"]
            continue
        options = by_code.get(code, [])
        if not options:
            raise ValueError(f"No graph node maps to source article {code}")
        result[code] = max(
            options,
            key=lambda node: (
                int(str(node.get("section") or "").strip() == code),
                int(node.get("kind") in {"concept", "subfield", "theorem", "conjecture", "problem", "paradox", "application", "method"}),
                float(node.get("val", 0)),
            ),
        )["id"]
    return result


def enrich_base_nodes(
    graph: dict[str, Any],
    articles: dict[str, dict[str, Any]],
    code_to_node: dict[str, str],
    branches: dict[str, Any],
    content_enrichment: dict[str, dict[str, Any]],
) -> None:
    node_by_id = {node["id"]: node for node in graph["nodes"]}
    article_node_ids = set(code_to_node.values())
    for node in graph["nodes"]:
        branch = node.get("branch")
        branch_meta = branches.get(branch or "", {})
        node["nameCn"] = str(node.get("name") or node.get("nameCn") or node["id"])
        node["nameEn"] = str(node.get("nameEn") or node["nameCn"])
        node["branchNameCn"] = branch_meta.get("name_cn", "数学总图")
        node["branchNameEn"] = branch_meta.get("name_en", "Mathematics map")
        node["questionsCn"] = list(node.get("questions") or branch_meta.get("questions_cn", []))
        node["questionsEn"] = list(node.get("questionsEn") or branch_meta.get("questions_en", []))
        node["statusCn"] = node.get("status")
        node["statusEn"] = node.get("statusEn") or STATUS_EN.get(str(node.get("status") or "")) or node.get("status")
        node["intuitionCn"] = str(node.get("intuition") or "")
        node["intuitionEn"] = str(node.get("intuitionEn") or "")
        node["objectsCn"] = list(node.get("objects") or [])
        node["objectsEn"] = list(node.get("objectsEn") or [])
        node["keyIdeasCn"] = list(node.get("keyIdeasCn") or [])
        node["keyIdeasEn"] = list(node.get("keyIdeasEn") or [])
        node["contentStatus"] = node.get("contentStatus") or "curated-structural-summary"
        node["translationQuality"] = node.get("translationQuality") or "curated"
        node["outline"] = []
        node["sourceSynopsisEn"] = ""

        if node.get("kind") == "root":
            node["summaryCn"] = base_synopsis_cn(node, node["branchNameCn"])
            node["summaryEn"] = base_synopsis_en(node, node["branchNameEn"])
            continue
        if node.get("kind") == "branch":
            node["summaryCn"] = branch_meta.get("summary_cn", base_synopsis_cn(node, node["branchNameCn"]))
            node["summaryEn"] = branch_meta.get("summary_en", base_synopsis_en(node, node["branchNameEn"]))
            node["questionsCn"] = branch_meta.get("questions_cn", node["questionsCn"])
            node["questionsEn"] = branch_meta.get("questions_en", node["questionsEn"])
            continue

        code = article_code(str(node.get("section") or ""))
        article = articles.get(code or "")
        is_article_node = node["id"] in article_node_ids and article and code_to_node.get(code or "") == node["id"]
        if is_article_node and article:
            node["summaryCn"] = str(node.get("summary") or article_synopsis_cn(article, node, node["branchNameCn"]))
            node["summaryEn"] = str(node.get("summaryEn") or article_synopsis_en(article, node, node["branchNameEn"]))
            node["sourceSynopsisEn"] = article_synopsis_en(article, node, node["branchNameEn"])
            node["outline"] = [
                {
                    "number": item["number"],
                    "title_en": item["title_en"],
                    "title_cn": item.get("title_cn") or item["title_en"],
                    "pdf_page": item.get("pdf_page"),
                    "book_page": item.get("book_page"),
                }
                for item in article.get("subsections", [])
            ]
            node["sourceAuthor"] = article.get("author")
            node["sourcePdfPageStart"] = article.get("pdf_page_start")
            node["sourcePdfPageEnd"] = article.get("pdf_page_end")
            node["sourceBookPageStart"] = article.get("book_page_start")
            node["sourceBookPageEnd"] = article.get("book_page_end")
            node["sourceSha256"] = article.get("source_text_sha256")
            node["contentStatus"] = "curated-article-synopsis"
        else:
            node["summaryCn"] = base_synopsis_cn(node, node["branchNameCn"])
            node["summaryEn"] = str(node.get("summaryEn") or base_synopsis_en(node, node["branchNameEn"]))
            if article:
                node["sourceAuthor"] = article.get("author")
                node["sourcePdfPageStart"] = node.get("pdfPage") or article.get("pdf_page_start")
                node["sourcePdfPageEnd"] = article.get("pdf_page_end")
                node["sourceBookPageStart"] = node.get("bookPage") or article.get("book_page_start")
                node["sourceBookPageEnd"] = article.get("book_page_end")
                node["sourceSha256"] = article.get("source_text_sha256")

        node["keywords"] = unique(
            [
                *(node.get("keywords") or []),
                node["nameCn"],
                node["nameEn"],
                str(node.get("section") or ""),
                node["branchNameCn"],
                node["branchNameEn"],
            ]
        )
        apply_content_enrichment(node, content_enrichment.get(node["id"]))

    # Ensure article nodes carry the catalogue's canonical English title when the
    # seed uses an abbreviated display name.
    for code, node_id in code_to_node.items():
        node = node_by_id[node_id]
        article = articles[code]
        node.setdefault("sourceArticleTitleEn", article["title_en"])


def create_section_nodes(
    graph: dict[str, Any],
    articles: dict[str, dict[str, Any]],
    code_to_node: dict[str, str],
    branches: dict[str, Any],
    exact_map: dict[str, str],
    content_enrichment: dict[str, dict[str, Any]],
) -> tuple[dict[tuple[str, str], str], dict[str, str], Counter[str]]:
    section_by_ref: dict[tuple[str, str], str] = {}
    catalog_to_graph: dict[str, str] = {}
    quality_counts: Counter[str] = Counter()

    for code, article in articles.items():
        catalog_to_graph[article["id"]] = code_to_node[code]
        article_cn = graph_node_name(graph["nodes"], code_to_node[code], "cn")
        for section in article.get("subsections", []):
            title_cn, quality = translate_title(section["title_en"], exact_map)
            quality_counts[quality] += 1
            section["title_cn"] = title_cn
            branch = section.get("branch") or article.get("branch") or "foundations"
            branch_meta = branches.get(branch, branches["foundations"])
            depth = section["number"].count(".")
            node = {
                "id": section["id"],
                "name": title_cn,
                "nameCn": title_cn,
                "nameEn": section["title_en"],
                "kind": "section",
                "sourceKind": section.get("kind") or "section",
                "branch": branch,
                "branchNameCn": branch_meta["name_cn"],
                "branchNameEn": branch_meta["name_en"],
                "summaryCn": section_summary_cn(title_cn, section["title_en"], article_cn, branch_meta["name_cn"], quality),
                "summaryEn": section_synopsis_en(section, article, branch_meta["name_en"]),
                "sourceSynopsisEn": "",
                "intuitionCn": "",
                "intuitionEn": "",
                "objectsCn": [],
                "objectsEn": [],
                "keyIdeasCn": [],
                "keyIdeasEn": [],
                "questionsCn": branch_meta["questions_cn"][:3],
                "questionsEn": branch_meta["questions_en"][:3],
                "level": 3 + depth,
                "val": 2.45 if depth == 0 else max(1.55, 2.1 - 0.18 * depth),
                "section": section["section"],
                "bookPage": section.get("book_page"),
                "pdfPage": section.get("pdf_page"),
                "sourcePdfPageStart": section.get("pdf_page"),
                "sourcePdfPageEnd": section.get("pdf_page_end"),
                "sourceBookPageStart": section.get("book_page"),
                "sourceBookPageEnd": section.get("book_page_end"),
                "sourceAuthor": article.get("author"),
                "sourceSha256": section.get("source_text_sha256"),
                "sourceCharacterCount": section.get("source_character_count"),
                "parent": section.get("parent"),
                "parentArticle": code_to_node[code],
                "parentSection": code,
                "outline": [],
                "color": branch_meta["color"],
                "keywords": unique([title_cn, section["title_en"], section["section"], article_cn, article["title_en"]]),
                "statusCn": None,
                "statusEn": None,
                "contentStatus": "structural-paraphrase",
                "translationQuality": quality,
            }
            apply_content_enrichment(node, content_enrichment.get(node["id"]))
            graph["nodes"].append(node)
            section_by_ref[(code, section["number"])] = section["id"]
            catalog_to_graph[section["id"]] = section["id"]
    return section_by_ref, catalog_to_graph, quality_counts




def refresh_article_outlines(
    graph: dict[str, Any],
    articles: dict[str, dict[str, Any]],
    code_to_node: dict[str, str],
) -> None:
    """Refresh article outlines after subsection titles have been localized."""

    by_id = {node["id"]: node for node in graph["nodes"]}
    for code, article in articles.items():
        node = by_id[code_to_node[code]]
        node["outline"] = [
            {
                "number": item["number"],
                "title_en": item["title_en"],
                "title_cn": item.get("title_cn") or item["title_en"],
                "pdf_page": item.get("pdf_page"),
                "book_page": item.get("book_page"),
            }
            for item in article.get("subsections", [])
        ]


def graph_node_name(nodes: list[dict[str, Any]], node_id: str, lang: str) -> str:
    key = "nameCn" if lang == "cn" else "nameEn"
    for node in nodes:
        if node["id"] == node_id:
            return str(node.get(key) or node.get("name") or node_id)
    return node_id


def add_link(graph: dict[str, Any], link: dict[str, Any], seen: set[tuple[str, str, str, str]]) -> bool:
    key = (str(link["source"]), str(link["target"]), str(link["relation"]), str(link.get("layer", "curated")))
    if link["source"] == link["target"] or key in seen:
        return False
    seen.add(key)
    graph["links"].append(link)
    return True


def localize_existing_links(graph: dict[str, Any], relation_meta: dict[str, Any]) -> set[tuple[str, str, str, str]]:
    by_id = {node["id"]: node for node in graph["nodes"]}
    seen: set[tuple[str, str, str, str]] = set()
    normalized: list[dict[str, Any]] = []
    for link in graph.get("links", []):
        if link.get("source") not in by_id or link.get("target") not in by_id:
            continue
        relation = str(link.get("relation") or "related")
        labels = relation_meta.get(relation, {"cn": relation, "en": relation})
        source = by_id[link["source"]]
        target = by_id[link["target"]]
        item = {
            **link,
            "relation": relation,
            "labelCn": link.get("labelCn") or labels["cn"],
            "labelEn": link.get("labelEn") or labels["en"],
            "noteCn": link.get("noteCn") or link.get("note") or f"“{source['nameCn']}”与“{target['nameCn']}”存在“{labels['cn']}”关系。",
            "noteEn": link.get("noteEn") or safe_relation_note_en(source, target, labels["en"]),
            "directed": bool(link.get("directed", True)),
            "weight": float(link.get("weight", 1.0)),
            "hidden": bool(link.get("hidden", False)),
            "layer": str(link.get("layer") or "curated"),
        }
        key = (item["source"], item["target"], item["relation"], item["layer"])
        if item["source"] == item["target"] or key in seen:
            continue
        seen.add(key)
        normalized.append(item)
    graph["links"] = normalized
    return seen


def add_extra_branch_links(
    graph: dict[str, Any],
    extras: dict[str, dict[str, Any]],
    relation_meta: dict[str, Any],
    seen: set[tuple[str, str, str, str]],
) -> None:
    by_id = {node["id"]: node for node in graph["nodes"]}
    labels = relation_meta["belongs_to"]
    for code, extra in extras.items():
        source_id = extra["id"]
        target_id = f"branch-{extra['branch']}"
        if source_id not in by_id or target_id not in by_id:
            continue
        source, target = by_id[source_id], by_id[target_id]
        add_link(
            graph,
            {
                "source": source_id,
                "target": target_id,
                "relation": "belongs_to",
                "labelCn": labels["cn"],
                "labelEn": labels["en"],
                "noteCn": f"“{source['nameCn']}”作为原书文章归入“{target['nameCn']}”区域。",
                "noteEn": f"The source article on {source['nameEn']} is placed in the {target['nameEn']} region.",
                "directed": True,
                "weight": 0.72,
                "hidden": False,
                "layer": "source-structure",
            },
            seen,
        )


def add_section_hierarchy_links(
    graph: dict[str, Any],
    articles: dict[str, dict[str, Any]],
    code_to_node: dict[str, str],
    catalog_to_graph: dict[str, str],
    relation_meta: dict[str, Any],
    seen: set[tuple[str, str, str, str]],
) -> None:
    by_id = {node["id"]: node for node in graph["nodes"]}
    labels = relation_meta["belongs_to"]
    for code, article in articles.items():
        for section in article.get("subsections", []):
            source_id = section["id"]
            target_id = catalog_to_graph.get(section.get("parent") or "") or code_to_node[code]
            source, target = by_id[source_id], by_id[target_id]
            add_link(
                graph,
                {
                    "source": source_id,
                    "target": target_id,
                    "relation": "belongs_to",
                    "labelCn": labels["cn"],
                    "labelEn": labels["en"],
                    "noteCn": f"“{source['nameCn']}”是“{target['nameCn']}”之下的原文章节节点。",
                    "noteEn": f"{source['nameEn']} is a source-section node nested under {target['nameEn']}.",
                    "directed": True,
                    "weight": 0.68,
                    "hidden": False,
                    "layer": "source-structure",
                },
                seen,
            )


def add_section_semantic_links(
    graph: dict[str, Any],
    relation_meta: dict[str, Any],
    seen: set[tuple[str, str, str, str]],
) -> int:
    by_id = {node["id"]: node for node in graph["nodes"]}
    title_index: dict[str, list[str]] = defaultdict(list)
    source_index: dict[str, list[str]] = defaultdict(list)
    for node in graph["nodes"]:
        if node.get("kind") != "section":
            title_key = normalized_title(str(node.get("nameEn") or ""))
            if title_key:
                title_index[title_key].append(node["id"])
            for token in source_tokens(str(node.get("section") or "")):
                source_index[token].append(node["id"])

    labels = relation_meta["explains"]
    added = 0
    for section in [node for node in graph["nodes"] if node.get("kind") == "section"]:
        candidates: list[str] = []
        candidates.extend(title_index.get(normalized_title(section["nameEn"]), []))
        candidates.extend(source_index.get(str(section.get("section") or ""), []))
        for target_id in unique(candidates):
            if target_id in {section["id"], section.get("parentArticle")}:
                continue
            target = by_id[target_id]
            if target.get("kind") in {"root", "branch"}:
                continue
            if add_link(
                graph,
                {
                    "source": section["id"],
                    "target": target_id,
                    "relation": "explains",
                    "labelCn": labels["cn"],
                    "labelEn": labels["en"],
                    "noteCn": f"原文章节“{section['nameCn']}”直接解释或展开知识节点“{target['nameCn']}”。",
                    "noteEn": f"The source section {section['nameEn']} directly explains or develops the knowledge node {target['nameEn']}.",
                    "directed": True,
                    "weight": 0.78,
                    "hidden": False,
                    "layer": "source-alignment",
                },
                seen,
            ):
                added += 1
    return added


def reference_target(
    ref: dict[str, Any],
    code_to_node: dict[str, str],
    section_by_ref: dict[tuple[str, str], str],
) -> str | None:
    code = ref.get("section") or ref.get("target")
    subsection = ref.get("subsection")
    if subsection and (str(code), str(subsection)) in section_by_ref:
        return section_by_ref[(str(code), str(subsection))]
    return code_to_node.get(str(code))


def add_cross_reference_links(
    graph: dict[str, Any],
    articles: dict[str, dict[str, Any]],
    code_to_node: dict[str, str],
    section_by_ref: dict[tuple[str, str], str],
    relation_meta: dict[str, Any],
    seen: set[tuple[str, str, str, str]],
    max_per_source: int,
) -> int:
    by_id = {node["id"]: node for node in graph["nodes"]}
    labels = relation_meta["cross_reference"]
    added = 0

    def add_refs(source_id: str, refs: Iterable[dict[str, Any]]) -> None:
        nonlocal added
        ref_list = list(refs)
        if max_per_source > 0:
            ref_list = ref_list[:max_per_source]
        for ref in ref_list:
            target_id = reference_target(ref, code_to_node, section_by_ref)
            if not target_id or target_id not in by_id or target_id == source_id:
                continue
            source, target = by_id[source_id], by_id[target_id]
            count = int(ref.get("count") or 1)
            pages = sorted({int(page) for page in (ref.get("pdf_pages") or []) if isinstance(page, (int, float))})
            if add_link(
                graph,
                {
                    "source": source_id,
                    "target": target_id,
                    "relation": "cross_reference",
                    "labelCn": labels["cn"],
                    "labelEn": labels["en"],
                    "noteCn": f"原书在“{source['nameCn']}”中显式指向“{target['nameCn']}”（聚合 {count} 次）。",
                    "noteEn": f"The source explicitly points from {source['nameEn']} to {target['nameEn']} ({count} aggregated occurrence{'s' if count != 1 else ''}).",
                    "directed": True,
                    "weight": min(1.15, 0.32 + 0.08 * count),
                    "hidden": False,
                    "layer": "book-crossref",
                    "pdfPages": pages,
                    "count": count,
                },
                seen,
            ):
                added += 1

    for code, article in articles.items():
        add_refs(code_to_node[code], article.get("cross_references", []))
        for section in article.get("subsections", []):
            add_refs(section["id"], section.get("cross_references", []))
    return added


def finalize_links(graph: dict[str, Any]) -> None:
    for index, link in enumerate(graph["links"], 1):
        link["id"] = f"e{index}"
        link.pop("note", None)


def localized_relation(link: dict[str, Any], lang: str) -> dict[str, Any]:
    suffix = "Cn" if lang == "cn" else "En"
    result = {
        "target": link["target"],
        "type": link["relation"],
        "label": link.get(f"label{suffix}") or link["relation"],
        "note": link.get(f"note{suffix}") or "",
        "directed": bool(link.get("directed", True)),
        "weight": float(link.get("weight", 1.0)),
        "hidden": bool(link.get("hidden", False)),
        "layer": link.get("layer", "curated"),
    }
    if link.get("pdfPages"):
        result["pdf_pages"] = link["pdfPages"]
    if link.get("count") is not None:
        result["count"] = link["count"]
    return result


def node_front_matter(node: dict[str, Any], outgoing: list[dict[str, Any]], lang: str, content_path: str) -> dict[str, Any]:
    cn = lang == "cn"
    return {
        "id": node["id"],
        "lang": lang,
        "name": node["nameCn"] if cn else node["nameEn"],
        "name_other": node["nameEn"] if cn else node["nameCn"],
        "name_cn": node["nameCn"],
        "name_en": node["nameEn"],
        "kind": node.get("kind", "concept"),
        "kind_label": KIND_CN.get(node.get("kind", "concept"), node.get("kind")) if cn else KIND_EN.get(node.get("kind", "concept"), node.get("kind")),
        "branch": node.get("branch"),
        "branch_name": node.get("branchNameCn") if cn else node.get("branchNameEn"),
        "summary": node.get("summaryCn", "") if cn else node.get("summaryEn", ""),
        "summary_cn": node.get("summaryCn", ""),
        "summary_en": node.get("summaryEn", ""),
        "intuition": node.get("intuitionCn", "") if cn else node.get("intuitionEn", ""),
        "objects": node.get("objectsCn", []) if cn else node.get("objectsEn", []),
        "key_ideas": node.get("keyIdeasCn", []) if cn else node.get("keyIdeasEn", []),
        "questions": node.get("questionsCn", []) if cn else node.get("questionsEn", []),
        "section": node.get("section"),
        "book_page": node.get("bookPage") or node.get("sourceBookPageStart"),
        "book_page_end": node.get("sourceBookPageEnd"),
        "pdf_page": node.get("pdfPage") or node.get("sourcePdfPageStart"),
        "pdf_page_end": node.get("sourcePdfPageEnd"),
        "author": node.get("sourceAuthor"),
        "status": node.get("statusCn") if cn else node.get("statusEn"),
        "status_cn": node.get("statusCn"),
        "status_en": node.get("statusEn"),
        "level": node.get("level", 2),
        "value": node.get("val", 3.2),
        "color": node.get("color", "#94a3b8"),
        "keywords": node.get("keywords", []),
        "source_synopsis_en": node.get("sourceSynopsisEn", ""),
        "outline": node.get("outline", []),
        "parent": node.get("parent"),
        "parent_article": node.get("parentArticle"),
        "content_status": node.get("contentStatus", "structural-paraphrase"),
        "translation_quality": node.get("translationQuality", "curated"),
        "source_kind": node.get("sourceKind"),
        "source_sha256": node.get("sourceSha256"),
        "source_character_count": node.get("sourceCharacterCount"),
        "content_path": content_path,
        "relations": [localized_relation(link, lang) for link in outgoing],
    }


def relation_bullets(outgoing: list[dict[str, Any]], by_id: dict[str, dict[str, Any]], lang: str, limit: int = 24) -> list[str]:
    cn = lang == "cn"
    bullets: list[str] = []
    for link in outgoing[:limit]:
        target = by_id[link["target"]]
        label = link["labelCn"] if cn else link["labelEn"]
        note = link["noteCn"] if cn else link["noteEn"]
        name = target["nameCn"] if cn else target["nameEn"]
        bullets.append(f"- **{label}** → **{name}**：{note}" if cn else f"- **{label}** → **{name}**: {note}")
    if len(outgoing) > limit:
        bullets.append(
            f"- 另有 **{len(outgoing) - limit}** 条关系保存在 YAML 元数据中。"
            if cn
            else f"- **{len(outgoing) - limit}** additional relations are retained in the YAML metadata."
        )
    return bullets


def node_body(node: dict[str, Any], outgoing: list[dict[str, Any]], by_id: dict[str, dict[str, Any]], lang: str) -> str:
    cn = lang == "cn"
    name = node["nameCn"] if cn else node["nameEn"]
    other = node["nameEn"] if cn else node["nameCn"]
    summary = node.get("summaryCn", "") if cn else node.get("summaryEn", "")
    branch = node.get("branchNameCn") if cn else node.get("branchNameEn")
    kind = KIND_CN.get(node.get("kind", "concept"), node.get("kind")) if cn else KIND_EN.get(node.get("kind", "concept"), node.get("kind"))
    questions = node.get("questionsCn", []) if cn else node.get("questionsEn", [])
    intuition = node.get("intuitionCn", "") if cn else node.get("intuitionEn", "")
    objects = node.get("objectsCn", []) if cn else node.get("objectsEn", [])
    key_ideas = node.get("keyIdeasCn", []) if cn else node.get("keyIdeasEn", [])
    outline = node.get("outline", [])
    relation_lines = relation_bullets(outgoing, by_id, lang)

    if cn:
        lines = [
            f"# {name}",
            "",
            f"> English: **{other}**",
            "",
            "## 概览",
            "",
            summary,
            "",
            "## 知识地图坐标",
            "",
            f"- 类型：**{kind}**",
            f"- 分支：**{branch or '数学总图'}**",
            f"- 原书位置：**{node.get('section') or '结构化扩展节点'}**",
            f"- 书中页码：**{node.get('bookPage') or node.get('sourceBookPageStart') or '—'}**",
            f"- PDF 页码：**{node.get('pdfPage') or node.get('sourcePdfPageStart') or '—'}**",
        ]
        if node.get("sourceAuthor"):
            lines.append(f"- 作者：**{node['sourceAuthor']}**")
        if node.get("parentArticle"):
            parent = by_id.get(node["parentArticle"])
            if parent:
                lines.append(f"- 所属文章：**{parent['nameCn']}** / {parent['nameEn']}")
        if intuition:
            lines += ["", "## 直觉", "", str(intuition)]
        if objects:
            lines += ["", "## 主要数学对象", "", *[f"- {item}" for item in objects]]
        if key_ideas:
            lines += ["", "## 核心思想", "", *[f"- {item}" for item in key_ideas]]
        if questions:
            lines += ["", "## 核心问题", "", *[f"- {item}" for item in questions]]
        if outline:
            lines += ["", "## 原文章节结构", ""]
            for item in outline:
                title = item.get("title_cn") or item.get("title_en") or ""
                page = f"（PDF p.{item['pdf_page']}）" if item.get("pdf_page") else ""
                lines.append(f"- **{item.get('number', '')} {title}** {page}".rstrip())
        lines += ["", "## 直接联系", "", *(relation_lines or ["- 当前没有直接关系。"])]
        if node.get("translationQuality") == "mixed-draft":
            lines += ["", "## 翻译状态", "", "中文标题由可复现术语表生成，已标记为可人工复核的草稿；英文标题与原书目录保持一致。"]
        lines += [
            "",
            "## 来源与范围",
            "",
            "本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。",
        ]
    else:
        lines = [
            f"# {name}",
            "",
            f"> 中文：**{other}**",
            "",
            "## Overview",
            "",
            summary,
            "",
            "## Knowledge-map coordinates",
            "",
            f"- Type: **{kind}**",
            f"- Branch: **{branch or 'Mathematics map'}**",
            f"- Source location: **{node.get('section') or 'structured extension node'}**",
            f"- Printed page: **{node.get('bookPage') or node.get('sourceBookPageStart') or '—'}**",
            f"- PDF page: **{node.get('pdfPage') or node.get('sourcePdfPageStart') or '—'}**",
        ]
        if node.get("sourceAuthor"):
            lines.append(f"- Author: **{node['sourceAuthor']}**")
        if node.get("parentArticle"):
            parent = by_id.get(node["parentArticle"])
            if parent:
                lines.append(f"- Parent article: **{parent['nameEn']}** / {parent['nameCn']}")
        if intuition:
            lines += ["", "## Intuition", "", str(intuition)]
        if objects:
            lines += ["", "## Main mathematical objects", "", *[f"- {item}" for item in objects]]
        if key_ideas:
            lines += ["", "## Key ideas", "", *[f"- {item}" for item in key_ideas]]
        if questions:
            lines += ["", "## Guiding questions", "", *[f"- {item}" for item in questions]]
        if outline:
            lines += ["", "## Source article outline", ""]
            for item in outline:
                title = item.get("title_en") or ""
                page = f"(PDF p.{item['pdf_page']})" if item.get("pdf_page") else ""
                lines.append(f"- **{item.get('number', '')} {title}** {page}".rstrip())
        lines += ["", "## Direct connections", "", *(relation_lines or ["- No direct relation is currently recorded."])]
        lines += [
            "",
            "## Provenance and scope",
            "",
            "This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.",
        ]
    return "\n".join(lines)


def write_indexes(
    out_root: Path,
    lang: str,
    nodes: list[dict[str, Any]],
    links: list[dict[str, Any]],
    branches: dict[str, Any],
) -> None:
    cn = lang == "cn"
    by_branch: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for node in nodes:
        by_branch[node.get("branch") or "root"].append(node)
    index_dir = out_root / lang / "_branches"
    index_dir.mkdir(parents=True, exist_ok=True)
    for branch, items in sorted(by_branch.items()):
        branch_name = "数学总图" if branch == "root" and cn else "Mathematics map" if branch == "root" else branches[branch]["name_cn" if cn else "name_en"]
        lines = [f"# {branch_name}", "", f"{'节点数' if cn else 'Nodes'}: **{len(items)}**", ""]
        for node in sorted(items, key=lambda item: (str(item.get("section") or "ZZZ"), item["nameEn"])):
            name = node["nameCn"] if cn else node["nameEn"]
            lines.append(f"- `{node['id']}` — **{name}** ({node.get('section') or node.get('kind')})")
        (index_dir / f"{branch}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    relation_counts = Counter(link["relation"] for link in links)
    relation_lines = ["# 关系总表" if cn else "# Relation inventory", ""]
    for relation, count in relation_counts.most_common():
        relation_lines.append(f"- `{relation}`: **{count}**")
    (out_root / lang / "_relations.md").write_text("\n".join(relation_lines) + "\n", encoding="utf-8")


def main() -> int:
    args = parse_args()
    seed_path, catalog_path, out_root = map(resolve, (args.seed, args.catalog, args.out))
    enrichment_path = resolve(args.content_enrichment)
    branches = load_json(ROOT / "config" / "branches.json")
    relation_meta = load_json(ROOT / "config" / "relations.json")
    extras = load_json(ROOT / "config" / "extra_articles.json")
    seed = load_json(seed_path)
    catalog = load_json(catalog_path)
    content_enrichment = load_content_enrichment(enrichment_path, args.enrichment)
    articles = {article["section"]: article for article in catalog.get("articles", [])}
    if not articles:
        raise SystemExit(f"No articles found in {catalog_path}")

    graph = {"nodes": copy.deepcopy(seed["nodes"]), "links": copy.deepcopy(seed["links"])}
    add_extra_articles(graph, articles, extras, branches)
    code_to_node = choose_article_nodes(graph["nodes"], articles, extras)
    enrich_base_nodes(graph, articles, code_to_node, branches, content_enrichment)

    section_by_ref: dict[tuple[str, str], str] = {}
    catalog_to_graph = {article["id"]: code_to_node[code] for code, article in articles.items()}
    translation_quality: Counter[str] = Counter()
    if args.sections:
        exact_map = load_exact_map(seed_path, ROOT / "config" / "extra_articles.json")
        section_by_ref, catalog_to_graph, translation_quality = create_section_nodes(
            graph, articles, code_to_node, branches, exact_map, content_enrichment
        )
        refresh_article_outlines(graph, articles, code_to_node)

    seen = localize_existing_links(graph, relation_meta)
    add_extra_branch_links(graph, extras, relation_meta, seen)
    if args.sections:
        add_section_hierarchy_links(graph, articles, code_to_node, catalog_to_graph, relation_meta, seen)
        semantic_alignment_count = add_section_semantic_links(graph, relation_meta, seen)
    else:
        semantic_alignment_count = 0
    if args.crossrefs:
        book_crossref_count = add_cross_reference_links(
            graph,
            articles,
            code_to_node,
            section_by_ref,
            relation_meta,
            seen,
            args.max_crossrefs_per_source,
        )
    else:
        book_crossref_count = 0
    finalize_links(graph)

    if args.clean:
        for lang in ("cn", "en"):
            target = out_root / lang
            if target.exists():
                shutil.rmtree(target)

    by_id = {node["id"]: node for node in graph["nodes"]}
    outgoing: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for link in graph["links"]:
        outgoing[link["source"]].append(link)
    for links in outgoing.values():
        links.sort(key=lambda item: (item.get("layer") == "book-crossref", item["relation"], by_id[item["target"]]["nameEn"]))

    manifests: dict[str, Any] = {}
    for lang in ("cn", "en"):
        entries: list[dict[str, Any]] = []
        for node in sorted(graph["nodes"], key=lambda item: item["id"]):
            branch_folder = node.get("branch") or "root"
            relative = Path(lang) / branch_folder / f"{node['id']}.md"
            metadata = node_front_matter(node, outgoing.get(node["id"], []), lang, relative.as_posix())
            body = node_body(node, outgoing.get(node["id"], []), by_id, lang)
            write_markdown(out_root / relative, metadata, body)
            entries.append(
                {
                    "id": node["id"],
                    "path": relative.as_posix(),
                    "kind": node.get("kind"),
                    "branch": node.get("branch"),
                    "section": node.get("section"),
                    "content_status": node.get("contentStatus"),
                    "translation_quality": node.get("translationQuality"),
                }
            )
        write_indexes(out_root, lang, graph["nodes"], graph["links"], branches)
        manifest = {
            "language": lang,
            "nodes": len(graph["nodes"]),
            "relations": len(graph["links"]),
            "entries": entries,
        }
        dump_json(out_root / lang / "manifest.json", manifest)
        manifests[lang] = manifest

    manifest = {
        "version": "0.4.0",
        "source": catalog.get("meta", {}).get("source_file"),
        "coverage": catalog.get("meta", {}).get("coverage"),
        "source_articles": len(articles),
        "source_subsections": sum(len(article.get("subsections", [])) for article in articles.values()),
        "nodes_per_language": len(graph["nodes"]),
        "relations_per_language": len(graph["links"]),
        "book_cross_reference_relations": book_crossref_count,
        "semantic_section_alignments": semantic_alignment_count,
        "content_enrichment_entries": len(content_enrichment),
        "translation_quality": dict(translation_quality),
        "languages": {lang: {"nodes": value["nodes"], "relations": value["relations"]} for lang, value in manifests.items()},
        "scope_note": "Original structural synopses; not a reproduction or paragraph-by-paragraph translation of the source book.",
    }
    dump_json(out_root / "manifest.json", manifest)
    dump_json(ROOT / "build" / "generation_report.json", manifest)

    print(f"Generated {len(graph['nodes'])} nodes and {len(graph['links'])} relations per language.")
    print(f"Articles: {manifest['source_articles']}; numbered subsections: {manifest['source_subsections']}")
    print(f"Book cross-reference relations: {book_crossref_count}; section alignments: {semantic_alignment_count}")
    if translation_quality:
        print("Chinese title quality:", ", ".join(f"{key}={value}" for key, value in translation_quality.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
