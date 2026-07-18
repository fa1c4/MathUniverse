#!/usr/bin/env python3
"""Extract definition statements, mathematical formulae, theory statements, and
expanded references from the supplied Companion PDF.

This pass is deterministic and uses the PDF text layer plus typography.  It does
not use OCR or an external language model.  Formulae are transcribed to Markdown
LaTeX on a best-effort basis and retain the original Unicode transcription,
source page, bounding box, and a confidence flag for review.

The output is consumed by ``tools/enrich_math_markdown.py``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Iterator

import fitz  # PyMuPDF

from bilingual import load_exact_map, translate_title
from text_utils import dump_json, excerpt, load_json, normalize_pdf_text, normalize_space, slugify, unique


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PDF = ROOT / "source" / "The-Princeton-Companion-to-Mathematics.pdf"
DEFAULT_CATALOG = ROOT / "build" / "book_catalog.full.json"
DEFAULT_OUTPUT = ROOT / "build" / "math_content_catalog.json"
DEFAULT_REPORT = ROOT / "reports" / "math_content_extraction_report.md"

MATH_FONT_PARTS = (
    "NewMath",
    "MSAM",
    "MSBM",
    "LCIRCLE",
    "Symbol",
    "Math",
)
ITALIC_TERM_FONT = "LucidaBright-Italic"
BODY_FONT = "LucidaBright"

MATH_OPERATORS = set("=<>≤≥⩽⩾≠≈≡∈∉⊂⊆⊃⊇∪∩+-−×·*/∗^_→↦⇒⇔∞∑∫√∂∇|{}[]()")
RELATION_CHARS = set("=<>≤≥⩽⩾≠≈≡∈∉⊂⊆⊃⊇→↦⇒⇔")

DEFINITION_PATTERNS = [
    re.compile(r"\b(?:is|are)\s+(?:called|known as|defined as|defined to be|said to be)\b", re.I),
    re.compile(r"\bwe\s+(?:call|define|say that)\b", re.I),
    re.compile(r"\bmeans?\b", re.I),
    re.compile(r"\bif and only if\b", re.I),
    re.compile(r"\bdenoted by\b", re.I),
    re.compile(r"\bconsists? of\b", re.I),
]
THEORY_PATTERNS = [
    re.compile(r"\b(?:theorem|conjecture|lemma|proposition|corollary|axiom|law|principle|identity|criterion|formula)\b", re.I),
    re.compile(r"\b(?:states|asserts|shows|implies|guarantees|proves) that\b", re.I),
    re.compile(r"\bit (?:can be|is) shown that\b", re.I),
    re.compile(r"\bnecessary and sufficient\b", re.I),
]

# The PDF's large-operator font maps several glyphs to control characters.
EXTENSION_GLYPHS = {
    "\x0e": r"\sum",
    "\x03": r"\int",
    "\x02": r"\int",
    "\x18": "",
    "\x19": "",
}

UNICODE_LATEX = {
    "−": "-",
    "–": "-",
    "—": "-",
    "×": r"\times ",
    "·": r"\cdot ",
    "∗": r"\ast ",
    "≤": r"\le ",
    "⩽": r"\le ",
    "≥": r"\ge ",
    "⩾": r"\ge ",
    "≠": r"\ne ",
    "≈": r"\approx ",
    "≃": r"\simeq ",
    "≅": r"\cong ",
    "≡": r"\equiv ",
    "∈": r"\in ",
    "∉": r"\notin ",
    "⊂": r"\subset ",
    "⊆": r"\subseteq ",
    "⊃": r"\supset ",
    "⊇": r"\supseteq ",
    "∪": r"\cup ",
    "∩": r"\cap ",
    "∀": r"\forall ",
    "∃": r"\exists ",
    "¬": r"\neg ",
    "⇒": r"\Rightarrow ",
    "⇔": r"\Leftrightarrow ",
    "→": r"\to ",
    "↦": r"\mapsto ",
    "∞": r"\infty ",
    "∑": r"\sum ",
    "∫": r"\int ",
    "√": r"\sqrt{}",
    "∂": r"\partial ",
    "∇": r"\nabla ",
    "Δ": r"\Delta ",
    "π": r"\pi ",
    "Π": r"\Pi ",
    "Σ": r"\Sigma ",
    "θ": r"\theta ",
    "ϑ": r"\vartheta ",
    "λ": r"\lambda ",
    "Λ": r"\Lambda ",
    "μ": r"\mu ",
    "ν": r"\nu ",
    "φ": r"\phi ",
    "ϕ": r"\varphi ",
    "Φ": r"\Phi ",
    "ψ": r"\psi ",
    "Ψ": r"\Psi ",
    "ω": r"\omega ",
    "Ω": r"\Omega ",
    "ξ": r"\xi ",
    "δ": r"\delta ",
    "ε": r"\varepsilon ",
    "α": r"\alpha ",
    "β": r"\beta ",
    "γ": r"\gamma ",
    "ρ": r"\rho ",
    "σ": r"\sigma ",
    "τ": r"\tau ",
    "κ": r"\kappa ",
    "η": r"\eta ",
    "ζ": r"\zeta ",
    "χ": r"\chi ",
    "ι": r"\iota ",
    "ϖ": r"\varpi ",
    "±": r"\pm ",
    "∓": r"\mp ",
    "⊕": r"\oplus ",
    "⊗": r"\otimes ",
    "∘": r"\circ ",
    "°": r"^{\circ}",
    "∅": r"\varnothing ",
    "ℵ": r"\aleph ",
}

BLACKBOARD = {"R": "R", "C": "C", "Z": "Z", "Q": "Q", "N": "N", "F": "F"}
KNOWN_FUNCTIONS = {
    "sin": r"\sin",
    "cos": r"\cos",
    "tan": r"\tan",
    "sinh": r"\sinh",
    "cosh": r"\cosh",
    "tanh": r"\tanh",
    "log": r"\log",
    "ln": r"\ln",
    "exp": r"\exp",
    "det": r"\det",
    "dim": r"\dim",
    "ker": r"\ker",
    "im": r"\operatorname{im}",
    "lim": r"\lim",
    "max": r"\max",
    "min": r"\min",
    "sup": r"\sup",
    "inf": r"\inf",
    "gcd": r"\gcd",
    "tr": r"\operatorname{tr}",
}


@dataclass(frozen=True, order=True)
class Position:
    page_index: int
    column: int
    y: float


@dataclass
class SourceInterval:
    node_id: str
    section: str
    title_en: str
    title_cn: str
    branch: str
    kind: str
    start: Position
    end: Position
    article_id: str
    is_article: bool
    source_cache: str | None


@dataclass
class FormulaCandidate:
    page_index: int
    column: int
    bbox: tuple[float, float, float, float]
    spans: list[dict[str, Any]]
    raw: str
    context_en: str
    display: bool


class PageCache:
    def __init__(self, doc: fitz.Document) -> None:
        self.doc = doc
        self._lines: dict[int, list[dict[str, Any]]] = {}
        self._text: dict[int, str] = {}
        self._sentences: dict[int, list[str]] = {}

    def lines(self, page_index: int) -> list[dict[str, Any]]:
        if page_index not in self._lines:
            self._lines[page_index] = styled_lines(self.doc[page_index], page_index)
        return self._lines[page_index]

    def text(self, page_index: int) -> str:
        if page_index not in self._text:
            self._text[page_index] = normalize_pdf_text(self.doc[page_index].get_text("text", sort=True))
        return self._text[page_index]

    def sentences(self, page_index: int) -> list[str]:
        if page_index not in self._sentences:
            self._sentences[page_index] = sentence_split(self.text(page_index))
        return self._sentences[page_index]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract mathematical definitions, formulae, theory statements, and expanded references")
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PDF)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--include-index", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--max-index-contexts", type=int, default=3)
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def is_math_font(font: str) -> bool:
    return any(part.casefold() in font.casefold() for part in MATH_FONT_PARTS)


def clean_text(value: str) -> str:
    value = normalize_pdf_text(value)
    value = value.replace("\x08→", "↦").replace("\x08", "")
    for control, replacement in EXTENSION_GLYPHS.items():
        value = value.replace(control, replacement)
    value = value.replace("ˆ", "^")
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def styled_lines(page: fitz.Page, page_index: int) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    width = float(page.rect.width)
    data = page.get_text("dict")
    for block in data.get("blocks", []):
        if block.get("type", 0) != 0:
            continue
        for line in block.get("lines", []):
            spans = [dict(span) for span in line.get("spans", []) if str(span.get("text", "")).strip()]
            if not spans:
                continue
            spans.sort(key=lambda span: (float(span["bbox"][0]), float(span["bbox"][1])))
            bbox = tuple(map(float, line.get("bbox") or spans[0]["bbox"]))
            x0, y0, x1, y1 = bbox
            if y0 < 105 or y0 > 755:
                continue
            text = clean_text("".join(str(span.get("text", "")) for span in spans))
            if not text or re.fullmatch(r"\d{1,4}", text):
                continue
            rows.append(
                {
                    "page_index": page_index,
                    "pdf_page": page_index + 1,
                    "column": 0 if x0 < width * 0.5 else 1,
                    "x": x0,
                    "y": y0,
                    "bbox": bbox,
                    "text": text,
                    "spans": spans,
                }
            )
    return sorted(rows, key=lambda row: (row["column"], row["y"], row["x"]))


def interval_positions(catalog: dict[str, Any]) -> tuple[list[SourceInterval], dict[str, SourceInterval], dict[tuple[str, str | None], str]]:
    exact_map = load_exact_map()
    intervals: list[SourceInterval] = []
    by_id: dict[str, SourceInterval] = {}
    ref_to_id: dict[tuple[str, str | None], str] = {}
    for article in catalog.get("articles", []):
        article_id = str(article["id"])
        title_en = str(article["title_en"])
        title_cn = str(article.get("title_cn") or translate_title(title_en, exact_map)[0])
        start = Position(int(article["start_page_index"]), int(article["start_column"]), float(article["start_y"]))
        end = Position(int(article["end_page_index"]), int(article["end_column"]), float(article["end_y"]))
        interval = SourceInterval(
            node_id=article_id,
            section=str(article["section"]),
            title_en=title_en,
            title_cn=title_cn,
            branch=str(article.get("branch") or "foundations"),
            kind=str(article.get("kind") or "concept"),
            start=start,
            end=end,
            article_id=article_id,
            is_article=True,
            source_cache=article.get("source_cache"),
        )
        intervals.append(interval)
        by_id[article_id] = interval
        ref_to_id[(str(article["section"]), None)] = article_id

        sections = sorted(
            article.get("subsections", []),
            key=lambda item: (int(item["page_index"]), int(item["column"]), float(item["y"])),
        )
        for index, section in enumerate(sections):
            section_start = Position(int(section["page_index"]), int(section["column"]), float(section["y"]))
            section_end = (
                Position(int(sections[index + 1]["page_index"]), int(sections[index + 1]["column"]), float(sections[index + 1]["y"]))
                if index + 1 < len(sections)
                else end
            )
            section_title_en = str(section["title_en"])
            section_title_cn = str(section.get("title_cn") or translate_title(section_title_en, exact_map)[0])
            section_interval = SourceInterval(
                node_id=str(section["id"]),
                section=str(section["section"]),
                title_en=section_title_en,
                title_cn=section_title_cn,
                branch=str(section.get("branch") or article.get("branch") or "foundations"),
                kind=str(section.get("kind") or "section"),
                start=section_start,
                end=section_end,
                article_id=article_id,
                is_article=False,
                source_cache=section.get("source_cache"),
            )
            intervals.append(section_interval)
            by_id[section_interval.node_id] = section_interval
            ref_to_id[(str(article["section"]), str(section["number"]))] = section_interval.node_id
    return intervals, by_id, ref_to_id


def in_interval(pos: Position, interval: SourceInterval) -> bool:
    return interval.start <= pos < interval.end


def direct_interval_for_position(pos: Position, article_interval: SourceInterval, sections_by_article: dict[str, list[SourceInterval]]) -> SourceInterval:
    for section in sections_by_article.get(article_interval.node_id, []):
        if in_interval(pos, section):
            return section
    return article_interval


def article_for_position(pos: Position, article_intervals: list[SourceInterval]) -> SourceInterval | None:
    # Articles are already in source order. Binary search would be possible, but 192
    # intervals are small enough for a direct loop and easier to audit.
    for article in article_intervals:
        if in_interval(pos, article):
            return article
    return None


def sentence_split(text: str) -> list[str]:
    text = normalize_pdf_text(text)
    text = re.sub(r"(?<=[A-Za-z])-\s+(?=[a-z])", "", text)
    text = re.sub(r"\s*\n\s*", " ", text)
    text = normalize_space(text)
    if not text:
        return []
    # Avoid splitting after common initials and abbreviations. A sentence may still
    # contain a displayed formula; the source page remains attached for auditing.
    parts = re.split(r"(?<=[.!?])\s+(?=(?:[A-Z0-9\"“(]|It\b|This\b|The\b|A\b|An\b|If\b|For\b|We\b))", text)
    return [normalize_space(part) for part in parts if 15 <= len(normalize_space(part)) <= 1500]


def italic_terms_for_interval(cache: PageCache, interval: SourceInterval) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for page_index in range(interval.start.page_index, min(interval.end.page_index, cache.doc.page_count - 1) + 1):
        for line in cache.lines(page_index):
            pos = Position(page_index, int(line["column"]), float(line["y"]))
            if not in_interval(pos, interval):
                continue
            current: list[str] = []
            start_x = None
            for span in line["spans"] + [{"font": "", "text": "", "bbox": (0, 0, 0, 0)}]:
                font = str(span.get("font", ""))
                text = clean_text(str(span.get("text", "")))
                if ITALIC_TERM_FONT.casefold() in font.casefold() and text:
                    if start_x is None:
                        start_x = float(span["bbox"][0])
                    current.append(text)
                    continue
                if current:
                    term = normalize_space(" ".join(current)).strip(" ,.;:()[]\"“”")
                    term = re.sub(r"(?<=[A-Za-z])-\s+(?=[a-z])", "", term)
                    if 2 <= len(term) <= 120 and re.search(r"[A-Za-z]", term):
                        items.append({"term_en": term, "pdf_page": page_index + 1, "x": start_x})
                    current = []
                    start_x = None
    result: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in items:
        key = item["term_en"].casefold()
        if key in seen:
            continue
        seen.add(key)
        result.append(item)
    return result


def source_text_for_interval(interval: SourceInterval, cache: PageCache) -> str:
    if interval.source_cache:
        path = ROOT / interval.source_cache
        if path.is_file():
            return path.read_text(encoding="utf-8")
    lines: list[str] = []
    for page_index in range(interval.start.page_index, min(interval.end.page_index, cache.doc.page_count - 1) + 1):
        for line in cache.lines(page_index):
            pos = Position(page_index, int(line["column"]), float(line["y"]))
            if in_interval(pos, interval):
                lines.append(line["text"])
    return normalize_pdf_text("\n".join(lines))


def compact_statement(value: str, max_chars: int = 720) -> str:
    value = normalize_space(value)
    if len(value) <= max_chars:
        return value
    return value[:max_chars].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"


def find_term_in_sentence(sentence: str, italic_terms: list[str]) -> str:
    lowered = sentence.casefold()
    candidates = [term for term in italic_terms if term.casefold() in lowered]
    if candidates:
        return max(candidates, key=len)
    patterns = [
        re.compile(r"(?:A|An|The)\s+(.{2,90}?)\s+(?:is|are)\s+(?:called|known as|defined as|defined to be|said to be)\s+(.{2,90}?)(?:\s+if\b|\s+when\b|[.,;])", re.I),
        re.compile(r"we\s+(?:call|define)\s+(.{2,100}?)(?:\s+to be|\s+as|[.,;])", re.I),
    ]
    for pattern in patterns:
        match = pattern.search(sentence)
        if match:
            groups = [normalize_space(group).strip(" ,.;:()") for group in match.groups() if group]
            if groups:
                return min(groups, key=len)
    return ""


def translate_definition_cn(term_en: str, term_cn: str, sentence: str) -> str:
    sentence = compact_statement(sentence, 520)
    lowered = sentence.casefold()
    if " if and only if " in lowered:
        condition = sentence[lowered.find(" if and only if ") + len(" if and only if "):].rstrip(".")
        return f"{term_cn or term_en} 的充要条件为：{condition}。"
    if re.search(r"\bis (?:called|said to be)\b", lowered):
        marker = re.search(r"\bif\b|\bwhen\b", sentence, re.I)
        if marker:
            return f"当满足以下条件时，称该对象为“{term_cn or term_en}”：{sentence[marker.end():].rstrip('.')}。"
        return f"原文将该对象命名为“{term_cn or term_en}”；严格条件见英文陈述。"
    if "defined to be" in lowered or "defined as" in lowered:
        return f"“{term_cn or term_en}”按英文陈述中的等式、集合或公理条件定义。"
    if "denoted by" in lowered:
        return f"“{term_cn or term_en}”采用英文陈述中给出的记号。"
    if "means" in lowered:
        return f"“{term_cn or term_en}”的严格含义由下列英文陈述给出。"
    return f"“{term_cn or term_en}”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。"


def extract_statements(interval: SourceInterval, cache: PageCache, exact_map: dict[str, str]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    text = source_text_for_interval(interval, cache)
    sentences = sentence_split(text)
    italic_items = italic_terms_for_interval(cache, interval)
    italic_terms = [item["term_en"] for item in italic_items]

    definitions: list[dict[str, Any]] = []
    theory: list[dict[str, Any]] = []
    def_seen: set[str] = set()
    theory_seen: set[str] = set()

    page_start = interval.start.page_index + 1
    page_end = min(interval.end.page_index + 1, cache.doc.page_count)
    for sentence in sentences:
        normalized = compact_statement(sentence)
        def_score = sum(1 for pattern in DEFINITION_PATTERNS if pattern.search(normalized))
        if def_score:
            key = re.sub(r"\W+", "", normalized.casefold())
            if key not in def_seen:
                def_seen.add(key)
                term_en = find_term_in_sentence(normalized, italic_terms)
                term_cn, quality = translate_title(term_en, exact_map) if term_en else ("", "mixed-draft")
                digest = hashlib.sha1(f"{interval.node_id}|def|{normalized}".encode("utf-8")).hexdigest()[:10]
                definitions.append(
                    {
                        "id": f"def-{digest}",
                        "term_en": term_en,
                        "term_cn": term_cn,
                        "translation_quality": quality,
                        "statement_en": normalized,
                        "statement_cn": translate_definition_cn(term_en, term_cn, normalized),
                        "pdf_page_start": page_start,
                        "pdf_page_end": page_end,
                        "confidence": "high" if def_score >= 2 or "defined" in normalized.casefold() or "is called" in normalized.casefold() else "medium",
                    }
                )

        theory_score = sum(1 for pattern in THEORY_PATTERNS if pattern.search(normalized))
        if theory_score and len(normalized) >= 30:
            key = re.sub(r"\W+", "", normalized.casefold())
            if key not in theory_seen:
                theory_seen.add(key)
                digest = hashlib.sha1(f"{interval.node_id}|theory|{normalized}".encode("utf-8")).hexdigest()[:10]
                theory.append(
                    {
                        "id": f"theory-{digest}",
                        "statement_en": normalized,
                        "statement_cn": "该理论陈述保留英文原句与数学符号；中文卡片以公式、标题和关系字段提供结构化释义。",
                        "pdf_page_start": page_start,
                        "pdf_page_end": page_end,
                        "confidence": "high" if re.search(r"\b(?:theorem|conjecture|axiom|law)\b", normalized, re.I) else "medium",
                    }
                )

    concepts: list[dict[str, Any]] = []
    seen_terms: set[str] = set()
    for item in italic_items:
        term_en = item["term_en"]
        key = term_en.casefold()
        if key in seen_terms:
            continue
        seen_terms.add(key)
        term_cn, quality = translate_title(term_en, exact_map)
        concepts.append({**item, "term_cn": term_cn, "translation_quality": quality, "source": "italic-definition-marker"})
    for item in definitions:
        term_en = item.get("term_en") or ""
        if not term_en or term_en.casefold() in seen_terms:
            continue
        seen_terms.add(term_en.casefold())
        concepts.append(
            {
                "term_en": term_en,
                "term_cn": item.get("term_cn") or term_en,
                "translation_quality": item.get("translation_quality"),
                "pdf_page": item.get("pdf_page_start"),
                "source": "definition-pattern",
            }
        )
    return definitions, theory, concepts


def math_span_ratio(line: dict[str, Any]) -> tuple[int, int, float]:
    math_chars = 0
    total = 0
    for span in line["spans"]:
        text = str(span.get("text", ""))
        count = len(re.sub(r"\s+", "", text))
        total += count
        if is_math_font(str(span.get("font", ""))):
            math_chars += count
    return math_chars, total, math_chars / max(1, total)


def span_is_mathish(span: dict[str, Any]) -> bool:
    font = str(span.get("font", ""))
    text = clean_text(str(span.get("text", "")))
    if is_math_font(font):
        return True
    stripped = text.strip()
    if not stripped:
        return False
    if re.fullmatch(r"[0-9.,;:+\-−=/()\[\]{}|]+", stripped):
        return True
    if len(stripped) <= 3 and any(ch in MATH_OPERATORS for ch in stripped):
        return True
    return False




def trim_formula_spans(spans: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Trim surrounding prose while preserving the mathematical span sequence.

    Companion body lines often contain an inline formula between prose spans.  The
    PDF typography is reliable enough to locate the first and last mathematical
    tokens, including small-font subscripts/superscripts and numeric literals.
    """
    if not spans:
        return []
    sizes = [float(span.get("size", 0)) for span in spans if is_math_font(str(span.get("font", ""))) and float(span.get("size", 0)) >= 6]
    main_size = statistics.median(sizes) if sizes else max(float(span.get("size", 0)) for span in spans)

    def core(span: dict[str, Any]) -> bool:
        text = clean_text(str(span.get("text", ""))).strip()
        if not text:
            return False
        if is_math_font(str(span.get("font", ""))):
            return True
        if float(span.get("size", 0)) <= main_size * 0.84 and re.fullmatch(r"[A-Za-z0-9]+", text):
            return True
        if re.fullmatch(r"[0-9.,;:+\-−=/()\[\]{}|]+", text):
            return True
        return False

    indices = [index for index, span in enumerate(spans) if core(span)]
    if not indices:
        return spans
    return spans[min(indices) : max(indices) + 1]



