---
id: section-core-axiom-4-levels-of-formality-9f44eea
lang: en
name: Levels of Formality
name_other: 形式化程度的层次
name_cn: 形式化程度的层次
name_en: Levels of Formality
kind: section
kind_label: Source section
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Within “The Language and Grammar of Mathematics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Levels of Formality.” It is indexed as part of Foundations, Logic & Set Theory and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“形式化程度的层次”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学的语言与语法”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “The Language and Grammar of Mathematics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Levels of Formality.” It is indexed as part of Foundations, Logic & Set Theory and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- not
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: I.2 §4
book_page: 16
book_page_end: 16
pdf_page: 39
pdf_page_end: 39
author: null
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 形式化程度的层次
- Levels of Formality
- I.2 §4
- 数学的语言与语法
- The Language and Grammar of Mathematics
- not
source_synopsis_en: ''
outline: []
parent: core-axiom
parent_article: overview-language-grammar
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8d51a17e67bcff62545e1d74b486366dfbb97f516a75a12858be0390b3c39a40
source_character_count: 3358
content_path: en/foundations/section-core-axiom-4-levels-of-formality-9f44eea.md
relations:
- target: overview-language-grammar
  type: belongs_to
  label: belongs to
  note: Levels of Formality is a source-section node nested under The Language and Grammar of Mathematics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-core-axiom-4-levels-of-formality-9f44eea
definition_count: 2
theory_statement_count: 1
formula_count: 6
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 4
  low: 2
---

# Levels of Formality

> 中文：**形式化程度的层次**

## Overview

Within “The Language and Grammar of Mathematics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Levels of Formality.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **I.2 §4**
- Printed page: **16**
- PDF page: **39**
- Parent article: **The Language and Grammar of Mathematics** / 数学的语言与语法

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **The Language and Grammar of Mathematics**: Levels of Formality is a source-section node nested under The Language and Grammar of Mathematics.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Levels of Formality: complete mathematical theory card

> 中文: **Levels of Formality**

## Source and coverage

- **Source location:** I.2 §4
- **Branch:** foundations
- **Definition statements:** 2
- **Theory statements:** 1
- **Formulae:** 6
- **Concept markers:** 1
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.39; confidence `medium`

(16) ∃ n ∈ N What does it mean to say that A has a least element?

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.39; confidence `medium`

It means that there exists an element x of A such that every element y of A is either greater than x or equal to x itself.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.39 · `high`

$$
(16) \exists n \in \mathbb{N}
$$

- **Source transcription:** `(16) ∃n ∈N`
- **Context:** This can be stated symbolically: n ∈A. What does it mean to say that A has a least element? It means that there exists an element x of A such that
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.39 · `high`

$$
n \in A.
$$

- **Source transcription:** `n ∈A.`
- **Context:** to say that there is a positive integer that belongs to A. This can be stated symbolically: (16) ∃n ∈N What does it mean to say that A has a least element?
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.39 · `high`

$$
(17) \exists x \in A
$$

- **Source transcription:** `(17) ∃x ∈A`
- **Context:** x itself. This formulation is again ready to be translated into symbols: ∀y ∈A (y > x) ∨(y = x).
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.39 · `high`

$$
\forall y \in A (y > x) \lor (y = x).
$$

- **Source transcription:** `∀y ∈A(y > x) ∨(y = x).`
- **Context:** into symbols: (17) ∃x ∈A Statement (15) says that (16) implies (17) for every set A of positive integers. Thus, it can be written symbolically
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.39 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(18) \forall A[( \subset \exists \Rightarrow n\mathbb{N}( \in \exists x\mathbb{N} \in nA \in \forall A)y \in A
```

- **Source transcription:** `(18) ∀A[(⊂∃⇒nN(∈∃xN ∈nA ∈ ∀A)y ∈A`
- **Context:** of positive integers. Thus, it can be written symbolically as follows: (y > x) ∨(y = x))]. Here we have two very different modes of presenta-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. inequality · PDF p.39 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(y > x) ∨(y = x))].
```

- **Source transcription:** `(y > x) ∨(y = x))].`
- **Context:** n ∈A) ⇒(∃x ∈A ∀y ∈A Here we have two very different modes of presentation of the same mathematical fact. Obviously (15) is
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.39 · `medium`

Consider, for example, the following reformulation of the principle of mathematical induction, which underlies many proofs: (15) Every nonempty set of positive integers has a least element.


## Mathematical concept inventory

- **not — 非** · PDF p.39

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
