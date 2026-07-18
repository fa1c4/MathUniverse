#!/usr/bin/env python3
"""Apply the deep PDF mathematics catalogue to the bilingual Markdown corpus.

The script enriches every source article / numbered-section card with:
- definition statements and source concept markers;
- page-linked formulae in Markdown LaTeX;
- theorem / conjecture / theoretical statements;
- fully expanded explicit book references with evidence contexts;
- a source-index layer generated from the printed index.

The English source wording is retained beside Chinese structural explanations so
that logical quantifiers and mathematical notation remain auditable against the
PDF.  No external language model is required.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from text_utils import dump_json, load_json, normalize_pdf_text, normalize_space, read_markdown, write_markdown

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "build" / "math_content_catalog.json"
CONTENT = ROOT / "content"
START_MARKER = "<!-- MATH-CONTENT:START -->"
END_MARKER = "<!-- MATH-CONTENT:END -->"
VERSION = "0.5.0"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Enrich bilingual Markdown with definitions, formulae, theory, references, and source index")
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--content", type=Path, default=CONTENT)
    parser.add_argument("--clean-index", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--skip-index", action="store_true")
    parser.add_argument("--only-index", action="store_true", help="Generate only the printed-index cards")
    parser.add_argument("--skip-manifest", action="store_true")
    parser.add_argument("--report", type=Path, default=ROOT / "reports" / "markdown_enrichment_report.json")
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def safe_text(value: Any) -> str:
    text = normalize_pdf_text(str(value or ""))
    text = text.replace("\x08→", "↦").replace("\x08", "")
    text = text.replace("\x0e", "∑").replace("\x03", "∫").replace("\x02", "∫")
    text = "".join(ch for ch in text if ch in "\n\t" or ord(ch) >= 32)
    return normalize_space(text)


def md_text(value: Any) -> str:
    return safe_text(value).replace("`", "ˋ")


def collect_cards(content_root: Path, lang: str) -> tuple[dict[str, Path], dict[str, Path]]:
    by_id: dict[str, Path] = {}
    by_section: dict[str, Path] = {}
    for path in sorted((content_root / lang).rglob("*.md")):
        if path.name.startswith("_") or "_branches" in path.parts or "index" in path.parts:
            continue
        metadata, _ = read_markdown(path)
        node_id = str(metadata.get("id") or "").strip()
        section = str(metadata.get("section") or "").strip()
        if node_id:
            by_id[node_id] = path
        if section and section not in by_section:
            by_section[section] = path
    return by_id, by_section


def source_aliases(entries: dict[str, dict[str, Any]], content_root: Path) -> dict[str, str]:
    en_by_id, en_by_section = collect_cards(content_root, "en")
    aliases: dict[str, str] = {}
    for source_id, entry in entries.items():
        if source_id in en_by_id:
            aliases[source_id] = source_id
            continue
        path = en_by_section.get(str(entry.get("section") or ""))
        if path:
            metadata, _ = read_markdown(path)
            aliases[source_id] = str(metadata["id"])
    return aliases


def replace_generated_section(body: str, generated: str) -> str:
    if START_MARKER in body and END_MARKER in body:
        before, rest = body.split(START_MARKER, 1)
        _, after = rest.split(END_MARKER, 1)
        return before.rstrip() + "\n\n" + generated.rstrip() + "\n" + after.lstrip("\n")
    return body.rstrip() + "\n\n" + generated.rstrip() + "\n"


def formula_rollup(entry: dict[str, Any], formula_by_id: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    formulas = list(entry.get("formulas") or [])
    seen = {str(item.get("id")) for item in formulas}
    for formula_id in entry.get("formula_rollup") or []:
        formula = formula_by_id.get(str(formula_id))
        if formula and str(formula.get("id")) not in seen:
            formulas.append(formula)
            seen.add(str(formula.get("id")))
    formulas.sort(key=lambda item: (int(item.get("pdf_page") or 0), float((item.get("bbox") or [0, 0])[1]), str(item.get("id"))))
    return formulas


def definition_block(entry: dict[str, Any], lang: str) -> list[str]:
    definitions = entry.get("definitions") or []
    heading = "严谨定义与定义性陈述" if lang == "cn" else "Rigorous definitions and definitional statements"
    lines = [f"## {heading}", ""]
    if not definitions:
        lines.append("本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。" if lang == "cn" else "No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.")
        return lines
    for index, item in enumerate(definitions, 1):
        term_en = md_text(item.get("term_en") or f"Definition {index}")
        term_cn = md_text(item.get("term_cn") or term_en)
        confidence = str(item.get("confidence") or "review")
        page_start = item.get("pdf_page_start")
        page_end = item.get("pdf_page_end")
        page_label = str(page_start) if page_start == page_end or not page_end else f"{page_start}-{page_end}"
        title = term_cn if lang == "cn" else term_en
        other = term_en if lang == "cn" else term_cn
        lines += [f"### D{index}. {title}", "", f"- **{'英文术语' if lang == 'cn' else 'Chinese term'}:** {other}", f"- **{'证据位置' if lang == 'cn' else 'Evidence'}:** PDF p.{page_label}; confidence `{confidence}`", ""]
        if lang == "cn":
            cn = md_text(item.get("statement_cn"))
            if cn:
                lines += [f"**中文结构化表述：** {cn}", ""]
            lines += ["**原文严谨表述：**", "", f"> {md_text(item.get('statement_en'))}", ""]
        else:
            lines += [md_text(item.get("statement_en")), ""]
    return lines


def formula_block(formulas: list[dict[str, Any]], lang: str) -> list[str]:
    heading = "完整公式与数学表达式" if lang == "cn" else "Formulae and mathematical expressions"
    lines = [f"## {heading}", ""]
    if not formulas:
        lines.append("本条目未检测到可稳定转写的公式。" if lang == "cn" else "No formula candidate was detected in this source interval.")
        return lines
    intro = (
        "公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。"
        if lang == "cn"
        else "Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page."
    )
    lines += [intro, ""]
    for index, item in enumerate(formulas, 1):
        kind = str(item.get("kind") or "expression")
        confidence = str(item.get("confidence") or "review")
        page = item.get("pdf_page")
        lines += [f"### F{index}. {kind} · PDF p.{page} · `{confidence}`", ""]
        latex = str(item.get("latex") or "").strip()
        if latex:
            lines += ["$$", latex, "$$", ""]
        source_unicode = md_text(item.get("source_unicode"))
        if source_unicode:
            lines += [f"- **{'原始转写' if lang == 'cn' else 'Source transcription'}:** `{source_unicode}`"]
        context = md_text(item.get("context_en"))
        if context:
            lines += [f"- **{'英文上下文' if lang == 'cn' else 'Context'}:** {context}"]
        note = md_text(item.get("transcription_note"))
        if note:
            lines += [f"- **{'转写说明' if lang == 'cn' else 'Transcription note'}:** {note}"]
        lines.append("")
    return lines


def classify_theory(statement: str) -> tuple[str, str]:
    lowered = statement.casefold()
    if "conjecture" in lowered:
        return "猜想", "Conjecture"
    if "theorem" in lowered:
        return "定理", "Theorem"
    if "lemma" in lowered:
        return "引理", "Lemma"
    if "corollary" in lowered:
        return "推论", "Corollary"
    if "axiom" in lowered:
        return "公理", "Axiom"
    if "formula" in lowered or "identity" in lowered:
        return "公式性陈述", "Formula / identity"
    return "理论陈述", "Theory statement"


def theory_block(entry: dict[str, Any], lang: str) -> list[str]:
    statements = entry.get("theory_statements") or []
    heading = "定理、命题与理论陈述" if lang == "cn" else "Theorems, propositions, and theory statements"
    lines = [f"## {heading}", ""]
    if not statements:
        lines.append("本条目未检测到显式定理性陈述。" if lang == "cn" else "No explicit theorem-like statement was detected in this source interval.")
        return lines
    for index, item in enumerate(statements, 1):
        statement = md_text(item.get("statement_en"))
        cn_kind, en_kind = classify_theory(statement)
        confidence = str(item.get("confidence") or "review")
        page_start = item.get("pdf_page_start")
        page_end = item.get("pdf_page_end")
        page_label = str(page_start) if page_start == page_end or not page_end else f"{page_start}-{page_end}"
        lines += [f"### T{index}. {cn_kind if lang == 'cn' else en_kind} · PDF p.{page_label} · `{confidence}`", ""]
        if lang == "cn":
            lines += [f"**中文导读：** 这是“{md_text(entry.get('title_cn'))}”条目中的{cn_kind}。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。", "", f"> {statement}", ""]
        else:
            lines += [statement, ""]
    return lines


def concepts_block(entry: dict[str, Any], lang: str) -> list[str]:
    concepts = entry.get("concepts") or []
    heading = "数学概念清单" if lang == "cn" else "Mathematical concept inventory"
    lines = [f"## {heading}", ""]
    if not concepts:
        lines.append("未检测到独立的斜体定义标记。" if lang == "cn" else "No distinct italic definition marker was detected.")
        return lines
    for item in concepts:
        term_en = md_text(item.get("term_en"))
        term_cn = md_text(item.get("term_cn") or term_en)
        page = item.get("pdf_page")
        label = f"{term_cn} — {term_en}" if lang == "cn" else f"{term_en} — {term_cn}"
        lines.append(f"- **{label}** · PDF p.{page}")
    return lines


def references_block(entry: dict[str, Any], aliases: dict[str, str], lang: str) -> list[str]:
    refs = entry.get("references") or []
    heading = "展开的原书交叉引用" if lang == "cn" else "Expanded source cross-references"
    lines = [f"## {heading}", ""]
    if not refs:
        lines.append("本条目没有检测到显式方括号交叉引用。" if lang == "cn" else "No explicit bracketed cross-reference was detected in this source interval.")
        return lines
    for index, ref in enumerate(refs, 1):
        target_id = aliases.get(str(ref.get("target_id")), str(ref.get("target_id")))
        title = md_text(ref.get("target_title_cn") if lang == "cn" else ref.get("target_title_en"))
        other = md_text(ref.get("target_title_en") if lang == "cn" else ref.get("target_title_cn"))
        section = md_text(ref.get("target_section"))
        pages = ", ".join(str(value) for value in ref.get("pdf_pages") or []) or "—"
        count = int(ref.get("count") or 1)
        lines += [f"### R{index}. {title} ({section})", "", f"- **{'对应英文' if lang == 'cn' else 'Chinese title'}:** {other}", f"- **{'图谱节点' if lang == 'cn' else 'Graph node'}:** `{target_id}`", f"- **{'出现次数' if lang == 'cn' else 'Occurrences'}:** {count}", f"- **{'证据 PDF 页' if lang == 'cn' else 'Evidence PDF pages'}:** {pages}"]
        contexts = ref.get("contexts_cn" if lang == "cn" else "contexts_en") or []
        for context in contexts[:6]:
            lines += [f"> {md_text(context)}"]
        lines.append("")
    return lines


def generated_body(entry: dict[str, Any], formulas: list[dict[str, Any]], aliases: dict[str, str], lang: str) -> str:
    title = entry.get("title_cn") if lang == "cn" else entry.get("title_en")
    other = entry.get("title_en") if lang == "cn" else entry.get("title_cn")
    lines = [START_MARKER, "", f"# {md_text(title)}：{'完整数学理论卡' if lang == 'cn' else 'complete mathematical theory card'}", "", f"> {'English' if lang == 'cn' else '中文'}: **{md_text(other)}**", ""]
    lines += [
        "## 来源与覆盖" if lang == "cn" else "## Source and coverage",
        "",
        f"- **{'原书位置' if lang == 'cn' else 'Source location'}:** {md_text(entry.get('section'))}",
        f"- **{'数学分支' if lang == 'cn' else 'Branch'}:** {md_text(entry.get('branch'))}",
        f"- **{'定义陈述' if lang == 'cn' else 'Definition statements'}:** {len(entry.get('definitions') or [])}",
        f"- **{'理论陈述' if lang == 'cn' else 'Theory statements'}:** {len(entry.get('theory_statements') or [])}",
        f"- **{'公式' if lang == 'cn' else 'Formulae'}:** {len(formulas)}",
        f"- **{'概念标记' if lang == 'cn' else 'Concept markers'}:** {len(entry.get('concepts') or [])}",
        f"- **{'显式引用' if lang == 'cn' else 'Explicit references'}:** {len(entry.get('references') or [])}",
        "",
    ]
    for block in (definition_block(entry, lang), formula_block(formulas, lang), theory_block(entry, lang), concepts_block(entry, lang), references_block(entry, aliases, lang)):
        lines += block + [""]
    lines += [
        "## 审核边界" if lang == "cn" else "## Verification boundary",
        "",
        (
            "定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。"
            if lang == "cn"
            else "Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF."
        ),
        "",
        END_MARKER,
    ]
    return "\n".join(lines)


def merge_reference_relations(metadata: dict[str, Any], entry: dict[str, Any], aliases: dict[str, str], lang: str) -> None:
    relations = list(metadata.get("relations") or [])
    by_key = {(str(rel.get("target")), str(rel.get("type")), str(rel.get("layer"))): rel for rel in relations}
    for ref in entry.get("references") or []:
        target = aliases.get(str(ref.get("target_id")), str(ref.get("target_id")))
        if not target or target == metadata.get("id"):
            continue
        key = (target, "cross_reference", "book-crossref")
        contexts_en = [safe_text(value) for value in ref.get("contexts_en") or [] if safe_text(value)]
        pages = sorted(set(int(value) for value in ref.get("pdf_pages") or []))
        count = int(ref.get("count") or 1)
        target_name = ref.get("target_title_cn") if lang == "cn" else ref.get("target_title_en")
        note = (
            f"原书从“{metadata.get('name')}”显式引用“{target_name}（{ref.get('target_section')}）”，聚合 {count} 次。"
            if lang == "cn"
            else f"The source explicitly points from {metadata.get('name')} to {target_name} ({ref.get('target_section')}); {count} occurrence(s) are aggregated."
        )
        relation = by_key.get(key)
        if relation is None:
            relation = {
                "target": target,
                "type": "cross_reference",
                "label": "原书交叉引用" if lang == "cn" else "book cross-reference",
                "note": note,
                "directed": True,
                "weight": 0.4,
                "hidden": False,
                "layer": "book-crossref",
            }
            relations.append(relation)
            by_key[key] = relation
        relation["note"] = note
        relation["pdf_pages"] = pages
        relation["count"] = count
        relation["evidence_en"] = contexts_en
    metadata["relations"] = relations


def enrich_source_cards(catalog: dict[str, Any], content_root: Path, aliases: dict[str, str]) -> dict[str, int]:
    formula_by_id = {str(item.get("id")): item for item in catalog.get("formulas") or []}
    counts = Counter()
    for lang in ("en", "cn"):
        by_id, _ = collect_cards(content_root, lang)
        for source_id, entry in catalog["entries"].items():
            node_id = aliases.get(source_id)
            path = by_id.get(node_id or "")
            if not path:
                counts[f"missing_{lang}"] += 1
                continue
            metadata, body = read_markdown(path)
            formulas = formula_rollup(entry, formula_by_id)
            confidence = Counter(str(item.get("confidence") or "review") for item in formulas)
            metadata["math_content_version"] = VERSION
            metadata["source_catalog_id"] = source_id
            metadata["content_status"] = "deep-source-theory-card"
            metadata["definition_count"] = len(entry.get("definitions") or [])
            metadata["theory_statement_count"] = len(entry.get("theory_statements") or [])
            metadata["formula_count"] = len(formulas)
            metadata["concept_marker_count"] = len(entry.get("concepts") or [])
            metadata["expanded_reference_count"] = len(entry.get("references") or [])
            metadata["formula_confidence"] = dict(confidence)
            concepts = entry.get("concepts") or []
            concept_names = [safe_text(item.get("term_cn") if lang == "cn" else item.get("term_en")) for item in concepts]
            metadata["objects"] = [value for value in concept_names if value][:30]
            keywords = list(metadata.get("keywords") or [])
            keywords.extend(value for value in concept_names if value)
            metadata["keywords"] = list(dict.fromkeys(keywords))[:160]
            merge_reference_relations(metadata, entry, aliases, lang)
            generated = generated_body(entry, formulas, aliases, lang)
            body = replace_generated_section(body, generated)
            write_markdown(path, metadata, body)
            counts[f"enriched_{lang}"] += 1
            counts["definitions"] += len(entry.get("definitions") or []) if lang == "en" else 0
            counts["theory"] += len(entry.get("theory_statements") or []) if lang == "en" else 0
            counts["formulas"] += len(formulas) if lang == "en" else 0
    return dict(counts)


def index_card_metadata(item: dict[str, Any], lang: str, branches: dict[str, Any], aliases: dict[str, str]) -> dict[str, Any]:
    branch = str(item.get("branch") or "foundations")
    branch_meta = branches.get(branch) or branches["foundations"]
    term_en = safe_text(item.get("term_en"))
    term_cn = safe_text(item.get("term_cn") or term_en)
    name = term_cn if lang == "cn" else term_en
    other = term_en if lang == "cn" else term_cn
    pages = item.get("printed_pages") or []
    linked = []
    seen_targets: set[str] = set()
    for source in item.get("linked_sources") or []:
        target = aliases.get(str(source.get("target_id")), str(source.get("target_id")))
        if not target or target in seen_targets:
            continue
        seen_targets.add(target)
        linked.append((target, source))
    relations: list[dict[str, Any]] = []
    for target, source in linked[:20]:
        relations.append({
            "target": target,
            "type": "indexed_at",
            "label": "索引定位" if lang == "cn" else "indexed at",
            "note": (
                f"原书印刷索引词“{name}”定位到 {source.get('target_title_cn')}（{source.get('target_section')}）。"
                if lang == "cn"
                else f"The printed index term “{name}” points to {source.get('target_title_en')} ({source.get('target_section')})."
            ),
            "directed": True,
            "weight": 0.32,
            "hidden": False,
            "layer": "source-index",
            "pdf_pages": [source.get("pdf_page")] if source.get("pdf_page") else [],
            "count": 1,
        })
    if not relations:
        relations.append({
            "target": f"branch-{branch}",
            "type": "belongs_to",
            "label": "属于" if lang == "cn" else "belongs to",
            "note": f"该索引词暂归入{branch_meta['name_cn']}。" if lang == "cn" else f"This index term is provisionally grouped under {branch_meta['name_en']}.",
            "directed": True,
            "weight": 0.2,
            "hidden": True,
            "layer": "source-index",
        })
    summary = (
        f"《The Princeton Companion to Mathematics》印刷索引词；原书页码：{item.get('pages') or '—'}。"
        if lang == "cn"
        else f"Printed index entry from The Princeton Companion to Mathematics; source pages: {item.get('pages') or '—'}."
    )
    return {
        "id": item["id"],
        "lang": lang,
        "name": name,
        "name_other": other,
        "name_cn": term_cn,
        "name_en": term_en,
        "kind": "index_term",
        "kind_label": "原书索引词" if lang == "cn" else "Printed index term",
        "branch": branch,
        "branch_name": branch_meta["name_cn" if lang == "cn" else "name_en"],
        "summary": summary,
        "summary_cn": f"原书印刷索引词；页码：{item.get('pages') or '—'}。",
        "summary_en": f"Printed source-index term; pages: {item.get('pages') or '—'}.",
        "intuition": "",
        "objects": [],
        "key_ideas": [],
        "questions": [],
        "section": f"Index · {item.get('pages') or '—'}",
        "book_page": pages[0] if pages else None,
        "book_page_end": pages[-1] if pages else None,
        "pdf_page": (pages[0] + 23) if pages else item.get("source_pdf_page"),
        "pdf_page_end": (pages[-1] + 23) if pages else item.get("source_pdf_page"),
        "author": None,
        "level": 1,
        "value": 1.25,
        "color": branch_meta["color"],
        "keywords": [term_cn, term_en, str(item.get("pages") or "")],
        "source_synopsis_en": summary if lang == "en" else f"Printed index entry: {term_en}; pages {item.get('pages') or '—'}.",
        "outline": [],
        "parent": None,
        "parent_article": None,
        "content_status": "printed-index-expanded",
        "translation_quality": item.get("translation_quality") or "mixed-draft",
        "source_kind": "printed-index",
        "source_sha256": None,
        "source_character_count": None,
        "content_path": f"{lang}/index/{item['id']}.md",
        "index_pages": pages,
        "index_context_count": len(item.get("contexts") or []),
        "relations": relations,
    }


def index_card_body(item: dict[str, Any], lang: str, aliases: dict[str, str]) -> str:
    title = item.get("term_cn") if lang == "cn" else item.get("term_en")
    other = item.get("term_en") if lang == "cn" else item.get("term_cn")
    lines = [f"# {md_text(title)}", "", f"> {'English' if lang == 'cn' else '中文'}: **{md_text(other)}**", "", "## 索引位置" if lang == "cn" else "## Index location", "", f"- **{'原书页码' if lang == 'cn' else 'Printed pages'}:** {md_text(item.get('pages') or '—')}", f"- **{'暂定分支' if lang == 'cn' else 'Provisional branch'}:** {md_text(item.get('branch'))}", ""]
    contexts = item.get("contexts") or []
    lines += ["## 原文上下文" if lang == "cn" else "## Source contexts", ""]
    if contexts:
        for context in contexts:
            lines += [f"### PDF p.{context.get('pdf_page')} / book p.{context.get('book_page')}", "", f"> {md_text(context.get('context_en'))}", ""]
    else:
        lines += ["该索引词没有稳定匹配到正文句子；仍保留原索引页码。" if lang == "cn" else "No stable sentence match was found; the printed page references are retained.", ""]
    lines += ["## 关联知识卡" if lang == "cn" else "## Linked knowledge cards", ""]
    linked_seen: set[str] = set()
    for source in item.get("linked_sources") or []:
        target = aliases.get(str(source.get("target_id")), str(source.get("target_id")))
        if not target or target in linked_seen:
            continue
        linked_seen.add(target)
        title_value = source.get("target_title_cn") if lang == "cn" else source.get("target_title_en")
        lines.append(f"- **{md_text(title_value)}** ({md_text(source.get('target_section'))}) → `{target}` · PDF p.{source.get('pdf_page')}")
    if not linked_seen:
        lines.append("- 暂无稳定定位。" if lang == "cn" else "- No stable target was resolved.")
    lines += ["", "## 说明" if lang == "cn" else "## Note", "", "此节点来自原书印刷索引。索引同时包含数学概念、定理、人名、书名和排版变体，因此默认作为可选来源层隐藏。" if lang == "cn" else "This node comes from the printed source index. The index contains mathematical concepts, named results, people, books, and typographic variants, so the layer is optional and hidden by default."]
    return "\n".join(lines)


def generate_index_cards(catalog: dict[str, Any], content_root: Path, aliases: dict[str, str], clean: bool) -> dict[str, int]:
    branches = load_json(ROOT / "config" / "branches.json")
    counts: dict[str, int] = {}
    for lang in ("en", "cn"):
        target_dir = content_root / lang / "index"
        if clean and target_dir.exists():
            shutil.rmtree(target_dir)
        target_dir.mkdir(parents=True, exist_ok=True)
        written = 0
        for item in catalog.get("index_entries") or []:
            metadata = index_card_metadata(item, lang, branches, aliases)
            write_markdown(target_dir / f"{item['id']}.md", metadata, index_card_body(item, lang, aliases))
            written += 1
        counts[f"index_{lang}"] = written
    return counts


def update_manifests(content_root: Path) -> None:
    """Write file manifests without parsing large relation-rich YAML blocks."""
    root_payload: dict[str, Any] = {"version": VERSION, "languages": {}}

    def scalar_from_front(path: Path, field: str, default: str) -> str:
        prefix = f"{field}:"
        with path.open("r", encoding="utf-8", errors="replace") as handle:
            first = handle.readline()
            if not first.startswith("---"):
                return default
            for line in handle:
                if line.startswith("---"):
                    break
                if line.startswith(prefix):
                    value = line[len(prefix):].strip().strip("'\"")
                    return value or default
        return default

    for lang in ("en", "cn"):
        files: list[str] = []
        kind_counts = Counter()
        branch_counts = Counter()
        for path in sorted((content_root / lang).rglob("*.md")):
            if path.name.startswith("_") or "_branches" in path.parts:
                continue
            files.append(str(path.relative_to(content_root)).replace("\\", "/"))
            kind_counts[scalar_from_front(path, "kind", "concept")] += 1
            branch_counts[scalar_from_front(path, "branch", "root")] += 1
        payload = {
            "version": VERSION,
            "language": lang,
            "entry_count": len(files),
            "files": files,
            "kind_counts": dict(kind_counts),
            "branch_counts": dict(branch_counts),
        }
        dump_json(content_root / lang / "manifest.json", payload)
        root_payload["languages"][lang] = {"entry_count": len(files), "manifest": f"{lang}/manifest.json"}
    dump_json(content_root / "manifest.json", root_payload)


def main() -> int:
    args = parse_args()
    catalog_path = resolve(args.catalog)
    content_root = resolve(args.content)
    if not catalog_path.is_file():
        print(f"Math content catalogue not found: {catalog_path}", file=sys.stderr)
        return 2
    catalog = load_json(catalog_path)
    aliases = source_aliases(catalog["entries"], content_root)
    if len(aliases) != len(catalog["entries"]):
        missing = sorted(set(catalog["entries"]) - set(aliases))
        print(f"Unresolved source entries: {len(missing)}", file=sys.stderr)
        for value in missing[:20]:
            print(f"  - {value}", file=sys.stderr)
        return 2

    counts: dict[str, int] = {}
    if not args.only_index:
        counts.update(enrich_source_cards(catalog, content_root, aliases))
    if not args.skip_index:
        counts.update(generate_index_cards(catalog, content_root, aliases, args.clean_index))
    if not args.skip_manifest:
        update_manifests(content_root)
    report = {
        "version": VERSION,
        "catalog": str(catalog_path.relative_to(ROOT) if catalog_path.is_relative_to(ROOT) else catalog_path),
        "source_alias_count": sum(source != target for source, target in aliases.items()),
        "source_aliases": {source: target for source, target in aliases.items() if source != target},
        "counts": counts,
    }
    dump_json(resolve(args.report), report)
    print(json.dumps(report["counts"], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