def split_formula_spans(spans: list[dict[str, Any]]) -> list[list[dict[str, Any]]]:
    """Split a mixed body line at long prose spans.

    This prevents two nearby equations separated by an explanatory clause from
    being transcribed as one invalid LaTeX expression.  Short connectors such as
    ``and`` and numeric spans are retained.
    """
    if not spans:
        return []
    math_sizes = [float(span.get("size", 0)) for span in spans if is_math_font(str(span.get("font", ""))) and float(span.get("size", 0)) >= 6]
    main_size = statistics.median(math_sizes) if math_sizes else max(float(span.get("size", 0)) for span in spans)
    groups: list[list[dict[str, Any]]] = []
    current: list[dict[str, Any]] = []
    for span in spans:
        text = clean_text(str(span.get("text", ""))).strip()
        words = [w.casefold() for w in re.findall(r"[A-Za-z]{2,}", text)]
        plain_body = not is_math_font(str(span.get("font", ""))) and float(span.get("size", 0)) >= main_size * 0.86
        connector_only = bool(words) and all(w in {"and", "or", "mod", "iff"} for w in words)
        contains_numeric_math = bool(re.search(r"[0-9=<>+\-−*/]", text))
        separator = plain_body and len(words) >= 2 and not connector_only and not contains_numeric_math
        if separator:
            if current:
                groups.append(trim_formula_spans(current))
                current = []
            continue
        current.append(span)
    if current:
        groups.append(trim_formula_spans(current))
    return [group for group in groups if group and len(re.sub(r"\s+", "", raw_from_spans(group))) >= 3]

