#!/usr/bin/env python3
r"""Run the reproducible MathUniverse corpus pipeline.

The v0.5 pipeline has two layers:

* the stable bilingual structural corpus; and
* the deep mathematical layer containing source-grounded definitions,
  formula transcriptions, theorem/theory statements, expanded references, and
  the printed index.

The default keeps the deep layer enabled.  When a PDF is supplied the source
catalogues are rebuilt; when no PDF is supplied, the checked-in catalogues are
reused.  The production ``dist/`` is rebuilt only when ``--build-site`` is
requested.

Examples (Windows PowerShell)::

    python tools\pipeline.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf
    python tools\pipeline.py --skip-extract
    python tools\pipeline.py --skip-extract --build-site --install-js
    python tools\pipeline.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf --no-deep-math
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
DEFAULT_PDF = ROOT / "source" / "The-Princeton-Companion-to-Mathematics.pdf"
STRUCTURAL_CATALOG = ROOT / "build" / "book_catalog.json"
FULL_CATALOG = ROOT / "build" / "book_catalog.full.json"
MATH_CATALOG = ROOT / "build" / "math_content_catalog.json"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build the bilingual MathUniverse corpus and 3D graph")
    parser.add_argument("--pdf", type=Path, default=None, help="Source PDF. If omitted, checked-in catalogues are reused.")
    parser.add_argument("--skip-extract", action="store_true", help="Reuse existing catalogues even when --pdf is supplied")
    parser.add_argument(
        "--deep-math",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Include definitions, formulae, theory statements, expanded references, and printed-index cards",
    )
    parser.add_argument("--cache-text", action="store_true", help="Keep private local source-text caches under work/source_text")
    parser.add_argument("--sections", action=argparse.BooleanOptionalAction, default=True, help="Generate numbered source-section nodes")
    parser.add_argument("--crossrefs", action=argparse.BooleanOptionalAction, default=True, help="Generate explicit bracketed book-reference relations")
    parser.add_argument("--max-crossrefs-per-source", type=int, default=0, help="Safety cap per source; 0 preserves every extracted reference")
    parser.add_argument("--formula-workers", type=int, default=max(2, min(8, (os.cpu_count() or 4) // 2)), help="Parallel workers for formula extraction")
    parser.add_argument("--formula-chunk-pages", type=int, default=80, help="Pages per parallel formula task")
    parser.add_argument("--max-index-contexts", type=int, default=3, help="Evidence contexts retained per printed-index entry")
    parser.add_argument("--enrich-model", help="Optional local Ollama model used to polish draft Chinese headings")
    parser.add_argument("--enrich-all", action="store_true", help="Ask the local model to review every heading, not only drafts")
    parser.add_argument("--build-site", action="store_true", help="Run the Vite front-end build")
    parser.add_argument("--install-js", action="store_true", help="Run npm install before the Vite build")
    parser.add_argument("--no-validate", action="store_true", help="Skip final consistency checks")
    return parser.parse_args()


def python_command(script: str, *args: str) -> list[str]:
    return [sys.executable, str(TOOLS / script), *args]


def run(command: list[str], label: str) -> None:
    print(f"\n=== {label} ===")
    print(" ".join(command))
    env = os.environ.copy()
    tools_path = str(TOOLS)
    env["PYTHONPATH"] = tools_path + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    completed = subprocess.run(command, cwd=ROOT, env=env, check=False)
    if completed.returncode:
        raise RuntimeError(f"{label} failed with exit code {completed.returncode}")


def resolve_pdf(value: Path | None) -> Path | None:
    if value is None:
        return DEFAULT_PDF if DEFAULT_PDF.is_file() else None
    return value if value.is_absolute() else ROOT / value


def rebuild_catalogues(pdf: Path, args: argparse.Namespace) -> None:
    if args.deep_math:
        # The index-level pass includes all article/subsection hierarchy,
        # bracketed references, and the printed source index needed by v0.5.
        command = python_command(
            "extract_book.py",
            "--pdf", str(pdf),
            "--output", str(FULL_CATALOG),
            "--report", "reports/extraction_report_full.md",
            "--level", "index",
        )
        if args.cache_text:
            command.append("--cache-text")
        run(command, "Extract full source hierarchy and printed index")

        # Definitions and theory prose are extracted in one deterministic pass.
        # The formula-only pass is repeated in parallel because display math is
        # the most geometry-intensive part of the extraction.
        run(
            python_command(
                "extract_math_content.py",
                "--pdf", str(pdf),
                "--catalog", str(FULL_CATALOG),
                "--output", str(MATH_CATALOG),
                "--report", "reports/math_content_extraction_report.md",
                "--no-include-index",
                "--max-index-contexts", str(max(0, args.max_index_contexts)),
            ),
            "Extract definitions, theory statements, formula candidates, and references",
        )
        run(
            python_command(
                "reextract_formulas_parallel.py",
                "--pdf", str(pdf),
                "--book-catalog", str(FULL_CATALOG),
                "--math-catalog", str(MATH_CATALOG),
                "--report", "reports/math_content_extraction_report.md",
                "--workers", str(max(1, args.formula_workers)),
                "--chunk-pages", str(max(10, args.formula_chunk_pages)),
            ),
            "Re-extract display formulae in parallel",
        )
        run(
            python_command(
                "repair_index_entries.py",
                "--book-catalog", str(FULL_CATALOG),
                "--math-catalog", str(MATH_CATALOG),
            ),
            "Resolve printed-index entries and abbreviated page ranges",
        )
        run(
            python_command(
                "sanitize_catalog.py",
                "--input", str(FULL_CATALOG),
                "--output", str(STRUCTURAL_CATALOG),
            ),
            "Create release-safe structural catalogue",
        )
    else:
        command = python_command(
            "extract_book.py",
            "--pdf", str(pdf),
            "--output", str(STRUCTURAL_CATALOG),
            "--report", "reports/extraction_report.md",
            "--level", "sections" if args.sections else "articles",
        )
        if args.cache_text:
            command.append("--cache-text")
        run(command, "Extract source structure")


def main() -> int:
    args = parse_args()
    pdf = resolve_pdf(args.pdf)

    try:
        if args.deep_math and not args.sections:
            raise RuntimeError("--deep-math requires numbered sections; use --sections or disable --deep-math")

        if not args.skip_extract and pdf is not None:
            if not pdf.is_file():
                raise FileNotFoundError(f"Source PDF not found: {pdf}")
            rebuild_catalogues(pdf, args)
        elif not STRUCTURAL_CATALOG.is_file():
            raise FileNotFoundError(
                "build/book_catalog.json does not exist. Supply --pdf or restore the checked-in catalogue."
            )

        if args.deep_math and not MATH_CATALOG.is_file():
            raise FileNotFoundError(
                "build/math_content_catalog.json does not exist. Supply the PDF without --skip-extract, or use --no-deep-math."
            )

        if args.enrich_model:
            command = python_command("enrich_ollama.py", "--model", args.enrich_model)
            if args.enrich_all:
                command.append("--all")
            run(command, "Polish Chinese headings with local Ollama")

        command = python_command("generate_markdown.py", "--clean")
        command.append("--sections" if args.sections else "--no-sections")
        command.append("--crossrefs" if args.crossrefs else "--no-crossrefs")
        command.extend(["--max-crossrefs-per-source", str(max(0, args.max_crossrefs_per_source))])
        run(command, "Generate bilingual structural Markdown")

        if args.deep_math:
            run(
                python_command(
                    "enrich_math_markdown.py",
                    "--catalog", str(MATH_CATALOG),
                    "--content", "content",
                    "--report", "reports/markdown_enrichment_report.json",
                ),
                "Fill deep bilingual theory cards and printed-index cards",
            )

        run(python_command("build_graph.py", "--all"), "Compile Markdown into graph JSON")

        if args.build_site:
            npm = shutil.which("npm")
            if npm is None:
                raise FileNotFoundError("npm was not found. Install a compatible Node.js release or omit --build-site.")
            if args.install_js or not (ROOT / "node_modules").exists():
                run([npm, "install"], "Install JavaScript dependencies")
            run([npm, "run", "build"], "Build the Vite front end")

        if not args.no_validate:
            run(python_command("validate.py"), "Validate bilingual corpus and runtime graph")

    except (FileNotFoundError, RuntimeError) as exc:
        print(f"Pipeline failed: {exc}", file=sys.stderr)
        return 2

    print("\nMathUniverse build completed successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
