# MathUniverse Markdown schema v0.2.0

Every graph node is stored in both languages:

```text
content/cn/<branch>/<id>.md
content/en/<branch>/<id>.md
```

The two files must share the same stable `id`, `kind`, branch, source coordinates, and relation topology. Display strings and prose are localized. `content/{lang}/manifest.json` is generated and must not be edited by hand.

## 1. Core node front matter

```yaml
---
id: concept-fourier-transform
lang: cn
name: 傅里叶变换
name_other: Fourier Transform
name_cn: 傅里叶变换
name_en: Fourier Transform
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 把函数或分布转换到频率表述……
summary_cn: 把函数或分布转换到频率表述……
summary_en: The Fourier transform changes a function or distribution into a frequency representation ...
intuition: ''
objects: []
key_ideas: []
questions:
  - 变换是否可逆？
section: III.27
book_page: 204
book_page_end: 208
pdf_page: 227
pdf_page_end: 231
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords: [傅里叶变换, Fourier Transform, III.27]
outline: []
parent: null
parent_article: null
source_kind: null
content_status: deep-source-theory-card
translation_quality: curated
source_sha256: '<sha256>'
source_character_count: null
content_path: cn/analysis/concept-fourier-transform.md
relations: []
math_content_version: 0.5.0
source_catalog_id: concept-fourier-transform
definition_count: 6
theory_statement_count: 18
formula_count: 65
concept_marker_count: 37
expanded_reference_count: 16
formula_confidence:
  high: 52
  medium: 6
  low: 7
---
```

The Markdown body after front matter is rendered in the node-detail panel.

## 2. Supported node kinds

```text
root
branch
subfield
core
concept
theorem
conjecture
problem
paradox
overview
history
method
application
section
index_term
```

- `section` is the optional fine-grained numbered source layer.
- `index_term` is the optional printed-index layer generated under `content/{lang}/index/`.
- `source_kind` can retain a more specific extractor classification without changing visualization behavior.

## 3. Provenance and deep-math fields

| Field | Meaning |
|---|---|
| `section` | Source coordinate such as `III.27` or `IV.12 §3.4`; `index` for printed-index cards. |
| `book_page`, `book_page_end` | Printed page range. |
| `pdf_page`, `pdf_page_end` | One-based PDF page range. |
| `parent` | Immediate source parent for nested sections. |
| `parent_article` | Top-level source article. |
| `content_status` | `deep-source-theory-card`, `structural-paraphrase`, `printed-source-index`, or `user-authored`. |
| `translation_quality` | `curated`, `reviewed`, `mixed-draft`, or `glossary`. |
| `source_sha256` | Hash of the source span used during deterministic extraction. |
| `source_character_count` | Optional source-span length. |
| `content_path` | Path published under `/content/` in the static build. |
| `math_content_version` | Version of the deep mathematical extraction layer. |
| `source_catalog_id` | Stable entry ID in `build/math_content_catalog.json`. |
| `definition_count` | Number of extracted definitional statements placed in this card. |
| `theory_statement_count` | Number of extracted theorem/theory/property statements. |
| `formula_count` | Number of formula placements in this card. Article cards may roll up their child sections. |
| `concept_marker_count` | Number of distinct italic/definition-marker concepts. |
| `expanded_reference_count` | Number of grouped explicit source references with evidence. |
| `formula_confidence` | Counts of `high`, `medium`, and `low` formula transcriptions. |

## 4. Generated deep-theory block

`tools/enrich_math_markdown.py` owns the following delimited block:

```markdown
<!-- MATH-CONTENT:START -->

# Topic: complete mathematical theory card

## Rigorous definitions and definitional statements
...

## Formulae and mathematical expressions
...

## Theoretical statements, results, and properties
...

## Mathematical concept inventory
...

## Expanded source cross-references
...

<!-- MATH-CONTENT:END -->
```

Do not manually remove the delimiters. The enrichment tool replaces the whole block idempotently.

A formula entry uses Markdown display math and evidence metadata:

```markdown
### F1. mathematical-expression · PDF p.227 · `high`

$$
\widehat f(\xi)=\int_{\mathbb R^d}f(x)e^{-2\pi i x\cdot\xi}\,dx
$$

- **Source transcription:** `f(ξ) ˆ = ∫ ...`
- **English context:** ...
- **Transcription note:** reconstructed from PDF font/script geometry
```

Inline `$...$` and block `$$...$$` are converted by `tools/text_utils.py` into elements with `data-math`. The front end parses the LaTeX with KaTeX and asks it for native MathML output.

The confidence field refers to transcription confidence, not mathematical truth:

- `high`: stable single-line expression or strongly supported layout;
- `medium`: scripts, line joins, or mixed prose/math need inspection;
- `low`: likely fragment, stacked/multi-line loss, or residual prose; compare with the cited PDF page.

## 5. Printed-index card

```yaml
---
id: index-term-fourier-transform-<hash>
lang: en
name: Fourier transform
name_other: 傅里叶变换
kind: index_term
branch: analysis
section: index
book_pages: [204, 205, 206, 207]
pdf_pages: [227, 228, 229, 230]
content_status: printed-source-index
translation_quality: glossary
relations:
  - target: concept-fourier-transform
    type: indexed_at
    label: indexed at
    note: The printed index locates this term at the target source entry.
    directed: true
    weight: 0.28
    hidden: true
    layer: source-index
---
```

Index cards preserve the source index as a navigational layer. It contains mathematical terms, named results, people, books, and occasional source typography artifacts; it is not by itself a purified mathematical ontology.

## 6. Relation schema

```yaml
- target: concept-wavelets
  type: prerequisite
  label: 先修
  note: 小波分析建立在傅里叶分析的频率分解思想之上。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
  pdf_pages: []
  count: null
  evidence_en: []
```

| Field | Meaning |
|---|---|
| `target` | Existing target node ID. |
| `type` | Machine-readable relation type. |
| `label` | Localized UI label. |
| `note` | Explanation shown when the line is selected. |
| `directed` | Whether source-to-target direction has semantic meaning. |
| `weight` | Relative force/semantic strength. |
| `hidden` | Whether the individual relation is hidden by default. |
| `layer` | Relation provenance layer. |
| `pdf_pages` | Source PDF pages supporting an extracted relation. |
| `count` | Number of repeated source references after aggregation. |
| `evidence_en` | Short source contexts that explain where the link occurred. |

## 7. Relation layers

```text
curated
source-structure
source-alignment
book-crossref
source-index
```

Common types include:

```text
contains, subfield_of, belongs_to, studies,
prerequisite, supports, generalizes, generalized_by,
models, represented_by, theorem_about, duality,
related, contrast, solves, used_by, used_in_proof,
central_to, classifies, application_of, explains,
cross_reference, indexed_at
```

Localized labels live in `config/relations.json`. Front-end layer groups and styling live in `src/main.js`.

## 8. Optional private content enrichment

When `config/content_enrichment.user.json` exists, `tools/generate_markdown.py` merges matching records into the structural cards before the deterministic deep block is appended. Keys may be source coordinates or stable node IDs. This optional model-assisted layer is separate from the PDF-derived definition/formula catalogue and requires human review.

## 9. Build contract

```powershell
python tools/generate_markdown.py --clean
python tools/enrich_math_markdown.py
python tools/build_graph.py --all
python tools/validate.py
```

`build_graph.py` compiles front matter and body HTML into `mathGraph.cn.json` and `mathGraph.en.json`. `validate.py` checks bilingual ID/relation parity, target existence, all 192 articles, all 794 numbered sections, runtime counts, and published content paths.