def raw_from_spans(spans: list[dict[str, Any]]) -> str:
    return clean_text("".join(str(span.get("text", "")) for span in sorted(spans, key=lambda item: (float(item["bbox"][0]), float(item["bbox"][1])))))


def extract_inline_runs(line: dict[str, Any]) -> list[list[dict[str, Any]]]:
    spans = line["spans"]
    runs: list[list[dict[str, Any]]] = []
    current: list[dict[str, Any]] = []
    for index, span in enumerate(spans):
        mathish = span_is_mathish(span)
        if mathish:
            current.append(span)
            continue
        text = clean_text(str(span.get("text", "")))
        # A short punctuation / numeric span between two math spans belongs to the run.
        next_math = index + 1 < len(spans) and span_is_mathish(spans[index + 1])
        if current and next_math and re.fullmatch(r"\s*[0-9.,:;()\[\]{}]+\s*", text):
            current.append(span)
            continue
        if current:
            runs.append(current)
            current = []
    if current:
        runs.append(current)
    result: list[list[dict[str, Any]]] = []
    for run in runs:
        raw = raw_from_spans(run)
        compact = re.sub(r"\s+", "", raw)
        has_relation = any(ch in RELATION_CHARS for ch in raw)
        has_operator = any(ch in MATH_OPERATORS for ch in raw)
        if len(compact) >= 4 and (has_relation or (has_operator and len(run) >= 3)):
            result.append(run)
    return result


