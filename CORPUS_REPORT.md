# MathUniverse v0.5.0 corpus and coverage report

## Release identifiers

| Component | Version |
|---|---|
| Application | `0.5.0` |
| Markdown/graph schema | `0.2.0` |
| Mathematical corpus | `pcm-2008-bilingual-r2` |

## Release summary

| Metric | Value |
|---|---:|
| Source PDF pages | 1,057 |
| Indexed non-biographical source articles | 192 / 192 |
| Numbered source subsections | 794 / 794 |
| Source entries with deep cards | 986 |
| Primary knowledge nodes per language | 242 |
| Printed-index nodes per language | 2,273 |
| Total graph nodes per language | 3,309 |
| Markdown files per language | 3,324 |
| Relations per language | 10,893 |
| Curated semantic relations | 711 |
| Source-hierarchy relations | 809 |
| Source-to-concept alignment relations | 49 |
| Published book cross-reference relations | 2,717 |
| Printed-index location relations | 6,607 |
| Raw explicit reference occurrences | 3,744 |
| Expanded grouped reference records | 2,661 |
| Mathematical branch regions | 12 |
| Relation types | 53 |

## Deep mathematical content

| Extracted object | Count |
|---|---:|
| Definitional statements | 3,614 |
| Theory/result/property statements | 4,532 |
| Distinct concept markers | 12,343 |
| Unique formula candidates | 9,259 |
| Formula placements in article/section cards | 16,361 |
| Printed-index entries | 2,273 |

### Formula transcription confidence

| Confidence | Unique formulae |
|---|---:|
| High | 6,492 |
| Medium | 1,091 |
| Low | 1,676 |
| **Total** | **9,259** |

“Unique formula candidates” counts deduplicated source expressions in `build/math_content_catalog.json`. “Formula placements” counts every occurrence embedded in an article or numbered-section Markdown card; article cards roll up material from their sections, so the placement count is deliberately larger.

## Source-article coverage

The concept/theory corpus indexes every formal article in these parts:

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

Part VI contains 96 biographical entries. It is not promoted into the mathematical-object graph by default, but references to mathematicians may still appear in concept inventories and the printed index.

## Node composition

| Kind | Count per language |
|---|---:|
| Printed source index term | 2,273 |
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
| **Total** | **3,309** |

The 242 primary nodes remain stable and human-maintainable. The 794 source sections and 2,273 index terms are optional source-navigation layers.

## Branch distribution

| Branch | Nodes per language |
|---|---:|
| Foundations, logic, and set theory | 628 |
| Applications and interdisciplinary mathematics | 403 |
| Number theory | 323 |
| Geometry | 304 |
| Analysis | 289 |
| Algebra | 287 |
| Computation, algorithms, and numerics | 242 |
| Mathematical physics | 237 |
| Differential equations and dynamics | 224 |
| Topology | 175 |
| Combinatorics | 140 |
| Probability and statistics | 56 |
| Root map | 1 |

Branch assignment is a visualization coordinate, not an assertion that a topic belongs to only one subject.

## Relation layers

### 1. Curated semantic layer — 711

Human-authored relations include prerequisite, studies, uses, generalizes, duality, theorem-about, application-of, model, construction, representation, classification, and related meanings.

### 2. Source-structure layer — 809

These attach source articles to branch regions and numbered sections to their immediate parent section or article.

### 3. Source-alignment layer — 49

These align a source section with a primary node when title/source-coordinate evidence provides a reliable match.

### 4. Book-cross-reference layer — 2,717

The extractor recognizes bracketed references such as `[III.27]` and `[IV.11 §3]`, expands article/section targets, aggregates repeats, and records evidence pages and contexts. A cross-reference records the source book’s navigation; it does not automatically mean prerequisite, equivalence, implication, or generalization.

### 5. Source-index layer — 6,607

Printed-index cards point to all resolvable article/section locations. Abbreviated ranges such as `249–50` are expanded before source-node resolution. The printed index includes concepts, results, people, books, and source typography artifacts; it is preserved as a navigational layer rather than treated as a purified ontology.

## Definition and formula extraction method

`tools/extract_math_content.py` uses the PDF text layer, font metadata, bounding boxes, italic/definition typography, explicit phrases such as “is called”, “is defined”, and “if and only if”, and paragraph/page geometry. `tools/reextract_formulas_parallel.py` reruns the formula pass in parallel and merges page-local candidates. No OCR is used by default.

For every retained formula, the catalogue stores:

- Markdown-LaTeX transcription;
- source Unicode transcription;
- printed/PDF page;
- nearby source context;
- extraction notes;
- transcription confidence.

This makes the corpus auditable but does not make automatic transcription infallible. Complex stacked notation must be verified against the cited page.

## Bilingual content model

Each node has matching files:

```text
content/cn/<branch>/<id>.md
content/en/<branch>/<id>.md
```

All 986 source article/section cards contain a generated deep block delimited by `MATH-CONTENT:START` and `MATH-CONTENT:END`. English cards preserve source-grounded mathematical statements. Chinese cards provide localized headings, terms where mapped, and structural Chinese explanations while retaining the original English statement to protect quantifiers and formula meaning.

Translation quality in the current graph metadata:

| Status | Nodes per language |
|---|---:|
| Curated | 1,249 |
| Mixed draft | 1,816 |
| Glossary/index | 244 |

The release does not claim that every extracted mathematical sentence has been translated and expert-reviewed in Chinese.

## Reproducibility

```powershell
python tools\pipeline.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf
```

The v0.5 default pipeline performs the structural/index extraction, deep content extraction, parallel formula pass, index repair, release-safe structural catalogue generation, bilingual Markdown generation, deep-card enrichment, graph compilation, and validation.

## Validation

The current validation checks:

- Chinese/English node ID parity;
- Chinese/English relation parity;
- every relation target exists;
- all 192 source articles are represented;
- all 794 numbered subsections are represented;
- runtime JSON counts and IDs match Markdown;
- published Markdown paths exist;
- duplicate/self-loop policy.

Latest result: `reports/validation_report.json` reports `ok: true`, 3,309 nodes and 10,893 relations per language.

## Release hygiene

The release archive excludes:

- the source PDF;
- `work/source_text/` and other private caches;
- `node_modules/`;
- virtual environments;
- `config/*.user.json`.

The release includes the generated mathematical catalogue and Markdown cards so the knowledge graph can run and be audited without redistributing the original PDF.
