---
id: concept-ordinals
lang: en
name: Ordinals
name_other: 序数
name_cn: 序数
name_en: Ordinals
kind: concept
kind_label: Mathematical concept
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Ordinals is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 刻画良序集合的次序类型，并支持超限递归和归纳。
summary_en: Ordinals is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- those
- well-ordering
- order isomorphic
- order
- type
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: III.66
book_page: 258
book_page_end: 258
pdf_page: 281
pdf_page_end: 281
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#a78bfa'
keywords:
- 序数
- Ordinals
- III.66
- 基础、逻辑与集合
- Foundations, Logic & Set Theory
- those
- well-ordering
- order isomorphic
- order
- type
source_synopsis_en: Ordinals is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: b20e20d553150a886a4328bcfe383e64379e6b384697a8912e4a90f43a070505
source_character_count: null
content_path: en/foundations/concept-ordinals.md
relations:
- target: branch-foundations
  type: belongs_to
  label: belongs to
  note: Ordinals belongs to Foundations, Logic & Set Theory.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-field-set-theory-2-the-theory-of-transfinite-numbers-befe379
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Ordinals to The Theory of Transfinite Numbers (IV.22 §2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 281
  count: 1
  evidence_en:
  - ing more examples and more on how they arise in mathematics, see set theory [IV.22 §2]. III.67
math_content_version: 0.5.0
source_catalog_id: concept-ordinals
definition_count: 3
theory_statement_count: 0
formula_count: 5
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  high: 3
  low: 2
---

# Ordinals

> 中文：**序数**

## Overview

Ordinals is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **III.66**
- Printed page: **258**
- PDF page: **281**

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **Foundations, Logic & Set Theory**: Ordinals belongs to Foundations, Logic & Set Theory.
- **book cross-reference** → **The Theory of Transfinite Numbers**: The source explicitly points from Ordinals to The Theory of Transfinite Numbers (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Ordinals: complete mathematical theory card

> 中文: **序数**

## Source and coverage

- **Source location:** III.66
- **Branch:** foundations
- **Definition statements:** 3
- **Theory statements:** 0
- **Formulae:** 5
- **Concept markers:** 5
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. those

- **Chinese term:** those
- **Evidence:** PDF p.281; confidence `high`

After all of those, we could take their “limit” (i.e., the limit of 0, 1, 2, 3,...), which is called ω.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.281; confidence `medium`

For example, the ordinals do not just consist of finite sums of ω s and natural numbers, since we can take the limit of ω, ω + ω, ω + ω + ω,..., which we might call ω 2.

### D3. order

- **Chinese term:** order
- **Evidence:** PDF p.281; confidence `medium`

Here “transfinite” means “going beyond finite.” As an example, suppose that we wish to “count, in increasing order” the elements of the well-ordered set above.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.281 · `high`

$$
\omega + \omega.
$$

- **Source transcription:** `ω + ω.`
- **Context:** on. Thus our counting is complete by time ω + ω.
- **Transcription note:** clean mathematical typography

### F2. limit · PDF p.281 · `high`

$$
\omega, \omega + \omega, \omega + \omega + \omega,...
$$

- **Source transcription:** `ω, ω + ω, ω + ω + ω,...`
- **Context:** example, the ordinals do not just consist of finite sums of ωs and natural numbers, since we can take the limit Ordinals arise in two ways (which turn out to be closely related). First, they give a measure of the “size”
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.281 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, . . ._{4} } \cup { 3
```

- **Source transcription:** `4,...} ∪{3`
- **Context:** 2, 2 3, 3 2, 5 3, 7
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.281 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, . . ._{4} }
```

- **Source transcription:** `4,...}`
- **Context:** 2, 5 3, 7 in the reals is well-ordered, while the set {...,1 4, 1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. mathematical-expression · PDF p.281 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
{. . . ,^{1}
```

- **Source transcription:** `{...,1`
- **Context:** in the reals is well-ordered, while the set {...,1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **those — those** · PDF p.281
- **well-ordering — well-ordering** · PDF p.281
- **order isomorphic — order isomorphic** · PDF p.281
- **order — order** · PDF p.281
- **type — type** · PDF p.281

## Expanded source cross-references

### R1. The Theory of Transfinite Numbers (IV.22 §2)

- **Chinese title:** The Theory of Transfinite Numbers
- **Graph node:** `section-field-set-theory-2-the-theory-of-transfinite-numbers-befe379`
- **Occurrences:** 1
- **Evidence PDF pages:** 281
> ing more examples and more on how they arise in mathematics, see set theory [IV.22 §2]. III.67


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
