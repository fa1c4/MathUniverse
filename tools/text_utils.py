from __future__ import annotations

import html
import filecmp
import json
import re
import shutil
import unicodedata
from pathlib import Path
from typing import Any, Iterable

import yaml

_YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
_YAML_DUMPER = getattr(yaml, "CSafeDumper", yaml.SafeDumper)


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
    front = yaml.dump(
        metadata,
        Dumper=_YAML_DUMPER,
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
    metadata = yaml.load(raw[4:end], Loader=_YAML_LOADER) or {}
    body = raw[end + 5 :].lstrip("\n")
    if not isinstance(metadata, dict):
        raise ValueError(f"Front matter must be a mapping: {path}")
    return metadata, body


def copy_tree_contents(source: Path, target: Path) -> None:
    """Synchronize a generated tree without rewriting thousands of equal files.

    The corpus contains more than six thousand published Markdown files. A
    delete-and-copy implementation is unnecessarily slow on Windows and on
    overlay/container filesystems, particularly when a rebuild is idempotent.
    This incremental synchronizer removes stale files, copies changed files,
    and leaves byte-identical files untouched.
    """
    source = source.resolve()
    target.mkdir(parents=True, exist_ok=True)

    source_files = {
        path.relative_to(source): path
        for path in source.rglob("*")
        if path.is_file()
    }
    target_files = {
        path.relative_to(target): path
        for path in target.rglob("*")
        if path.is_file()
    }

    for relative, stale in target_files.items():
        if relative not in source_files:
            stale.unlink()

    for relative, source_path in source_files.items():
        target_path = target / relative
        target_path.parent.mkdir(parents=True, exist_ok=True)
        if target_path.is_file() and source_path.stat().st_size == target_path.stat().st_size:
            if filecmp.cmp(source_path, target_path, shallow=False):
                continue
        shutil.copy2(source_path, target_path)

    # Remove directories left empty after stale-file deletion, deepest first.
    for directory in sorted((p for p in target.rglob("*") if p.is_dir()), reverse=True):
        try:
            directory.rmdir()
        except OSError:
            pass


def markdown_to_html(markdown_text: str) -> str:
    """Deterministic renderer for the trusted generated Markdown subset.

    In addition to headings, lists, quotes, emphasis, and code, the renderer
    preserves inline ``$...$`` and display ``$$...$$`` mathematics as safe
    ``data-math`` nodes.  The browser renders those nodes with KaTeX.
    """
    lines = markdown_text.splitlines()
    out: list[str] = []
    paragraph: list[str] = []
    list_items: list[str] = []
    quote_lines: list[str] = []
    math_lines: list[str] = []
    code_lines: list[str] = []
    in_math = False
    in_code = False

    def math_node(value: str, *, display: bool) -> str:
        value = value.strip()
        cls = "math-display" if display else "math-inline"
        fallback = html.escape(value, quote=False)
        attr = html.escape(value, quote=True)
        tag = "div" if display else "span"
        return f'<{tag} class="{cls}" data-math="{attr}"><code>{fallback}</code></{tag}>'

    def inline(text: str) -> str:
        placeholders: list[str] = []

        def hold(value: str) -> str:
            index = len(placeholders)
            placeholders.append(value)
            return f"\x00HTML{index}\x00"

        # Code spans take precedence over mathematics.
        text = re.sub(
            r"`([^`]+)`",
            lambda match: hold(f"<code>{html.escape(match.group(1), quote=False)}</code>"),
            text,
        )
        # A single-dollar pair is an inline formula. Escaped dollars are left as
        # ordinary text. The generated corpus does not use multiline inline math.
        text = re.sub(
            r"(?<!\\)\$(?!\$)(.+?)(?<!\\)\$(?!\$)",
            lambda match: hold(math_node(match.group(1), display=False)),
            text,
        )
        escaped = html.escape(text, quote=False)
        escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
        escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
        escaped = escaped.replace(r"\$", "$")
        for index, value in enumerate(placeholders):
            escaped = escaped.replace(html.escape(f"\x00HTML{index}\x00", quote=False), value)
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

    def flush_all() -> None:
        flush_paragraph()
        flush_list()
        flush_quote()

    for raw_line in lines:
        line = raw_line.rstrip()
        stripped = line.strip()

        if in_code:
            if stripped.startswith("```"):
                out.append("<pre><code>" + html.escape("\n".join(code_lines), quote=False) + "</code></pre>")
                code_lines.clear()
                in_code = False
            else:
                code_lines.append(raw_line)
            continue

        if in_math:
            if stripped == "$$":
                out.append(math_node("\n".join(math_lines), display=True))
                math_lines.clear()
                in_math = False
            else:
                math_lines.append(raw_line)
            continue

        if stripped.startswith("```"):
            flush_all()
            in_code = True
            continue
        if stripped == "$$":
            flush_all()
            in_math = True
            continue
        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            flush_all()
            out.append(math_node(stripped[2:-2], display=True))
            continue
        if not stripped:
            flush_all()
            continue
        heading = re.match(r"^(#{1,4})\s+(.+)$", line)
        if heading:
            flush_all()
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
        paragraph.append(stripped)

    if in_code:
        out.append("<pre><code>" + html.escape("\n".join(code_lines), quote=False) + "</code></pre>")
    if in_math:
        out.append(math_node("\n".join(math_lines), display=True))
    flush_all()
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
