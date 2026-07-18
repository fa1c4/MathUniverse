from __future__ import annotations

import html
import json
import re
import shutil
import unicodedata
from pathlib import Path
from typing import Any, Iterable

import yaml


_ROMAN_PART_RE = re.compile(r"^(I|II|III|IV|V|VI|VII|VIII)\.(\d+)")


def normalize_space(value: str) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip()


def normalize_pdf_text(value: str) -> str:
    """Repair the most common artifacts in the supplied PDF text layer."""
    value = value.replace("\u00ad", "")
    value = value.replace("ﬁ", "fi").replace("ﬂ", "fl")
    value = value.replace("ﬀ", "ff").replace("ﬃ", "ffi").replace("ﬄ", "ffl")
    value = value.replace("−", "-").replace("–", "-")
    value = value.replace("\x03", "")
    value = re.sub(r"(?<=[A-Za-z])-\s*\n\s*(?=[a-z])", "", value)
    # The PDF often inserts a visible hyphen and a space at a column line break.
    value = re.sub(r"(?<=[A-Za-z])-\s+(?=[a-z])", "", value)
    value = re.sub(r"[ \t]+", " ", value)
    value = re.sub(r"\n{3,}", "\n\n", value)
    return value.strip()


def sentence_summary(value: str, *, max_chars: int = 760, max_sentences: int = 3) -> str:
    text = normalize_pdf_text(value)
    text = re.sub(r"\s*\n\s*", " ", text)
    text = normalize_space(text)
    if not text:
        return ""

    # Avoid cutting too early at initials and common abbreviations.
    parts = re.split(r"(?<=[.!?])\s+(?=(?:[A-Z0-9\"“]|The\b|This\b|A\b|An\b))", text)
    chosen: list[str] = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        chosen.append(part)
        if len(chosen) >= max_sentences or len(" ".join(chosen)) >= max_chars:
            break
    result = " ".join(chosen)
    if len(result) > max_chars:
        result = result[:max_chars].rsplit(" ", 1)[0].rstrip(" ,;:") + "..."
    return result


def excerpt(value: str, *, max_chars: int = 1300) -> str:
    text = normalize_space(normalize_pdf_text(value).replace("\n", " "))
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rsplit(" ", 1)[0].rstrip(" ,;:") + "..."


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    value = value.replace("∗", "star").replace("*", "star")
    value = re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()
    return value or "entry"


def article_code(value: str | None) -> str | None:
    if not value:
        return None
    match = _ROMAN_PART_RE.match(value.strip())
    return match.group(0) if match else None


def dump_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_markdown(path: Path, metadata: dict[str, Any], body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    front = yaml.safe_dump(
        metadata,
        allow_unicode=True,
        sort_keys=False,
        width=120,
        default_flow_style=False,
    ).rstrip()
    path.write_text(f"---\n{front}\n---\n\n{body.rstrip()}\n", encoding="utf-8")


def read_markdown(path: Path) -> tuple[dict[str, Any], str]:
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        return {}, raw
    end = raw.find("\n---\n", 4)
    if end < 0:
        raise ValueError(f"Unclosed YAML front matter: {path}")
    metadata = yaml.safe_load(raw[4:end]) or {}
    body = raw[end + 5 :].lstrip("\n")
    if not isinstance(metadata, dict):
        raise ValueError(f"Front matter must be a mapping: {path}")
    return metadata, body


def copy_tree_contents(source: Path, target: Path) -> None:
    if target.exists():
        shutil.rmtree(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target)


def markdown_to_html(markdown_text: str) -> str:
    """Small deterministic renderer for the generated, trusted Markdown subset."""
    lines = markdown_text.splitlines()
    out: list[str] = []
    paragraph: list[str] = []
    list_items: list[str] = []
    quote_lines: list[str] = []

    def inline(text: str) -> str:
        escaped = html.escape(text, quote=False)
        escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
        escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
        escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
        return escaped

    def flush_paragraph() -> None:
        if paragraph:
            out.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()

    def flush_list() -> None:
        if list_items:
            out.append("<ul>" + "".join(f"<li>{inline(item)}</li>" for item in list_items) + "</ul>")
            list_items.clear()

    def flush_quote() -> None:
        if quote_lines:
            out.append(f"<blockquote>{inline(' '.join(quote_lines))}</blockquote>")
            quote_lines.clear()

    for raw_line in lines:
        line = raw_line.rstrip()
        if not line.strip():
            flush_paragraph()
            flush_list()
            flush_quote()
            continue
        heading = re.match(r"^(#{1,4})\s+(.+)$", line)
        if heading:
            flush_paragraph()
            flush_list()
            flush_quote()
            level = len(heading.group(1))
            out.append(f"<h{level}>{inline(heading.group(2).strip())}</h{level}>")
            continue
        bullet = re.match(r"^\s*[-*]\s+(.+)$", line)
        if bullet:
            flush_paragraph()
            flush_quote()
            list_items.append(bullet.group(1).strip())
            continue
        quote = re.match(r"^\s*>\s?(.*)$", line)
        if quote:
            flush_paragraph()
            flush_list()
            quote_lines.append(quote.group(1).strip())
            continue
        flush_list()
        flush_quote()
        paragraph.append(line.strip())

    flush_paragraph()
    flush_list()
    flush_quote()
    return "\n".join(out)


def unique(values: Iterable[Any]) -> list[Any]:
    seen: set[Any] = set()
    result: list[Any] = []
    for value in values:
        marker = json.dumps(value, ensure_ascii=False, sort_keys=True) if isinstance(value, (dict, list)) else value
        if marker in seen:
            continue
        seen.add(marker)
        result.append(value)
    return result
