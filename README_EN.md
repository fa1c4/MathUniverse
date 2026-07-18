# MathUniverse: a bilingual 3D mathematics knowledge universe

MathUniverse converts the article hierarchy, numbered subsections, page locations, authors, and explicit internal references of *The Princeton Companion to Mathematics* into editable Chinese/English Markdown and compiles that corpus into an interactive 3D knowledge graph.

## Included release corpus

For each language, the release contains:

- **1,036 graph nodes**: 242 primary knowledge nodes plus 794 numbered source-section nodes;
- **4,251 relations**: 711 curated semantic links, 809 source-hierarchy links, 49 source-to-concept alignments, and 2,682 explicit book cross-references;
- **12 branch regions**;
- **1,050 Markdown files**;
- complete dedicated-entry coverage of **192 non-biographical articles** in Parts I–V and VII–VIII;
- a prebuilt `dist/`, so Node.js is not required merely to run the application.

“Complete” means complete coverage of the selected formal articles, every reliably detected numbered subsection, and explicit bracketed references such as `[III.27]` and `[IV.11 §3]`. It does not reproduce the book, translate it paragraph by paragraph, or turn every noun phrase into a node. The knowledge cards are original structural synopses with source coordinates.

## Run on Windows 11

```powershell
cd MathUniverse
python start.py --cn
python start.py --en
```

You can also double-click `start_cn.bat` or `start_en.bat`. `--cn` is the default. Useful options include `--port 8765`, `--no-browser`, and `--host 0.0.0.0`.

The 3D view supports orbit rotation, wheel zoom, right-drag pan, node dragging, node details, link details, one/two-hop neighborhoods, branch filters, and separate toggles for the dense source-section and book-reference layers.

## Rebuild from your PDF

Create a Python 3.10+ environment:

```powershell
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Place your legally obtained PDF at:

```text
source/The-Princeton-Companion-to-Mathematics.pdf
```

Python-only corpus rebuild:

```powershell
python tools\pipeline.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf
```

This extracts the source hierarchy, regenerates both Markdown corpora, compiles both graph JSON files, updates the prebuilt `dist/` data, and runs validation.

To rebuild the front-end bundle as well, install a Node.js version compatible with `package.json` and run:

```powershell
python tools\pipeline.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf `
  --build-site `
  --install-js
```

Equivalent individual commands:

```powershell
python tools\extract_book.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf --level sections
python tools\generate_markdown.py --clean
python tools\build_graph.py --all
npm install
npm run build
python tools\validate.py
```

The extractor uses the PDF text layer, coordinates, and typography. OCR is not used by default.

## Rebuild after editing Markdown only

```powershell
python tools\build_graph.py --all
python tools\validate.py
```

Run `npm run build` only when front-end source files have changed. You can also execute `python tools\pipeline.py --skip-extract`.

## Optional local title enrichment

The shipped source headings have reviewed Chinese translations. For newly extracted headings, a local Ollama model can create a reviewable user mapping:

```powershell
python tools\enrich_ollama.py --model YOUR_INSTALLED_MODEL
python tools\generate_markdown.py --clean
python tools\build_graph.py --all
```

Only short headings are sent to the local Ollama endpoint; the full source text is not sent by this tool.

## Optional private bilingual content enrichment

The release corpus is a complete **structural layer**: articles, numbered sections, page coordinates, authors, branches, explicit book references, and original structural synopses. It does not reproduce or translate the book paragraph by paragraph. With your own legally obtained PDF, an optional local Ollama workflow can add richer bilingual summaries, intuition, main objects, key ideas, and guiding questions.

First create private text caches on your own machine:

```powershell
python tools\extract_book.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf `
  --output build\book_catalog.json `
  --level sections `
  --cache-text
```

Inspect a small batch before generating it:

```powershell
python tools\enrich_content_ollama.py `
  --model YOUR_INSTALLED_MODEL `
  --scope sections `
  --branch analysis `
  --limit 10 `
  --dry-run
```

Then generate and compile the reviewed result:

```powershell
python tools\enrich_content_ollama.py `
  --model YOUR_INSTALLED_MODEL `
  --scope sections `
  --branch analysis `
  --limit 10

python tools\generate_markdown.py --clean
python tools\build_graph.py --all
python tools\validate.py
```

The resumable output is `config/content_enrichment.user.json`; its schema is demonstrated in `config/content_enrichment.example.json`. Use `--overwrite` to regenerate existing records and process the book branch by branch or part by part. Enriching all 794 source sections normally requires about 794 local model calls. Treat model output as a draft and review mathematical terminology. Private caches and user enrichment files remain local and are excluded by `.gitignore`.

Before creating a copyright-conscious distributable copy, run:

```powershell
python tools\sanitize_catalog.py
```

This removes source prose and cache paths from the release catalogue while preserving headings, hierarchy, page metadata, hashes, and relation counts.

## Data model

Every graph node has one Chinese and one English Markdown file with the same stable `id`. Relations live in the source node's YAML front matter. The Markdown body is rendered when a node is selected.

Relation layers are:

- `curated` — human-authored mathematical semantics;
- `source-structure` — article/subsection hierarchy;
- `source-alignment` — source subsection to primary concept alignment;
- `book-crossref` — an explicit reference made by the book.

A `book-crossref` edge is evidence of a source reference, not automatically a prerequisite, implication, or generalization.

See [docs/MARKDOWN_SCHEMA.md](docs/MARKDOWN_SCHEMA.md), [docs/WIN11_QUICKSTART_CN.md](docs/WIN11_QUICKSTART_CN.md), and [CORPUS_REPORT.md](CORPUS_REPORT.md).
