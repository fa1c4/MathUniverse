# MathUniverse corpus and coverage report

## Release summary

| Metric | Value |
|---|---:|
| Source PDF pages | 1,057 |
| Indexed non-biographical source articles | 192 / 192 |
| Numbered source subsections | 794 / 794 |
| Primary knowledge nodes per language | 242 |
| Total graph nodes per language | 1,036 |
| Markdown files per language | 1,050 |
| Relations per language | 4,251 |
| Curated semantic relations | 711 |
| Source-hierarchy relations | 809 |
| Source-to-concept alignment relations | 49 |
| Published book cross-reference relations | 2,682 |
| Raw explicit reference occurrences | 3,744 |
| Mathematical branch regions | 12 |
| Relation types | 52 |
| Reviewed bilingual node titles | 1,036 / 1,036 |

## Source-article coverage

The default concept/theory corpus indexes every formal article in these parts:

| Part | Role | Articles |
|---|---|---:|
| I | Introduction and foundational language | 4 |
| II | Origins of modern mathematics | 7 |
| III | Mathematical concepts | 99 |
| IV | Branches of mathematics | 26 |
| V | Theorems and problems | 35 |
| VII | Influence and applications | 14 |
| VIII | Final perspectives and mathematical practice | 7 |
| **Total** |  | **192** |

Part VI consists of biographies. It is excluded from the default mathematical-object graph so that people and mathematical concepts do not become one undifferentiated node layer. `extract_book.py --include-biographies` can still create a structural catalogue for a future history/person layer, but those entries require additional branch and visualization policy before being promoted into the main graph.

## Node composition

| Kind | Count per language |
|---|---:|
| Numbered source section | 794 |
| Mathematical concept | 99 |
| Foundational concept | 37 |
| Theorem | 28 |
| Mathematical field | 26 |
| Method/history/overview article | 18 |
| Application area | 14 |
| Branch hub | 12 |
| Open problem | 4 |
| Conjecture | 2 |
| Paradox | 1 |
| Root map | 1 |
| **Total** | **1,036** |

The 242 primary nodes are deliberately stable and human-maintainable. The 794 source-section nodes form a finer, optional layer that can be shown or hidden in the UI.

## Branch regions including source sections

| Branch | Nodes per language |
|---|---:|
| Applications and interdisciplinary mathematics | 172 |
| Foundations, logic, and set theory | 137 |
| Geometry | 100 |
| Algebra | 99 |
| Number theory | 97 |
| Analysis | 92 |
| Mathematical physics | 89 |
| Computation, algorithms, and numerics | 72 |
| Differential equations and dynamics | 60 |
| Combinatorics | 48 |
| Topology | 48 |
| Probability and statistics | 21 |
| Root map | 1 |

Branch assignment is a visualization coordinate, not a claim that a topic belongs to only one subject. Cross-branch links preserve overlaps.

## Relation layers

### 1. Curated semantic layer — 711 links

Human-authored relations include prerequisite, studies, uses, generalizes, duality, theorem-about, application-of, model, construction, representation, classification, and related structural meanings.

### 2. Source-structure layer — 809 links

These attach source articles to branch regions and numbered subsections to their immediate parent subsection or article.

### 3. Source-alignment layer — 49 links

These align a numbered source section with an existing primary node when the heading and source coordinate provide a reliable match.

### 4. Book-cross-reference layer — 2,682 links

The extractor recognizes references such as `[III.27]` and `[IV.11 §3]`, aggregates repeats from one source node to one target, and records PDF pages and counts. The raw catalogue contains 3,744 occurrences and 3,543 grouped source records; 2,682 graph edges remain after target mapping, self-reference removal, and deduplication.

A cross-reference means only that the book explicitly points from one location to another. It does not by itself state a mathematical prerequisite, implication, equivalence, or generalization.

## Bilingual content model

Each node has matching files:

```text
content/cn/<branch>/<id>.md
content/en/<branch>/<id>.md
```

Each knowledge card stores:

- current- and alternate-language titles;
- an original structural synopsis;
- branch and node type;
- article/subsection code;
- printed-book and PDF page locations;
- author when available;
- parent article/subsection;
- guiding questions;
- localized outgoing relations;
- provenance hashes and content/translation status.

All 1,036 released node titles have reviewed Chinese and English labels. The body text is a structural synopsis, not a paragraph-by-paragraph translation of the book.

### Optional private deep-enrichment layer

Users who possess a lawful local copy of the PDF may run `extract_book.py --cache-text` followed by `enrich_content_ollama.py`. This optional workflow sends selected private source spans only to a locally running Ollama model and writes reviewable bilingual fields—summary, intuition, main objects, key ideas, and questions—to `config/content_enrichment.user.json`. It is deliberately separate from the deterministic release build because model output requires mathematical review and because a complete 794-section run can be computationally expensive.

The generated Markdown compiler automatically consumes that user file when present. `tools/sanitize_catalog.py` removes source prose and private cache paths before redistribution.

## Reproducibility and validation

```powershell
python tools\pipeline.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf
```

The current validation checks:

- Chinese/English node ID parity;
- Chinese/English relation parity;
- every relation target exists;
- all 192 source articles are represented;
- all 794 numbered subsections are represented;
- runtime JSON counts and IDs match Markdown;
- published Markdown paths exist;
- duplicate and self-loop policy.

The latest report is in `reports/validation_report.json`.

## Copyright-conscious release

The distributed `build/book_catalog.json` retains headings, hierarchy, pages, hashes, and reference counts, but source prose and local cache paths are removed by `tools/sanitize_catalog.py`. The PDF is not included. Users regenerate private source-derived working data from a legally obtained copy.
