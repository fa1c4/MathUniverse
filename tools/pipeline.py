#!/usr/bin/env python3
r"""Run the reproducible MathUniverse corpus pipeline.

The default pipeline is Python-only and updates both ``public/`` and the
prebuilt ``dist/`` graph data.  Add ``--build-site`` after changing front-end
source files or when rebuilding ``dist/`` from scratch.

Examples (Windows PowerShell)::

    python tools\pipeline.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf
    python tools\pipeline.py --skip-extract
    python tools\pipeline.py --skip-extract --build-site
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


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build the bilingual MathUniverse corpus and 3D graph")
    parser.add_argument("--pdf", type=Path, default=None, help="Source PDF. If omitted, the existing catalogue is reused.")
    parser.add_argument("--skip-extract", action="store_true", help="Reuse build/book_catalog.json even when --pdf is supplied")
    parser.add_argument("--cache-text", action="store_true", help="Keep private local source-text caches for research; never needed by the release")
    parser.add_argument("--sections", action=argparse.BooleanOptionalAction, default=True, help="Generate one node for every numbered subsection")
    parser.add_argument("--crossrefs", action=argparse.BooleanOptionalAction, default=True, help="Generate relations from explicit bracketed book references")
    parser.add_argument("--max-crossrefs-per-source", type=int, default=0, help="Safety cap per source; 0 preserves every extracted reference")
    parser.add_argument("--enrich-model", help="Optional local Ollama model used to polish draft Chinese headings")
    parser.add_argument("--enrich-all", action="store_true", help="Ask the local model to review every heading, not only drafts")
    parser.add_argument("--build-site", action="store_true", help="Run the Vite front-end build (requires a compatible Node.js/npm installation)")
    parser.add_argument("--install-js", action="store_true", help="Run npm install before the Vite build")
    parser.add_argument("--no-validate", action="store_true", help="Skip the final consistency checks")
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


def main() -> int:
    args = parse_args()
    pdf = resolve_pdf(args.pdf)

    try:
        if not args.skip_extract and pdf is not None:
            if not pdf.is_file():
                raise FileNotFoundError(f"Source PDF not found: {pdf}")
            command = python_command(
                "extract_book.py",
                "--pdf", str(pdf),
                "--output", "build/book_catalog.json",
                "--report", "reports/extraction_report.md",
                "--level", "sections" if args.sections else "articles",
            )
            if args.cache_text:
                command.append("--cache-text")
            run(command, "Extract source structure")
        elif not (ROOT / "build" / "book_catalog.json").is_file():
            raise FileNotFoundError(
                "build/book_catalog.json does not exist. Supply --pdf or place the PDF in source/."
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
        run(command, "Generate bilingual Markdown")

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