def formula_lines(page_lines: list[dict[str, Any]]) -> list[list[dict[str, Any]]]:
    candidates: list[dict[str, Any]] = []
    for line in page_lines:
        math_chars, total, ratio = math_span_ratio(line)
        raw = line["text"]
        alpha_words = re.findall(r"[A-Za-z]{3,}", raw)
        has_operator = any(ch in MATH_OPERATORS for ch in raw) or any(token in raw for token in ("\\sum", "\\int"))
        centered = (line["x"] > (105 if line["column"] == 0 else 340)) and (line["bbox"][2] < (315 if line["column"] == 0 else 555))
        if has_operator and math_chars >= 2 and (ratio >= 0.34 or (centered and len(alpha_words) <= 3) or (total <= 30 and len(alpha_words) <= 2)):
            candidates.append(line)

    groups: list[list[dict[str, Any]]] = []
    for line in candidates:
        if not groups:
            groups.append([line])
            continue
        previous = groups[-1][-1]
        y_gap = float(line["bbox"][1]) - float(previous["bbox"][3])
        overlap = max(0.0, min(float(line["bbox"][2]), float(previous["bbox"][2])) - max(float(line["bbox"][0]), float(previous["bbox"][0])))
        min_width = max(1.0, min(float(line["bbox"][2]) - float(line["bbox"][0]), float(previous["bbox"][2]) - float(previous["bbox"][0])))
        same_block = line["column"] == previous["column"] and -14.0 <= y_gap <= 9.5 and (overlap / min_width >= 0.25 or abs(float(line["x"]) - float(previous["x"])) < 55)
        if same_block:
            groups[-1].append(line)
        else:
            groups.append([line])
    return groups


