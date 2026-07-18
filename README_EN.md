# MathUniverse v0.5.0: a bilingual 3D mathematics knowledge universe

MathUniverse turns the hierarchy, numbered sections, mathematical definitions, expressions, theory statements, explicit cross-references, and printed index of *The Princeton Companion to Mathematics* into editable Chinese/English Markdown and compiles it into an interactive 3D knowledge graph.

Release identifiers are stored in `VERSION`:

```text
app_version=0.5.0
schema_version=0.2.0
corpus_version=pcm-2008-bilingual-r2
```

## Release scale

Per language:

| Metric | Count |
|---|---:|
| Graph nodes | 3,309 |
| Primary knowledge nodes | 242 |
| Numbered source-section nodes | 794 |
| Printed-index nodes | 2,273 |
| Graph relations | 10,893 |
| Curated semantic relations | 711 |
| Source-hierarchy relations | 809 |
| Source-to-primary alignment relations | 49 |
| Book cross-reference relations | 2,717 |
| Printed-index location relations | 6,607 |
| Markdown files | 3,324 |

The deep mathematical corpus covers all 192 selected non-biographical articles and all 794 numbered sections. It contains 3,614 definitional statements, 4,532 theory/result statements, 12,343 mathematical concept markers, 9,259 unique formula candidates, 2,661 expanded reference records, and 2,273 printed-index entries. Formula confidence is recorded as 6,492 high, 1,091 medium, and 1,676 low.

## Verification boundary

The deep cards are source-grounded rather than model-invented, but PDF formula transcription is not infallible. Stacked fractions, matrices, scripts, radicals, and multi-line expressions may be split by the source text layer. Every formula therefore carries a PDF page, Unicode transcription, surrounding context, Markdown-LaTeX, and a confidence level. Compare medium/low expressions with the cited page before formal use.

Chinese cards provide Chinese structure and mapped terminology while retaining the full English mathematical statement so that quantifiers and formulas are not silently altered. They are not claimed to be expert-reviewed sentence-by-sentence translations of every extracted passage.

## Run on Windows 11

```powershell
cd MathUniverse
python start.py --cn
python start.py --en
```

You may also double-click `start_cn.bat` or `start_en.bat`. Useful options include `--port 8765`, `--port 0`, `--no-browser`, and `--host 0.0.0.0`.

The prebuilt release needs only the Python standard library. Formula output is native MathML and is rendered directly by current Edge/Chrome on Windows 11.

## 3D controls

- drag empty space to orbit;
- use the wheel to zoom;
- right-drag to pan;
- drag a node to reposition/pin it;
- right-click a node to release it;
- click a node for the full card, definitions, formulae, theory, and references;
- click a link for direction, explanation, evidence pages, and occurrence counts;
- use one/two-hop views and branch/layer filters to reduce density.

The numbered-section, printed-index, and book-cross-reference layers are off by default.

## Full rebuild from your own PDF

The release archive does not include the source book. Put a lawfully obtained copy at:

```text
source/The-Princeton-Companion-to-Mathematics.pdf
```

Create a Python 3.10+ environment:

```powershell
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run the complete deep-math pipeline:

```powershell
python tools\pipeline.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf
```

The pipeline extracts article/section/index structure, definitions, theory statements, formula candidates, and references; reruns formula extraction in parallel; repairs abbreviated printed page ranges; generates both Markdown corpora; fills the 986 deep theory cards and 2,273 index cards; compiles graph JSON; and validates the release.

Equivalent individual commands:

```powershell
python tools\extract_book.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf --output build\book_catalog.full.json --level index
python tools\extract_math_content.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf --catalog build\book_catalog.full.json --output build\math_content_catalog.json --no-include-index
python tools\reextract_formulas_parallel.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf --book-catalog build\book_catalog.full.json --math-catalog build\math_content_catalog.json --workers 8
python tools\repair_index_entries.py
python tools\sanitize_catalog.py --input build\book_catalog.full.json --output build\book_catalog.json
python tools\generate_markdown.py --clean
python tools\enrich_math_markdown.py
python tools\build_graph.py --all
python tools\validate.py
```

## Rebuild the front end

After changing `src/main.js`, `src/styles.css`, `index.html`, or JavaScript dependencies:

```powershell
npm install
npm run build
python tools\validate.py
```

Or:

```powershell
python tools\pipeline.py --skip-extract --build-site --install-js
```

## Edit Markdown only

```powershell
python tools\build_graph.py --all
python tools\validate.py
```

Do not run `generate_markdown.py --clean` without subsequently running `enrich_math_markdown.py`; the clean structural generation pass intentionally recreates the generated cards before the deep layer is appended.

## Important outputs

- `build/math_content_catalog.json`: machine-readable definitions, theory, formulae, references, and printed index;
- `content/{cn,en}/**/*.md`: complete knowledge cards;
- `content/{cn,en}/index/*.md`: printed-index cards;
- `public/data/mathGraph.{cn,en}.json` and `dist/data/mathGraph.{cn,en}.json`: runtime graph data;
- `reports/validation_report.json`: coverage and parity validation;
- `reports/REPOSITORY_UPDATE.md` and `reports/changed_files.json`: grouped and exact repository update records.

Do not redistribute the source PDF, private source-text caches, `.venv`, `node_modules`, or `config/*.user.json`.
