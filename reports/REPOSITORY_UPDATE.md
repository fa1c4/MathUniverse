# MathUniverse v0.5.0 repository update

This report compares the final v0.5.0 repository with the uploaded baseline archive `MathUniverse-main-v0.zip`.

## Exact change count

| Status | Files |
|---|---:|
| Added | 13,651 |
| Modified | 5,950 |
| Deleted/replaced build assets | 2 |
| **Total functional file changes** | **19,603** |

The exact path, size, and SHA-256 list is in:

- `reports/changed_files.json`
- `reports/changed_files.txt`

Those two files and this report are listed as generated reporting artifacts without self-referential hashes.

## 1. New deep mathematical extraction layer

### Added tools

```text
tools/extract_math_content.py
tools/reextract_formulas_parallel.py
tools/repair_index_entries.py
tools/enrich_math_markdown.py
```

Their responsibilities are:

- extract definitional statements, theory/result statements, concept markers, formula candidates, and expanded references;
- rerun formula extraction in parallel using PDF font/script geometry;
- resolve abbreviated printed-page ranges and map index entries to source cards;
- fill bilingual deep-theory sections and generate printed-index cards.

### Modified tools

```text
tools/build_graph.py
tools/enrich_content_ollama.py
tools/generate_markdown.py
tools/pipeline.py
tools/text_utils.py
```

Notable changes:

- `pipeline.py` now rebuilds the full v0.5 deep corpus by default;
- `text_utils.py` supports Markdown inline/display math and native-MathML placeholders;
- `build_graph.py` supports `index_term`, deep-math counts, `source-index`, and always synchronizes `dist/data` plus `dist/content`;
- existing generators preserve/consume the new deep-content metadata.

## 2. Machine-readable catalogues and reports

### Added

```text
build/book_catalog.full.json
build/math_content_catalog.json
reports/extraction_report_full.md
reports/math_content_extraction_report.md
reports/markdown_enrichment_report.json
```

### Modified

```text
build/book_catalog.json
build/graph_build_report.json
reports/validation_report.json
```

`build/math_content_catalog.json` contains 986 source entries, 3,614 definitional statements, 4,532 theory statements, 12,343 concept markers, 9,259 unique formula candidates, 2,661 expanded reference records, and 2,273 printed-index entries.

## 3. Bilingual Markdown corpus

### Modified source cards

```text
content/en/**/*.md    986 source article/section cards enriched
content/cn/**/*.md    986 source article/section cards enriched
content/{en,cn}/manifest.json updated
```

Each enriched card now has a generated block bounded by:

```text
<!-- MATH-CONTENT:START -->
<!-- MATH-CONTENT:END -->
```

The block contains definitions, Markdown-LaTeX formulae, theory statements, concept inventory, expanded references, evidence pages, and transcription confidence.

### Added printed-index cards

```text
content/en/index/*.md    2,273 files
content/cn/index/*.md    2,273 files
```

Total additions under `content/`: 4,546. Total modified files under `content/`: 1,975.

## 4. Runtime graph and published Markdown

The complete generated corpus is synchronized into both development and production trees:

```text
public/data/mathGraph.en.json
public/data/mathGraph.cn.json
public/content/en/**
public/content/cn/**

dist/data/mathGraph.en.json
dist/data/mathGraph.cn.json
dist/content/en/**
dist/content/cn/**
```

Per language, the graph now contains:

```text
3,309 nodes
10,893 relations
794 numbered-section nodes
2,273 printed-index nodes
9,259 unique formula candidates in graph metadata
```

The old hashed front-end files were replaced:

```text
DELETED  dist/assets/index-BTitQ6Na.js
DELETED  dist/assets/index-DNvnoflB.css
ADDED    dist/assets/index-D7i7DXMs.js
ADDED    dist/assets/index-BE0J5hmp.css
```

## 5. Front end and launcher

### Modified

```text
src/main.js
src/styles.css
index.html                 (content unchanged relative to baseline)
vite.config.js
package.json
package-lock.json
start.py
```

Implemented behavior:

- optional printed-index node layer;
- formula/definition/theory/reference counts in node details;
- KaTeX parsing with native MathML output;
- no bundled KaTeX font assets in `dist/`;
- `runtime-config.json` now reports app/schema/corpus versions;
- Vite no longer recopies thousands of Markdown files; `build_graph.py` owns corpus synchronization.

## 6. Versioning and documentation

### Added

```text
VERSION
CHANGELOG.md
```

### Modified

```text
README.md
README_CN.md
README_EN.md
CORPUS_REPORT.md
docs/MARKDOWN_SCHEMA.md
docs/WIN11_QUICKSTART_CN.md
.gitignore
```

The current identifiers are:

```text
app_version=0.5.0
schema_version=0.2.0
corpus_version=pcm-2008-bilingual-r2
```

## 7. Release cleanup

The final archive intentionally excludes:

```text
source/The-Princeton-Companion-to-Mathematics.pdf
work/
node_modules/
__pycache__/
.venv/
temporary *.noindex.json / *.tmp.json files
```

The source PDF is required only when re-running extraction on the user's own machine.

## 8. Verification performed

```text
Python compile check: passed
Bilingual validation: passed
English graph: 3,309 nodes / 10,893 links
Chinese graph: 3,309 nodes / 10,893 links
Article coverage: 192 / 192
Numbered-section coverage: 794 / 794
start.py --cn: HTTP runtime check passed
start.py --en: HTTP runtime check passed
runtime-config versions: 0.5.0 / 0.2.0 / pcm-2008-bilingual-r2
Formula placeholders in representative node: present
Bundled font-file scan in dist/ and public/: no matches
```

## 9. Mathematical review boundary

The source-grounded extraction is comprehensive at the article/numbered-section level, but automatic PDF formula transcription is not equivalent to expert typesetting. In particular, 1,091 medium-confidence and 1,676 low-confidence unique formula candidates should be checked against their recorded PDF pages before formal mathematical use. Chinese cards retain the complete English mathematical statements where a fully reviewed Chinese translation is not available.