def merge_bbox(spans: Iterable[dict[str, Any]]) -> tuple[float, float, float, float]:
    boxes = [tuple(map(float, span["bbox"])) for span in spans]
    if not boxes:
        return (0.0, 0.0, 0.0, 0.0)
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


def context_for_lines(lines: list[dict[str, Any]], selected: list[dict[str, Any]]) -> str:
    if not selected:
        return ""
    first = lines.index(selected[0]) if selected[0] in lines else 0
    last = lines.index(selected[-1]) if selected[-1] in lines else first
    context: list[str] = []
    for idx in (first - 2, first - 1, last + 1, last + 2):
        if 0 <= idx < len(lines):
            value = lines[idx]["text"]
            if value and value not in context:
                context.append(value)
    return excerpt(" ".join(context), max_chars=460)


def formula_candidates_for_page(cache: PageCache, page_index: int) -> list[FormulaCandidate]:
    lines = cache.lines(page_index)
    result: list[FormulaCandidate] = []
    for group in formula_lines(lines):
        full_spans = trim_formula_spans([span for line in group for span in line["spans"]])
        for spans in split_formula_spans(full_spans):
            raw = raw_from_spans(spans)
            if raw:
                result.append(
                    FormulaCandidate(
                        page_index=page_index,
                        column=int(group[0]["column"]),
                        bbox=merge_bbox(spans),
                        spans=spans,
                        raw=raw,
                        context_en=context_for_lines(lines, group),
                        display=True,
                    )
                )
    display_boxes = [candidate.bbox for candidate in result]
    for line in lines:
        for run in extract_inline_runs(line):
            bbox = merge_bbox(run)
            if any(
                bbox[0] >= box[0] - 2 and bbox[2] <= box[2] + 2 and bbox[1] >= box[1] - 2 and bbox[3] <= box[3] + 2
                for box in display_boxes
            ):
                continue
            raw = raw_from_spans(run)
            if raw:
                result.append(
                    FormulaCandidate(
                        page_index=page_index,
                        column=int(line["column"]),
                        bbox=bbox,
                        spans=run,
                        raw=raw,
                        context_en=excerpt(line["text"], max_chars=360),
                        display=False,
                    )
                )
    return result


def latex_escape_text(value: str) -> str:
    value = value.replace("\\", r"\backslash ")
    value = value.replace("{", r"\{").replace("}", r"\}")
    value = value.replace("%", r"\%").replace("#", r"\#").replace("&", r"\&")
    return value


def token_text_to_latex(text: str, font: str) -> tuple[str, bool]:
    unknown_control = False
    text = text.replace("\x08→", "↦").replace("\x08", "")
    if "Extension" in font:
        converted = ""
        for ch in text:
            if ch in EXTENSION_GLYPHS:
                converted += EXTENSION_GLYPHS[ch]
            elif ord(ch) < 32:
                unknown_control = True
            else:
                converted += UNICODE_LATEX.get(ch, ch)
        return converted, unknown_control
    stripped = text.strip()
    if ("MSBM" in font or "MSAM" in font) and stripped in BLACKBOARD:
        return rf"\mathbb{{{BLACKBOARD[stripped]}}}", False

    output = ""
    for ch in text:
        if ord(ch) < 32:
            unknown_control = True
            continue
        output += UNICODE_LATEX.get(ch, ch)
    # Convert common function names only at word boundaries.
    for name, replacement in KNOWN_FUNCTIONS.items():
        output = re.sub(rf"(?<![A-Za-z]){re.escape(name)}(?![A-Za-z])", lambda _m, rep=replacement: rep, output)
    output = output.replace("ˆ", "^")
    return output, unknown_control


