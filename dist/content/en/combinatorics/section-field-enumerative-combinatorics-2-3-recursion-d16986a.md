---
id: section-field-enumerative-combinatorics-2-3-recursion-d16986a
lang: en
name: Recursion
name_other: 递归
name_cn: 递归
name_en: Recursion
kind: section
kind_label: Source section
branch: combinatorics
branch_name: Combinatorics
summary: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Recursion.” It is indexed as part of Combinatorics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“递归”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Recursion.” It is indexed as part of Combinatorics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- nonlinear
- nonlocal
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: IV.18 §2.3
book_page: 552
book_page_end: 552
pdf_page: 575
pdf_page_end: 575
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 递归
- Recursion
- IV.18 §2.3
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- nonlinear
- nonlocal
source_synopsis_en: ''
outline: []
parent: section-field-enumerative-combinatorics-2-methods-b478496
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8d27475ad71e9a52201a0ff58627206dccaaeb3248909092a4736d9f81b3c583
source_character_count: 1572
content_path: en/combinatorics/section-field-enumerative-combinatorics-2-3-recursion-d16986a.md
relations:
- target: section-field-enumerative-combinatorics-2-methods-b478496
  type: belongs_to
  label: belongs to
  note: Recursion is a source-section node nested under Methods.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-2-3-recursion-d16986a
definition_count: 0
theory_statement_count: 0
formula_count: 12
concept_marker_count: 2
expanded_reference_count: 0
formula_confidence:
  high: 9
  medium: 2
  low: 1
---

# Recursion

> 中文：**递归**

## Overview

Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Recursion.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Combinatorics**
- Source location: **IV.18 §2.3**
- Printed page: **552**
- PDF page: **575**
- Author: **Doron Zeilberger**
- Parent article: **Enumerative and Algebraic Combinatorics** / 枚举与代数组合

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Methods**: Recursion is a source-section node nested under Methods.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Recursion: complete mathematical theory card

> 中文: **Recursion**

## Source and coverage

- **Source location:** IV.18 §2.3
- **Branch:** combinatorics
- **Definition statements:** 0
- **Theory statements:** 0
- **Formulae:** 12
- **Concept markers:** 2
- **Explicit references:** 0

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.575 · `high`

$$
A_{n - 1}, A_{n - 2},..., A_{0}
$$

- **Source transcription:** `An-1, An-2,..., A0`
- **Context:** applied to the sets An-1, An-2,..., A0. Then an satisfies
- **Transcription note:** clean mathematical typography

### F2. recurrence · PDF p.575 · `high`

$$
a_{n} = P(a_{n - 1}, a_{n - 2},..., a_{0}).
$$

- **Source transcription:** `an = P(an-1, an-2,..., a0).`
- **Context:** applied to the sets An-1, An-2,..., A0. Then an satisfies a recurrence relation of the form For example, let An be the set of example (iv). If a sequence in An starts with a 1, then the rest of the
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.575 · `high`

$$
A_{n - 1}
$$

- **Source transcription:** `An-1`
- **Context:** possible, we can decompose An into 1An-1 and 2An-2,
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.575 · `high`

$$
A_{n - 2},
$$

- **Source transcription:** `An-2,`
- **Context:** possible, we can decompose An into 1An-1 and 2An-2,
- **Transcription note:** clean mathematical typography

### F5. definition · PDF p.575 · `high`

$$
A_{n - 2}
$$

- **Source transcription:** `An-2`
- **Context:** An-1, and 2An-2 is defined similarly. Since the sizes of
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.575 · `high`

$$
1A_{n - 1}
$$

- **Source transcription:** `1An-1`
- **Context:** 1An-1 and 2An-2 are clearly an-1 and an-2, it follows
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.575 · `high`

$$
a_{n} = a_{n - 1} + a_{n - 2}
$$

- **Source transcription:** `an = an-1 + an-2`
- **Context:** that an = an-1 + an-2, which yields answer (iii).
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.575 · `high`

$$
[L_{1}]L_{2}
$$

- **Source transcription:** `[L1]L2`
- **Context:** written recursively as [L1]L2, where L1 and L2 are
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.575 · `medium`

$$
L_{1} = [ ] [ ] \text{and} L_{2} = [ [ ] ] [ [ ] [ [ ] ] ] [ [ ] [ ] ] [ [ ] ] [ [ ] [ [ ] ] ]"\frac{n}{k}\frac{-}{=}\frac{1}{0}A_{k}\times A. If_{n -} L_{1 - 1 k} has k pairs, \text{then}
$$

- **Source transcription:** `L1 = [] [] and L2 = [[]] [[] [[]]] [[] []] [[]] [[] [[]]]"nk=-01Ak×A. Ifn- L1-1k has k pairs, then`
- **Context:** written recursively as [L1]L2, where L1 and L2 are smaller (possibly empty) legal bracketings. For examk=0akan-1-k. This is a nonlinear cardinalities, an =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.575 · `medium`

$$
n-1
$$

- **Source transcription:** `n-1`
- **Context:** written recursively as [L1]L2, where L1 and L2 are smaller (possibly empty) legal bracketings. For examk=0akan-1-k. This is a nonlinear cardinalities, an =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. recurrence · PDF p.575 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a_{n} =
```

- **Source transcription:** `an =`
- **Context:** n-1 k=0akan-1-k. This is a nonlinear (in fact, quadratic) and nonlocal recurrence, but it is nevertheless one that satisfies Wilf’s dictum.
- **Transcription note:** expression appears truncated

### F12. equation-or-identity · PDF p.575 · `high`

$$
a_{k = 0 k}a_{n - 1 - k}
$$

- **Source transcription:** `k=0akan-1-k`
- **Context:** k=0akan-1-k. This is a nonlinear
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **nonlinear — 非线性** · PDF p.575
- **nonlocal — nonlocal** · PDF p.575

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
