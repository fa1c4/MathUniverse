# MathUniverse Markdown schema

Every graph node is stored in both languages:

```text
content/cn/<branch>/<id>.md
content/en/<branch>/<id>.md
```

The two files must have the same stable `id`, `kind`, branch, source coordinates, and relation topology. Display strings and prose are localized.

## Node front matter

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
content_status: curated-article-synopsis
translation_quality: curated
source_sha256: '<sha256>'
source_character_count: null
content_path: cn/analysis/concept-fourier-transform.md
relations: []
---
```

The Markdown body after the front matter is rendered in the node detail panel.

## Supported node kinds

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
```

`section` is the optional fine-grained source layer. Its `source_kind` can record the extractor's inferred semantic subtype without changing its visualization layer.

## Provenance and status fields

| Field | Meaning |
|---|---|
| `section` | Source coordinate such as `III.27` or `IV.12 §3.4`; `custom` for user nodes. |
| `book_page`, `book_page_end` | Printed page range. |
| `pdf_page`, `pdf_page_end` | One-based PDF page range. |
| `parent` | Immediate source parent node for nested sections. |
| `parent_article` | Top-level source article node. |
| `content_status` | For example `curated-article-synopsis`, `structural-paraphrase`, or `user-authored`. |
| `translation_quality` | For example `curated`, `reviewed`, or `mixed-draft`. |
| `source_sha256` | Hash of the private source span used during extraction; source prose need not be distributed. |
| `source_character_count` | Optional length of that private source span. |
| `content_path` | Path copied under `/content/` in the static build. |

## Optional private content enrichment

When `config/content_enrichment.user.json` exists, `tools/generate_markdown.py` merges matching records into the generated knowledge cards. A minimal example is:

```json
{
  "III.27": {
    "summary_en": "An original English synopsis.",
    "summary_cn": "原创中文概述。",
    "intuition_en": "Frequency-domain intuition.",
    "intuition_cn": "频域直觉。",
    "objects_en": ["functions", "distributions"],
    "objects_cn": ["函数", "分布"],
    "key_ideas_en": ["frequency decomposition"],
    "key_ideas_cn": ["频率分解"],
    "questions_en": ["When is inversion valid?"],
    "questions_cn": ["何时可以反演？"]
  }
}
```

Keys may be source coordinates such as `III.27` or stable node IDs. The generator localizes the matching fields into `summary`, `intuition`, `objects`, `key_ideas`, and `questions` while retaining both language-specific variants in front matter. See `config/content_enrichment.example.json` and `tools/enrich_content_ollama.py`.

## Relation schema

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
```

| Field | Meaning |
|---|---|
| `target` | Existing target node ID. |
| `type` | Machine-readable relation type. |
| `label` | Localized label shown in the UI. |
| `note` | Explanation shown when the line is selected. |
| `directed` | Whether source-to-target direction has semantic meaning. |
| `weight` | Relative force/semantic strength. |
| `hidden` | Whether the individual relation is hidden by default. |
| `layer` | Relation provenance layer. |
| `pdf_pages` | Source PDF pages supporting an extracted reference. |
| `count` | Number of repeated references after aggregation. |

## Relation layers

```text
curated
source-structure
source-alignment
book-crossref
```

Common relation types include:

```text
contains, subfield_of, belongs_to, studies,
prerequisite, supports, generalizes, generalized_by,
models, represented_by, theorem_about, duality,
related, contrast, solves, used_by, used_in_proof,
central_to, classifies, application_of, explains,
cross_reference
```

Localized labels are defined in `config/relations.json`. Front-end styling and layer groups are defined in `src/main.js`.

## Build contract

`tools/build_graph.py` compiles front matter and body text into `mathGraph.cn.json` and `mathGraph.en.json`. `tools/validate.py` checks bilingual ID and relation parity, source coverage, runtime counts, relation targets, and published content paths.