def spans_to_latex(spans: list[dict[str, Any]]) -> tuple[str, str, str]:
    if not spans:
        return "", "low", "empty"
    tokens: list[dict[str, Any]] = []
    main_sizes = [float(span.get("size", 0)) for span in spans if is_math_font(str(span.get("font", ""))) and float(span.get("size", 0)) >= 7]
    main_size = statistics.median(main_sizes) if main_sizes else max(float(span.get("size", 0)) for span in spans)
    base_spans = [span for span in spans if float(span.get("size", 0)) >= main_size * 0.9]
    baseline_y0 = statistics.median(float(span["bbox"][1]) for span in base_spans) if base_spans else statistics.median(float(span["bbox"][1]) for span in spans)
    baseline_y1 = statistics.median(float(span["bbox"][3]) for span in base_spans) if base_spans else statistics.median(float(span["bbox"][3]) for span in spans)

    for span in spans:
        text = str(span.get("text", ""))
        if not text.strip():
            continue
        latex, unknown = token_text_to_latex(text, str(span.get("font", "")))
        x0, y0, x1, y1 = map(float, span["bbox"])
        tokens.append(
            {
                "latex": latex,
                "raw": text,
                "font": str(span.get("font", "")),
                "size": float(span.get("size", 0)),
                "x0": x0,
                "x1": x1,
                "y0": y0,
                "y1": y1,
                "unknown": unknown,
                "used": False,
            }
        )

    # Pair vertically stacked small tokens as fractions.
    synthetic: list[dict[str, Any]] = []
    small = [token for token in tokens if token["size"] <= main_size * 0.82 and len(token["raw"].strip()) <= 14]
    for upper in small:
        if upper["used"]:
            continue
        best = None
        best_score = 999.0
        for lower in small:
            if lower is upper or lower["used"]:
                continue
            x_overlap = max(0.0, min(upper["x1"], lower["x1"]) - max(upper["x0"], lower["x0"]))
            min_width = max(0.1, min(upper["x1"] - upper["x0"], lower["x1"] - lower["x0"]))
            if x_overlap / min_width < 0.65:
                continue
            if lower["y0"] <= upper["y0"] + 2.0:
                continue
            center_gap = abs((upper["x0"] + upper["x1"]) / 2 - (lower["x0"] + lower["x1"]) / 2)
            vertical_gap = lower["y0"] - upper["y1"]
            score = center_gap + abs(vertical_gap) * 0.3
            if score < best_score and vertical_gap < main_size * 1.1:
                best = lower
                best_score = score
        if best is not None:
            upper["used"] = True
            best["used"] = True
            synthetic.append(
                {
                    "latex": rf"\frac{{{upper['latex'].strip()}}}{{{best['latex'].strip()}}}",
                    "raw": upper["raw"] + "/" + best["raw"],
                    "font": "fraction",
                    "size": main_size,
                    "x0": min(upper["x0"], best["x0"]),
                    "x1": max(upper["x1"], best["x1"]),
                    "y0": min(upper["y0"], best["y0"]),
                    "y1": max(upper["y1"], best["y1"]),
                    "unknown": upper["unknown"] or best["unknown"],
                    "used": False,
                    "synthetic": True,
                }
            )

    remaining = [token for token in tokens if not token["used"]] + synthetic
    remaining.sort(key=lambda token: (token["x0"], token["y0"]))

    pieces: list[str] = []
    pending_sup: list[str] = []
    pending_sub: list[str] = []
    unknown = False
    previous_x1 = None
    for token in remaining:
        unknown = unknown or bool(token.get("unknown"))
        latex = token["latex"]
        if not latex.strip():
            continue
        is_small = token["size"] <= main_size * 0.84 and token.get("font") != "fraction"
        if is_small and token["y1"] < baseline_y1 - main_size * 0.25:
            pending_sup.append(latex.strip())
            continue
        if is_small and token["y0"] > baseline_y0 + main_size * 0.28:
            pending_sub.append(latex.strip())
            continue
        if pending_sub and pieces:
            pieces[-1] += "_{" + " ".join(pending_sub) + "}"
            pending_sub = []
        if pending_sup and pieces:
            pieces[-1] += "^{" + " ".join(pending_sup) + "}"
            pending_sup = []
        if previous_x1 is not None and token["x0"] - previous_x1 > main_size * 0.7:
            pieces.append(" ")
        pieces.append(latex)
        previous_x1 = token["x1"]
    if pending_sub and pieces:
        pieces[-1] += "_{" + " ".join(pending_sub) + "}"
    if pending_sup and pieces:
        pieces[-1] += "^{" + " ".join(pending_sup) + "}"

    latex = "".join(pieces)
    latex = re.sub(r"\s+", " ", latex).strip()
    latex = latex.replace("\\to  ", "\\to ").replace("\\in  ", "\\in ")
    latex = re.sub(r"\^\s*\{\s*\}", "", latex)
    latex = re.sub(r"_\s*\{\s*\}", "", latex)
    # Correct a few common PDF extraction forms.
    latex = latex.replace("z¯", r"\bar z").replace("fˆ", r"\hat f").replace("gˆ", r"\hat g")
    latex = re.sub(r"\b([A-Za-z])\s*\^\s*([0-9A-Za-z])\b", r"\1^{\2}", latex)
    latex = re.sub(r"\b([A-Za-z])\s*_\s*([0-9A-Za-z])\b", r"\1_{\2}", latex)

    balanced = all(latex.count(left) == latex.count(right) for left, right in (("(", ")"), ("[", "]"), ("{", "}")))
    prose_probe = re.sub(r"\\(?:operatorname|mathbb|frac|sqrt)\s*\{[^{}]*\}", "", latex)
    prose_probe = re.sub(r"\\[A-Za-z]+", "", prose_probe)
    alpha_words = [word.casefold() for word in re.findall(r"[A-Za-z]{3,}", prose_probe)]
    prose_words = [word for word in alpha_words if word not in {"and", "or", "mod"}]
    meaningful = (
        any(ch in latex for ch in "=<>+")
        or any(token in latex for token in ("\\le", "\\ge", "\\in", "\\to", "\\int", "\\sum", "\\prod", "\\sqrt", "^{", "_{"))
    )
    confidence = "high"
    reason = "clean mathematical typography"
    if unknown or not balanced or any(ord(ch) < 32 for ch in latex):
        confidence = "low"
        reason = "unknown PDF glyph, control glyph, or unbalanced delimiters"
    elif not meaningful or len(prose_words) >= 3 or len(latex) > 700:
        confidence = "medium"
        reason = "fragment, residual prose, or long multi-line expression"
    elif latex.rstrip().endswith(("+", "-", "=", "\\cdot", "\\times")):
        confidence = "low"
        reason = "expression appears truncated"
    return latex, confidence, reason


def formula_kind(latex: str, context: str) -> str:
    lowered = context.casefold()
    if "recurrence" in lowered:
        return "recurrence"
    if "definition" in lowered or "define" in lowered or "is called" in lowered:
        return "definition"
    if "inequality" in lowered or any(token in latex for token in ("\\le", "\\ge", "<", ">")):
        return "inequality"
    if "fourier" in lowered or "transform" in lowered:
        return "transform"
    if "probability" in lowered or "distribution" in lowered:
        return "probability"
    if "matrix" in lowered or "\\begin{pmatrix}" in latex:
        return "matrix"
    if "\\int" in latex:
        return "integral"
    if "\\sum" in latex:
        return "series-or-sum"
    if "lim" in latex or "limit" in lowered:
        return "limit"
    if "=" in latex:
        return "equation-or-identity"
    return "mathematical-expression"


