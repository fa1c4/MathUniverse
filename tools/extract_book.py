#!/usr/bin/env python3
"""Extract a structured mathematics catalogue from the supplied Companion PDF.

The extractor uses the PDF text layer and typography; OCR is deliberately avoided.
By default it stores concise metadata and short source synopses, not a copy of the
book.  ``--cache-text`` can save local article/section text for an enrichment model.

Coverage contract
-----------------
* every level-3 article in the PDF outline for the selected Parts;
* every typographically numbered subsection detected inside those articles;
* every explicit bracketed cross-reference such as ``[III.88]`` or
  ``[IV.1 §7]``;
* optionally, candidate terms from the printed index (heuristic and reviewable).

This is a defensible structural notion of "all".  No automatic extractor can prove
that every noun phrase in prose is a distinct mathematical concept.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

import fitz  # PyMuPDF

from text_utils import dump_json, excerpt, normalize_pdf_text, normalize_space, sentence_summary, slugify


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PDF = ROOT / "source" / "The-Princeton-Companion-to-Mathematics.pdf"
DEFAULT_OUTPUT = ROOT / "build" / "book_catalog.json"
DEFAULT_REPORT = ROOT / "reports" / "extraction_report.md"
DEFAULT_SEED = ROOT / "data" / "seedGraph.json"
DEFAULT_CACHE = ROOT / "work" / "source_text"

PART_ORDER = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]

# Corrections for isolated typography artefacts in this PDF edition.
SECTION_TITLE_OVERRIDES: dict[str, str] = {
    "IV.13 §4.4": "Cosmology",
}
DEFAULT_PARTS = ["I", "II", "III", "IV", "V", "VII", "VIII"]
PART_NAMES = {
    "I": "Introduction",
    "II": "Origins of Modern Mathematics",
    "III": "Mathematical Concepts",
    "IV": "Branches of Mathematics",
    "V": "Theorems and Problems",
    "VI": "Mathematicians",
    "VII": "The Influence of Mathematics",
    "VIII": "Final Perspectives",
}
PART_KIND = {
    "I": "overview",
    "II": "history",
    "III": "concept",
    "IV": "subfield",
    "V": "theorem",
    "VI": "person",
    "VII": "application",
    "VIII": "method",
}

ARTICLE_RE = re.compile(r"^((?:I|II|III|IV|V|VI|VII|VIII)\.\d+)\s+(.+)$")
CROSS_REF_RE = re.compile(r"\[((?:I|II|III|IV|V|VI|VII|VIII)\.\d+)(?:\s+§+\s*([0-9.]+))?[^\]]*\]")
NUMBERED_HEADING_RE = re.compile(r"^(\d+(?:\.\d+)*)\s+(.+\S)$")
PAGE_RANGE_RE = re.compile(r"\b\d{1,4}(?:[-–]\d{1,4})?(?:,\s*\d{1,4}(?:[-–]\d{1,4})?)*\b")

KEYWORD_BRANCHES: list[tuple[str, tuple[str, ...]]] = [
    ("math-physics", ("quantum", "relativity", "einstein", "hamilton", "schrödinger", "schrodinger", "physics", "ising", "phase transition", "string theory")),
    ("dynamics-pde", ("partial differential", "differential equation", "dynamics", "chaos", "wave", "heat equation", "navier", "soliton", "flow", "ergodic")),
    ("number-theory", ("number theory", "prime", "integer", "diophantine", "arithmetic", "number field", "zeta", "modular form", "elliptic curve", "continued fraction", "l-function")),
    ("topology", ("topology", "homotopy", "homology", "cohomology", "knot", "covering space", "fundamental group", "index theorem")),
    ("geometry", ("geometry", "manifold", "curvature", "riemann", "projective", "hyperbolic", "sphere", "symplectic", "variety", "scheme", "moduli", "calabi")),
    ("algebra", ("algebra", "group", "ring", "field", "module", "representation", "matrix", "determinant", "galois", "lie theory", "tensor", "operator algebra")),
    ("analysis", ("analysis", "limit", "continuity", "differentiation", "integration", "fourier", "harmonic", "operator", "banach", "hilbert", "measure", "function space", "holomorphic", "inequality")),
    ("combinatorics", ("combinator", "graph", "counting", "enumerative", "extremal", "design", "matroid", "partition", "ramsey")),
    ("probability", ("probability", "random", "stochastic", "distribution", "brownian", "bayesian", "statistics", "central limit")),
    ("computation", ("algorithm", "computation", "complexity", "numerical", "optimization", "simplex", "fast fourier", "turing", "halting")),
    ("foundations", ("logic", "set theory", "axiom", "proof", "model theory", "cardinal", "ordinal", "computability", "formal", "choice")),
    ("applications", ("biology", "chemistry", "money", "economic", "medical", "music", "art", "traffic", "network", "cryptography", "information", "finance")),
]


@dataclass(frozen=True)
class Position:
    page_index: int
    column: int
    y: float

    def as_tuple(self) -> tuple[int, int, float]:
        return (self.page_index, self.column, self.y)


class PageLineCache:
    def __init__(self, doc: fitz.Document) -> None:
        self.doc = doc
        self._cache: dict[int, list[dict[str, Any]]] = {}

    def get(self, page_index: int) -> list[dict[str, Any]]:
        if page_index not in self._cache:
            self._cache[page_index] = page_styled_lines(self.doc[page_index], page_index)
        return self._cache[page_index]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract the Companion's articles, subsections, and explicit cross-references")
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PDF, help="Path to the supplied PDF")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Compact catalogue JSON")
    parser.add_argument("--seed", type=Path, default=DEFAULT_SEED, help="Curated seed graph used for branch and title alignment")
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--parts", nargs="+", default=DEFAULT_PARTS, choices=PART_ORDER)
    parser.add_argument("--include-biographies", action="store_true", help="Also include Part VI")
    parser.add_argument("--level", choices=["articles", "sections", "index"], default="sections")
    parser.add_argument("--cache-text", action="store_true", help="Save local source text under work/source_text (not needed by the graph runtime)")
    parser.add_argument("--cache-dir", type=Path, default=DEFAULT_CACHE)
    parser.add_argument("--max-index-terms", type=int, default=0, help="0 means no limit")
    parser.add_argument("--book-page-offset", type=int, default=23, help="PDF page minus printed book page")
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def one_line(value: str) -> str:
    return normalize_space(normalize_pdf_text(value).replace("\n", " "))


def repair_outline_title(title: str) -> str:
    value = one_line(title)
    replacements = {
        "De.nitions": "Definitions",
        "Di.erential": "Differential",
        "Tra.c": "Traffic",
        "C.-Algebras": "C*-Algebras",
        "Navier-Stokes": "Navier–Stokes",
    }
    for old, new in replacements.items():
        value = value.replace(old, new)
    return value


def load_seed(path: Path) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    if not path.is_file():
        return {}, {}
    payload = json.loads(path.read_text(encoding="utf-8"))
    by_section: dict[str, dict[str, Any]] = {}
    by_title: dict[str, dict[str, Any]] = {}
    for node in payload.get("nodes", []):
        section = str(node.get("section") or "").strip()
        if re.fullmatch(r"(?:I|II|III|IV|V|VI|VII|VIII)\.\d+", section):
            by_section[section] = node
        for title in (node.get("nameEn"), node.get("name")):
            if title:
                by_title[one_line(str(title)).casefold()] = node
    return by_section, by_title


def classify_branch(title: str, section: str, inherited: str | None = None) -> str:
    lowered = one_line(title).casefold()
    for branch, keywords in KEYWORD_BRANCHES:
        if any(keyword in lowered for keyword in keywords):
            return branch
    if inherited:
        return inherited
    part = section.split(".", 1)[0]
    if part == "I":
        return "foundations"
    if part == "II":
        return "foundations"
    if part in {"VII", "VIII"}:
        return "applications"
    return "foundations"


def infer_article_kind(section: str, title: str, seed_node: dict[str, Any] | None) -> str:
    if seed_node and seed_node.get("kind"):
        return str(seed_node["kind"])
    part = section.split(".", 1)[0]
    if part != "V":
        return PART_KIND.get(part, "concept")
    lowered = title.casefold()
    if "conjecture" in lowered or "hypothesis" in lowered:
        return "conjecture"
    if "problem" in lowered or "insolubility" in lowered or "independence" in lowered:
        return "problem"
    if "paradox" in lowered:
        return "paradox"
    return "theorem"


def infer_section_kind(title: str) -> str:
    lowered = title.casefold()
    if "conjecture" in lowered or "hypothesis" in lowered:
        return "conjecture"
    if re.search(r"\btheorem\b", lowered):
        return "theorem"
    if "problem" in lowered or "question" in lowered:
        return "problem"
    if "paradox" in lowered:
        return "paradox"
    if "application" in lowered:
        return "application"
    return "section"


def page_styled_lines(page: fitz.Page, page_index: int) -> list[dict[str, Any]]:
    raw: list[dict[str, Any]] = []
    data = page.get_text("dict")
    for block in data.get("blocks", []):
        for line in block.get("lines", []):
            spans = [span for span in line.get("spans", []) if str(span.get("text", "")).strip()]
            if not spans:
                continue
            spans.sort(key=lambda span: float(span["bbox"][0]))
            text = one_line(" ".join(str(span["text"]).strip() for span in spans))
            if not text:
                continue
            bbox = line.get("bbox") or spans[0]["bbox"]
            x0, y0, x1, y1 = map(float, bbox)
            raw.append(
                {
                    "text": text,
                    "page_index": page_index,
                    "pdf_page": page_index + 1,
                    "column": 0 if x0 < 280 else 1,
                    "x": x0,
                    "y": y0,
                    "x1": x1,
                    "y1": y1,
                    "size": max(float(span.get("size", 0.0)) for span in spans),
                    "bold": any("Demi" in str(span.get("font", "")) or "Bold" in str(span.get("font", "")) for span in spans),
                    "italic": any("Italic" in str(span.get("font", "")) or "Oblique" in str(span.get("font", "")) for span in spans),
                }
            )
    return sorted(raw, key=lambda item: (item["column"], item["y"], item["x"]))


def find_article_anchor(cache: PageLineCache, page_index: int, section: str) -> dict[str, Any]:
    candidates = [line for line in cache.get(page_index) if line["text"].rstrip(".") == section]
    if not candidates:
        return {"page_index": page_index, "column": 0, "x": 57.0, "y": 145.0, "size": 0.0}
    candidates.sort(key=lambda item: (item["size"], item["y"]), reverse=True)
    return candidates[0]


def toc_articles(doc: fitz.Document, cache: PageLineCache) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for level, raw_title, page in doc.get_toc(simple=True):
        if level != 3:
            continue
        title = repair_outline_title(raw_title)
        match = ARTICLE_RE.match(title)
        if not match:
            continue
        section, article_title = match.groups()
        anchor = find_article_anchor(cache, page - 1, section)
        rows.append(
            {
                "section": section,
                "title_en": article_title,
                "part": section.split(".", 1)[0],
                "start_page_index": int(anchor["page_index"]),
                "start_column": int(anchor["column"]),
                "start_y": round(float(anchor["y"]), 2),
                "start_x": round(float(anchor["x"]), 2),
            }
        )
    rows.sort(key=lambda row: (row["start_page_index"], row["start_column"], row["start_y"]))
    for index, row in enumerate(rows):
        if index + 1 < len(rows):
            nxt = rows[index + 1]
            row.update(
                {
                    "end_page_index": nxt["start_page_index"],
                    "end_column": nxt["start_column"],
                    "end_y": nxt["start_y"],
                }
            )
        else:
            row.update({"end_page_index": doc.page_count, "end_column": 0, "end_y": 0.0})
    return rows


def position_of(record: dict[str, Any], prefix: str = "start") -> Position:
    return Position(int(record[f"{prefix}_page_index"]), int(record[f"{prefix}_column"]), float(record[f"{prefix}_y"]))


def position_from_heading(heading: dict[str, Any]) -> Position:
    return Position(int(heading["page_index"]), int(heading["column"]), float(heading["y"]))


def iter_lines_in_range(cache: PageLineCache, start: Position, end: Position) -> Iterable[dict[str, Any]]:
    last_page = min(end.page_index, cache.doc.page_count - 1)
    for page_index in range(start.page_index, last_page + 1):
        for line in cache.get(page_index):
            pos = Position(page_index, int(line["column"]), float(line["y"]))
            if pos.as_tuple() < start.as_tuple() or pos.as_tuple() >= end.as_tuple():
                continue
            yield line


def clean_source_lines(lines: Iterable[dict[str, Any]], heading_text: str | None = None) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    heading_consumed = False
    for line in lines:
        text = line["text"].strip()
        if not text:
            continue
        if line["y"] < 112 or line["y"] > 752:
            continue
        if re.fullmatch(r"\d{1,4}", text):
            continue
        if heading_text and not heading_consumed:
            normalized = text.rstrip(".")
            if normalized == heading_text.rstrip(".") or normalized.startswith(heading_text.rstrip(".") + " "):
                heading_consumed = True
                continue
        result.append(line)
    return result


def lines_to_text(lines: Iterable[dict[str, Any]]) -> str:
    grouped: list[str] = []
    previous_page: int | None = None
    previous_column: int | None = None
    for line in lines:
        if previous_page is not None and (line["page_index"] != previous_page or line["column"] != previous_column):
            grouped.append("")
        grouped.append(line["text"])
        previous_page = int(line["page_index"])
        previous_column = int(line["column"])
    return normalize_pdf_text("\n".join(grouped))


def detect_numbered_headings(cache: PageLineCache, article: dict[str, Any]) -> list[dict[str, Any]]:
    start = position_of(article, "start")
    end = position_of(article, "end")
    headings: list[dict[str, Any]] = []
    for page_index in range(start.page_index, min(end.page_index, cache.doc.page_count - 1) + 1):
        columns = [
            [line for line in cache.get(page_index) if line["column"] == 0],
            [line for line in cache.get(page_index) if line["column"] == 1],
        ]
        for column_index, lines in enumerate(columns):
            i = 0
            while i < len(lines):
                line = lines[i]
                i += 1
                pos = Position(page_index, column_index, float(line["y"]))
                if pos.as_tuple() < start.as_tuple() or pos.as_tuple() >= end.as_tuple():
                    continue
                if line["y"] < 112 or line["y"] > 744:
                    continue
                if not line["bold"] or not (7.7 <= line["size"] <= 10.1):
                    continue

                number = ""
                title = ""
                direct = NUMBERED_HEADING_RE.match(line["text"])
                if direct:
                    number, title = direct.groups()
                elif re.fullmatch(r"\d+(?:\.\d+)*", line["text"]) and i < len(lines):
                    nxt = lines[i]
                    same_baseline = abs(float(nxt["y"]) - float(line["y"])) < 1.0
                    close = 2 <= float(nxt["x"]) - float(line["x"]) <= 100
                    same_style = bool(nxt["bold"]) and abs(float(nxt["size"]) - float(line["size"])) < 0.7
                    if same_baseline and close and same_style:
                        number, title = line["text"], nxt["text"]
                        i += 1
                if not number:
                    continue

                title = title.strip()
                if title.startswith(("Figure ", "Table ")) or not (2 <= len(title) <= 180):
                    continue
                first = title.lstrip('"“‘(')[:1]
                if not first or not (first.isupper() or first.isdigit() or first in {"Ω", "π", "Φ"}):
                    continue

                # Merge at most two wrapped continuation lines with the same typography.
                last_y = float(line["y"])
                continuation_count = 0
                while i < len(lines) and continuation_count < 2:
                    nxt = lines[i]
                    nxt_pos = Position(page_index, column_index, float(nxt["y"]))
                    if nxt_pos.as_tuple() >= end.as_tuple():
                        break
                    if (
                        nxt["bold"]
                        and 7.7 <= nxt["size"] <= 10.1
                        and 2 < float(nxt["y"]) - last_y < 18
                        and abs(float(nxt["x"]) - (float(line["x"]) + 14)) < 120
                        and not re.fullmatch(r"\d+(?:\.\d+)*", nxt["text"])
                        and not NUMBERED_HEADING_RE.match(nxt["text"])
                        and len(title) + len(nxt["text"]) < 190
                    ):
                        title = f"{title} {nxt['text']}"
                        last_y = float(nxt["y"])
                        i += 1
                        continuation_count += 1
                    else:
                        break

                # A known typography artefact in the source is not a semantic heading.
                if title in {"B x", "P M", "L s"}:
                    continue
                headings.append(
                    {
                        "number": number,
                        "title_en": one_line(title),
                        "page_index": page_index,
                        "pdf_page": page_index + 1,
                        "column": column_index,
                        "y": round(float(line["y"]), 2),
                    }
                )

    result: list[dict[str, Any]] = []
    seen: set[tuple[str, str, int, int]] = set()
    for heading in sorted(headings, key=lambda item: (item["page_index"], item["column"], item["y"])):
        key = (heading["number"], heading["title_en"].casefold(), heading["page_index"], heading["column"])
        if key in seen:
            continue
        seen.add(key)
        result.append(heading)
    return result


def detect_author(lines: list[dict[str, Any]], article_title: str) -> str | None:
    candidates: list[str] = []
    for line in lines[:14]:
        text = line["text"].strip()
        if text == article_title or ARTICLE_RE.match(text):
            continue
        if line["italic"] and 8.3 <= line["size"] <= 10.5 and not NUMBERED_HEADING_RE.match(text):
            candidates.append(text)
        elif candidates:
            break
    value = one_line(" ".join(candidates))
    return value or None


def summarize_source(
    text: str,
    *,
    title: str | None = None,
    number: str | None = None,
    author: str | None = None,
) -> tuple[str, str]:
    cleaned = normalize_pdf_text(text).lstrip()
    # PDF extraction can leave the article/section heading and author at the start,
    # sometimes on separate lines and sometimes merged onto one line.
    prefixes: list[str] = []
    if number and title:
        prefixes.append(f"{number} {title}")
    if title and author:
        prefixes.append(f"{title} {author}")
    if title:
        prefixes.append(title)
    if number:
        prefixes.append(number)
    if author:
        prefixes.append(author)
    changed = True
    while changed:
        changed = False
        for prefix in prefixes:
            pattern = r"^" + re.escape(one_line(prefix)) + r"(?:\s+|$)"
            updated = re.sub(pattern, "", cleaned, count=1, flags=re.IGNORECASE).lstrip()
            if updated != cleaned:
                cleaned = updated
                changed = True
                break
    cleaned = re.sub(r"^(?:I|II|III|IV|V|VI|VII|VIII)\.\d+\s+", "", cleaned, count=1)
    synopsis = sentence_summary(cleaned, max_chars=760, max_sentences=3)
    return synopsis, excerpt(cleaned, max_chars=1250)


def grouped_cross_references(lines: list[dict[str, Any]], source_section: str) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str | None], dict[str, Any]] = {}
    for index, line in enumerate(lines):
        matches = list(CROSS_REF_RE.finditer(line["text"]))
        if not matches:
            continue
        left = lines[index - 1]["text"] if index > 0 and lines[index - 1]["page_index"] == line["page_index"] else ""
        right = lines[index + 1]["text"] if index + 1 < len(lines) and lines[index + 1]["page_index"] == line["page_index"] else ""
        context = excerpt(" ".join(part for part in (left, line["text"], right) if part), max_chars=460)
        for match in matches:
            target, subsection = match.group(1), match.group(2)
            if target == source_section and not subsection:
                continue
            key = (target, subsection)
            item = grouped.setdefault(
                key,
                {"section": target, "subsection": subsection, "count": 0, "contexts_en": [], "pdf_pages": []},
            )
            item["count"] += 1
            if context and context not in item["contexts_en"] and len(item["contexts_en"]) < 3:
                item["contexts_en"].append(context)
            if line["pdf_page"] not in item["pdf_pages"]:
                item["pdf_pages"].append(line["pdf_page"])
    return sorted(grouped.values(), key=lambda item: (-int(item["count"]), item["section"], item.get("subsection") or ""))


def make_article_id(section: str, title: str, seed_node: dict[str, Any] | None) -> str:
    if seed_node:
        return str(seed_node["id"])
    return f"article-{section.lower().replace('.', '-')}-{slugify(title)[:48]}"


def make_section_id(article_id: str, number: str, title: str) -> str:
    digest = hashlib.sha1(f"{article_id}|{number}|{title}".encode("utf-8")).hexdigest()[:7]
    return f"section-{article_id}-{number.replace('.', '-')}-{slugify(title)[:48]}-{digest}"


def immediate_parent_number(number: str, known: set[str]) -> str | None:
    parts = number.split(".")
    for size in range(len(parts) - 1, 0, -1):
        candidate = ".".join(parts[:size])
        if candidate in known:
            return candidate
    return None


def cache_text(path: Path, text: str) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path.relative_to(ROOT).as_posix()


def parse_index_terms(doc: fitz.Document, max_terms: int = 0) -> list[dict[str, Any]]:
    index_start: int | None = None
    for level, title, page in doc.get_toc(simple=True):
        if level == 2 and repair_outline_title(title).casefold() == "index":
            index_start = page - 1
            break
    if index_start is None:
        return []

    terms: list[dict[str, Any]] = []
    pending_by_column = {0: "", 1: ""}
    for page_index in range(index_start, doc.page_count):
        page = doc[page_index]
        lines: list[tuple[int, float, str]] = []
        for block in page.get_text("blocks"):
            x0, y0, x1, _y1, text = block[:5]
            column = 0 if float(x0) < float(page.rect.width) * 0.5 else 1
            for offset, raw_line in enumerate(str(text).splitlines()):
                value = one_line(raw_line)
                if value:
                    lines.append((column, float(y0) + offset * 0.01, value))
        for column, _y, line in sorted(lines, key=lambda item: (item[0], item[1])):
            if line == "Index" or re.fullmatch(r"\d{4}", line) or line.startswith("Bold numbers indicate"):
                continue
            pending = pending_by_column[column]
            candidate = f"{pending} {line}".strip() if pending else line
            page_match = PAGE_RANGE_RE.search(candidate)
            see_match = re.search(r",\s*see\b", candidate, re.IGNORECASE)
            if page_match or see_match:
                cut = page_match.start() if page_match else see_match.start()
                term = candidate[:cut].rstrip(" ,;:")
                pages = page_match.group(0) if page_match else ""
                if 1 < len(term) <= 180:
                    digest = hashlib.sha1(term.casefold().encode("utf-8")).hexdigest()[:8]
                    terms.append(
                        {
                            "id": f"index-{slugify(term)[:60]}-{digest}",
                            "term_en": term,
                            "pages": pages,
                            "source_pdf_page": page_index + 1,
                            "review_status": "candidate",
                        }
                    )
                    if max_terms and len(terms) >= max_terms:
                        return dedupe_index_terms(terms)
                pending_by_column[column] = ""
            elif len(candidate) < 180:
                pending_by_column[column] = candidate
            else:
                pending_by_column[column] = ""
    return dedupe_index_terms(terms)


def dedupe_index_terms(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in items:
        key = one_line(item["term_en"]).casefold()
        if key in seen:
            continue
        seen.add(key)
        result.append(item)
    return result


def write_report(path: Path, catalog: dict[str, Any]) -> None:
    meta = catalog["meta"]
    branch_counts = Counter(article["branch"] for article in catalog["articles"])
    part_counts = Counter(article["part"] for article in catalog["articles"])
    section_kind_counts = Counter(
        section["kind"] for article in catalog["articles"] for section in article.get("subsections", [])
    )
    lines = [
        "# Extraction report",
        "",
        f"- PDF pages scanned: {meta['pdf_pages']}",
        f"- Selected parts: {', '.join(meta['parts'])}",
        f"- Articles: {meta['article_count']}",
        f"- Numbered subsections: {meta['subsection_count']}",
        f"- Explicit cross-reference occurrences: {meta['cross_reference_occurrences']}",
        f"- Unique article/section cross-reference targets: {meta['cross_reference_edges']}",
        f"- Parsed index candidates: {meta['index_term_count']}",
        "",
        "## Articles by Part",
        "",
    ]
    lines.extend(f"- Part {part}: {part_counts[part]}" for part in PART_ORDER if part_counts.get(part))
    lines += ["", "## Articles by branch", ""]
    lines.extend(f"- {branch}: {count}" for branch, count in sorted(branch_counts.items()))
    lines += ["", "## Subsection node kinds", ""]
    lines.extend(f"- {kind}: {count}" for kind, count in sorted(section_kind_counts.items()))
    lines += [
        "",
        "## Coverage boundary",
        "",
        "The catalogue guarantees coverage of formal article entries, typographically numbered subsections, and explicit bracketed cross-references. It does not claim that every noun phrase in prose is a separate mathematical concept. The optional printed-index pass is heuristic and its candidates should be reviewed before promotion into the main graph.",
        "",
        "## Copyright-conscious output",
        "",
        "The default catalogue stores concise synopses, structural metadata, hashes, and short evidence contexts. It does not store the complete book text. Full local text caches are created only when --cache-text is supplied.",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    args = parse_args()
    pdf_path = resolve(args.pdf).expanduser().resolve()
    output_path = resolve(args.output)
    report_path = resolve(args.report)
    seed_path = resolve(args.seed)
    cache_dir = resolve(args.cache_dir)
    if not pdf_path.is_file():
        print(f"PDF not found: {pdf_path}", file=sys.stderr)
        return 2

    selected_parts = set(args.parts)
    if args.include_biographies:
        selected_parts.add("VI")
    ordered_parts = [part for part in PART_ORDER if part in selected_parts]
    seed_by_section, seed_by_title = load_seed(seed_path)

    doc = fitz.open(pdf_path)
    cache = PageLineCache(doc)
    all_articles = toc_articles(doc, cache)
    selected_articles = [article for article in all_articles if article["part"] in selected_parts]

    article_records: list[dict[str, Any]] = []
    cross_occurrences = 0
    cross_edges = 0
    subsection_total = 0

    try:
        for article in selected_articles:
            section_code = article["section"]
            seed_node = seed_by_section.get(section_code)
            article_id = make_article_id(section_code, article["title_en"], seed_node)
            start = position_of(article, "start")
            end = position_of(article, "end")
            raw_article_lines = list(iter_lines_in_range(cache, start, end))
            clean_article_lines = clean_source_lines(raw_article_lines, heading_text=section_code)
            article_text = lines_to_text(clean_article_lines)
            author = detect_author(clean_article_lines, article["title_en"])
            summary_en, excerpt_en = summarize_source(article_text, title=article["title_en"], author=author)
            article_refs = grouped_cross_references(clean_article_lines, section_code)
            cross_occurrences += sum(int(ref["count"]) for ref in article_refs)
            cross_edges += len(article_refs)

            article_branch = str(seed_node.get("branch")) if seed_node and seed_node.get("branch") else classify_branch(article["title_en"], section_code)
            article_kind = infer_article_kind(section_code, article["title_en"], seed_node)
            actual_last_pdf = max((int(line["pdf_page"]) for line in clean_article_lines), default=int(article["start_page_index"]) + 1)
            record: dict[str, Any] = {
                **article,
                "id": article_id,
                "title_cn": seed_node.get("name") if seed_node else article["title_en"],
                "kind": article_kind,
                "branch": article_branch,
                "author": author,
                "pdf_page_start": int(article["start_page_index"]) + 1,
                "pdf_page_end": actual_last_pdf,
                "book_page_start": int(article["start_page_index"]) + 1 - args.book_page_offset,
                "book_page_end": actual_last_pdf - args.book_page_offset,
                "summary_en": summary_en,
                "excerpt_en": excerpt_en,
                "source_text_sha256": hashlib.sha256(article_text.encode("utf-8")).hexdigest(),
                "source_character_count": len(article_text),
                "cross_references": article_refs,
                "subsections": [],
            }
            if args.cache_text:
                record["source_cache"] = cache_text(cache_dir / "articles" / f"{article_id}.txt", article_text)

            if args.level in {"sections", "index"}:
                headings = detect_numbered_headings(cache, article)
                for heading in headings:
                    ref_key = f"{section_code} §{heading['number']}"
                    if ref_key in SECTION_TITLE_OVERRIDES:
                        heading["title_en"] = SECTION_TITLE_OVERRIDES[ref_key]
                known_numbers = {heading["number"] for heading in headings}
                section_id_by_number = {
                    heading["number"]: make_section_id(article_id, heading["number"], heading["title_en"])
                    for heading in headings
                }
                for index, heading in enumerate(headings):
                    section_start = position_from_heading(heading)
                    if index + 1 < len(headings):
                        section_end = position_from_heading(headings[index + 1])
                    else:
                        section_end = end
                    raw_section_lines = list(iter_lines_in_range(cache, section_start, section_end))
                    heading_full = f"{heading['number']} {heading['title_en']}"
                    clean_section_lines = clean_source_lines(raw_section_lines, heading_text=heading_full)
                    section_text = lines_to_text(clean_section_lines)
                    section_summary, section_excerpt = summarize_source(section_text, title=heading["title_en"], number=heading["number"])
                    section_refs = grouped_cross_references(clean_section_lines, section_code)
                    cross_occurrences += sum(int(ref["count"]) for ref in section_refs)
                    cross_edges += len(section_refs)
                    parent_number = immediate_parent_number(heading["number"], known_numbers)
                    subsection_id = section_id_by_number[heading["number"]]
                    subsection_branch = (
                        classify_branch(heading["title_en"], section_code, article_branch)
                        if article["part"] in {"I", "II", "VIII"}
                        else article_branch
                    )
                    last_pdf = max((int(line["pdf_page"]) for line in clean_section_lines), default=int(heading["pdf_page"]))
                    subsection = {
                        **heading,
                        "id": subsection_id,
                        "parent": section_id_by_number[parent_number] if parent_number else article_id,
                        "parent_number": parent_number,
                        "parent_article": article_id,
                        "parent_section": section_code,
                        "section": f"{section_code} §{heading['number']}",
                        "title_cn": seed_by_title.get(one_line(heading["title_en"]).casefold(), {}).get("name", heading["title_en"]),
                        "kind": infer_section_kind(heading["title_en"]),
                        "branch": subsection_branch,
                        "pdf_page_end": last_pdf,
                        "book_page": int(heading["pdf_page"]) - args.book_page_offset,
                        "book_page_end": last_pdf - args.book_page_offset,
                        "summary_en": section_summary,
                        "excerpt_en": section_excerpt,
                        "source_text_sha256": hashlib.sha256(section_text.encode("utf-8")).hexdigest(),
                        "source_character_count": len(section_text),
                        "cross_references": section_refs,
                        "content_status": "extractive-draft",
                    }
                    if args.cache_text:
                        subsection["source_cache"] = cache_text(cache_dir / "sections" / f"{subsection_id}.txt", section_text)
                    record["subsections"].append(subsection)
                subsection_total += len(record["subsections"])

            article_records.append(record)
            print(f"[{len(article_records):3d}/{len(selected_articles)}] {section_code} {article['title_en']} ({len(record['subsections'])} subsections)")

        index_terms: list[dict[str, Any]] = []
        if args.level == "index":
            index_terms = parse_index_terms(doc, args.max_index_terms)

        digest = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
        catalog = {
            "meta": {
                "source_file": pdf_path.name,
                "source_sha256": digest,
                "pdf_pages": doc.page_count,
                "parts": ordered_parts,
                "level": args.level,
                "article_count": len(article_records),
                "subsection_count": subsection_total,
                "cross_reference_occurrences": cross_occurrences,
                "cross_reference_edges": cross_edges,
                "index_term_count": len(index_terms),
                "book_page_offset": args.book_page_offset,
                "extractor": "MathUniverse tools/extract_book.py",
                "coverage": "formal articles + numbered subsections + explicit bracketed cross-references",
            },
            "articles": article_records,
            "index_terms": index_terms,
        }
        dump_json(output_path, catalog)
        write_report(report_path, catalog)
        print(f"\nCatalogue: {output_path}")
        print(f"Report:    {report_path}")
        print(
            f"Articles={len(article_records)}, subsections={subsection_total}, "
            f"cross-reference occurrences={cross_occurrences}, index candidates={len(index_terms)}"
        )
        return 0
    finally:
        doc.close()


if __name__ == "__main__":
    raise SystemExit(main())