def extract_formulas(
    cache: PageCache,
    article_intervals: list[SourceInterval],
    sections_by_article: dict[str, list[SourceInterval]],
    entries: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    all_formulas: list[dict[str, Any]] = []
    seen_by_node: dict[str, set[str]] = defaultdict(set)
    article_page_min = min(interval.start.page_index for interval in article_intervals)
    article_page_max = max(min(interval.end.page_index, cache.doc.page_count - 1) for interval in article_intervals)
    for page_index in range(article_page_min, article_page_max + 1):
        candidates = formula_candidates_for_page(cache, page_index)
        for candidate in candidates:
            pos = Position(page_index, candidate.column, float(candidate.bbox[1]))
            article = article_for_position(pos, article_intervals)
            if article is None:
                continue
            direct = direct_interval_for_position(pos, article, sections_by_article)
            latex, confidence, reason = spans_to_latex(candidate.spans)
            raw = clean_text(candidate.raw)
            normalized = re.sub(r"\s+", "", latex or raw).casefold()
            if len(normalized) < 3 or normalized in seen_by_node[direct.node_id]:
                continue
            if not any(ch in raw for ch in MATH_OPERATORS) and not any(token in latex for token in ("\\sum", "\\int", "\\to", "\\in")):
                continue
            seen_by_node[direct.node_id].add(normalized)
            digest = hashlib.sha1(f"{direct.node_id}|{page_index}|{normalized}".encode("utf-8")).hexdigest()[:12]
            item = {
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
            }
            entries[direct.node_id]["formulas"].append(item)
            if direct.node_id != article.node_id:
                entries[article.node_id]["formula_rollup"].append(item["id"])
            all_formulas.append(item)
        if (page_index - article_page_min + 1) % 100 == 0:
            print(f"  formula pages: {page_index - article_page_min + 1}/{article_page_max - article_page_min + 1}")
    return all_formulas


def expanded_references(
    catalog: dict[str, Any],
    entries: dict[str, dict[str, Any]],
    intervals_by_id: dict[str, SourceInterval],
    ref_to_id: dict[tuple[str, str | None], str],
) -> int:
    count = 0

    def add(source_id: str, refs: list[dict[str, Any]]) -> None:
        nonlocal count
        if source_id not in entries:
            return
        for ref in refs:
            target_id = ref_to_id.get((str(ref.get("section")), str(ref.get("subsection")) if ref.get("subsection") else None))
            if not target_id or target_id == source_id or target_id not in intervals_by_id:
                continue
            target = intervals_by_id[target_id]
            item = {
                "target_id": target_id,
                "target_section": target.section,
                "target_title_en": target.title_en,
                "target_title_cn": target.title_cn,
                "target_branch": target.branch,
                "target_kind": target.kind,
                "count": int(ref.get("count") or 1),
                "pdf_pages": ref.get("pdf_pages", []) or [],
                "contexts_en": ref.get("contexts_en", []) or [],
                "contexts_cn": [
                    f"原文在 PDF 第 {page} 页显式引用“{target.title_cn}（{target.section}）”。"
                    for page in (ref.get("pdf_pages", []) or [])[:3]
                ],
            }
            entries[source_id]["references"].append(item)
            count += 1

    for article in catalog.get("articles", []):
        add(str(article["id"]), article.get("cross_references", []))
        for section in article.get("subsections", []):
            add(str(section["id"]), section.get("cross_references", []))
    return count


def parse_printed_pages(value: str, limit: int = 80) -> list[int]:
    pages: list[int] = []
    for part in re.split(r"\s*,\s*", value or ""):
        match = re.fullmatch(r"(\d{1,4})(?:[-–](\d{1,4}))?", part.strip())
        if not match:
            continue
        start_text = match.group(1)
        end_text = match.group(2)
        start = int(start_text)
        if end_text and len(end_text) < len(start_text):
            prefix = start_text[: len(start_text) - len(end_text)]
            end = int(prefix + end_text)
            if end < start:
                end += 10 ** len(end_text)
        else:
            end = int(end_text or start)
        if end < start or end - start > 200:
            continue
        pages.extend(range(start, end + 1))
        if len(pages) >= limit:
            break
    return sorted(set(pages))[:limit]


def term_context_on_page(term: str, page_sentences: list[str]) -> str:
    search_term = term
    search_term = re.sub(r",\s*the$", "", search_term, flags=re.I)
    search_term = re.sub(r"^.*?:\s*", "", search_term)
    search_term = re.sub(r"\([^)]*\)", "", search_term).strip()
    if len(search_term) < 3:
        return ""
    sentences = page_sentences
    words = [word.casefold() for word in re.findall(r"[A-Za-z]{3,}", search_term) if word.casefold() not in {"the", "and", "for", "with"}]
    if not words:
        return ""
    for sentence in sentences:
        lowered = sentence.casefold()
        if all(word in lowered for word in words[: min(3, len(words))]):
            return compact_statement(sentence, 520)
    return ""


def build_index_entries(
    catalog: dict[str, Any],
    cache: PageCache,
    article_intervals: list[SourceInterval],
    sections_by_article: dict[str, list[SourceInterval]],
    exact_map: dict[str, str],
    max_contexts: int,
) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for item in catalog.get("index_terms", []):
        term_en = normalize_space(str(item.get("term_en") or ""))
        if not term_en or len(term_en) > 180:
            continue
        printed_pages = parse_printed_pages(str(item.get("pages") or ""))
        linked: list[dict[str, Any]] = []
        contexts: list[dict[str, Any]] = []
        branch = "foundations"
        context_page_budget = max(6, max_contexts * 3)
        for page_number_index, printed_page in enumerate(printed_pages):
            pdf_page = printed_page + int(catalog.get("meta", {}).get("book_page_offset", 23))
            page_index = pdf_page - 1
            if not (0 <= page_index < cache.doc.page_count):
                continue
            # Use the center of the first column as a robust page-level anchor.
            article = article_for_position(Position(page_index, 0, 300.0), article_intervals)
            if article is None:
                article = article_for_position(Position(page_index, 1, 300.0), article_intervals)
            if article:
                direct = direct_interval_for_position(Position(page_index, 0, 300.0), article, sections_by_article)
                branch = direct.branch
                link = {
                    "target_id": direct.node_id,
                    "target_section": direct.section,
                    "target_title_en": direct.title_en,
                    "target_title_cn": direct.title_cn,
                    "pdf_page": pdf_page,
                    "book_page": printed_page,
                }
                if link not in linked:
                    linked.append(link)
            if page_number_index < context_page_budget and len(contexts) < max_contexts:
                context = term_context_on_page(term_en, cache.sentences(page_index))
                if context and all(context != existing["context_en"] for existing in contexts):
                    contexts.append({"pdf_page": pdf_page, "book_page": printed_page, "context_en": context})
        term_cn, quality = translate_title(term_en, exact_map)
        result.append(
            {
                "id": str(item.get("id") or f"index-{slugify(term_en)}"),
                "term_en": term_en,
                "term_cn": term_cn,
                "translation_quality": quality,
                "pages": str(item.get("pages") or ""),
                "printed_pages": printed_pages,
                "source_pdf_page": item.get("source_pdf_page"),
                "branch": branch,
                "linked_sources": linked[:20],
                "contexts": contexts,
                "review_status": "machine-extracted-index-entry",
            }
        )
    return result


def write_report(path: Path, payload: dict[str, Any]) -> None:
    meta = payload["meta"]
    confidence = Counter(formula["confidence"] for formula in payload.get("formulas", []))
    lines = [
        "# Mathematical content extraction report",
        "",
        f"- Source PDF pages: {meta['pdf_pages']}",
        f"- Source entries enriched: {meta['entry_count']}",
        f"- Definition statements: {meta['definition_count']}",
        f"- Theory statements: {meta['theory_statement_count']}",
        f"- Distinct concept markers: {meta['concept_marker_count']}",
        f"- Formula candidates: {meta['formula_count']}",
        f"- Expanded reference records: {meta['expanded_reference_count']}",
        f"- Printed-index entries: {meta['index_entry_count']}",
        "",
        "## Formula transcription confidence",
        "",
    ]
    lines.extend(f"- {key}: {value}" for key, value in confidence.most_common())
    lines += [
        "",
        "## Coverage and review boundary",
        "",
        "Definitions are detected from the book's italic definition markers and explicit phrases such as ‘is called’, ‘is defined’, and ‘if and only if’. Formulae are detected from mathematical fonts, operators, and display layout. The pass is intentionally broad: it retains source-page coordinates and a confidence flag because complex stacked notation can require human comparison with the PDF.",
        "",
        "The printed-index layer is preserved as an optional source layer. It includes mathematical concepts, named results, people, books, and occasional typography artefacts exactly because the source index is broader than a concept ontology.",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    args = parse_args()
    pdf_path = resolve(args.pdf).resolve()
    catalog_path = resolve(args.catalog)
    output_path = resolve(args.output)
    report_path = resolve(args.report)
    if not pdf_path.is_file():
        print(f"PDF not found: {pdf_path}", file=sys.stderr)
        return 2
    if not catalog_path.is_file():
        print(f"Catalogue not found: {catalog_path}", file=sys.stderr)
        return 2

    catalog = load_json(catalog_path)
    exact_map = load_exact_map()
    doc = fitz.open(pdf_path)
    cache = PageCache(doc)
    try:
        intervals, intervals_by_id, ref_to_id = interval_positions(catalog)
        article_intervals = sorted([interval for interval in intervals if interval.is_article], key=lambda item: item.start)
        sections_by_article: dict[str, list[SourceInterval]] = defaultdict(list)
        for interval in intervals:
            if not interval.is_article:
                sections_by_article[interval.article_id].append(interval)
        for values in sections_by_article.values():
            values.sort(key=lambda item: item.start)

        entries: dict[str, dict[str, Any]] = {
            interval.node_id: {
                "id": interval.node_id,
                "section": interval.section,
                "title_en": interval.title_en,
                "title_cn": interval.title_cn,
                "branch": interval.branch,
                "kind": interval.kind,
                "definitions": [],
                "theory_statements": [],
                "concepts": [],
                "formulas": [],
                "formula_rollup": [],
                "references": [],
            }
            for interval in intervals
        }

        print("Extracting definition and theory statements...")
        for index, interval in enumerate(intervals, 1):
            definitions, theory, concepts = extract_statements(interval, cache, exact_map)
            entries[interval.node_id]["definitions"] = definitions
            entries[interval.node_id]["theory_statements"] = theory
            entries[interval.node_id]["concepts"] = concepts
            if index % 100 == 0:
                print(f"  source entries: {index}/{len(intervals)}")

        print("Extracting formulae...")
        formulas = extract_formulas(cache, article_intervals, sections_by_article, entries)
        print("Expanding references...")
        reference_count = expanded_references(catalog, entries, intervals_by_id, ref_to_id)
        print("Building printed-index source layer...")
        # Formula extraction caches styled lines for hundreds of pages.  Release
        # that high-volume cache before the index pass, which only needs plain
        # page text and sentences.  This keeps the full 1057-page run within
        # ordinary desktop memory.
        cache._lines.clear()
        import gc
        gc.collect()
        index_entries = build_index_entries(catalog, cache, article_intervals, sections_by_article, exact_map, args.max_index_contexts) if args.include_index else []

        definition_count = sum(len(entry["definitions"]) for entry in entries.values())
        theory_count = sum(len(entry["theory_statements"]) for entry in entries.values())
        concept_count = sum(len(entry["concepts"]) for entry in entries.values())
        source_digest = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
        payload = {
            "meta": {
                "version": "0.5.0",
                "source_file": pdf_path.name,
                "source_sha256": source_digest,
                "pdf_pages": doc.page_count,
                "entry_count": len(entries),
                "definition_count": definition_count,
                "theory_statement_count": theory_count,
                "concept_marker_count": concept_count,
                "formula_count": len(formulas),
                "expanded_reference_count": reference_count,
                "index_entry_count": len(index_entries),
                "method": "PDF text layer + typography + deterministic formula transcription",
            },
            "entries": entries,
            "formulas": formulas,
            "index_entries": index_entries,
        }
        dump_json(output_path, payload)
        write_report(report_path, payload)
        print(f"Math content catalogue: {output_path}")
        print(f"Report: {report_path}")
        print(
            f"definitions={definition_count}, theory={theory_count}, concepts={concept_count}, "
            f"formulae={len(formulas)}, references={reference_count}, index={len(index_entries)}"
        )
        return 0
    finally:
        doc.close()


if __name__ == "__main__":
    raise SystemExit(main())
