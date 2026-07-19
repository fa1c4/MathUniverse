---
id: section-field-computational-complexity-3-2-deciding-versus-verifying-3abe6eb
lang: en
name: Deciding versus Verifying
name_other: 判定与验证
name_cn: 判定与验证
name_en: Deciding versus Verifying
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Deciding versus Verifying.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“判定与验证”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Deciding versus Verifying.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- decision
- short proof
- mere fact
- proof
- witness
- verification procedure
- every
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §3.2
book_page: 580
book_page_end: 581
pdf_page: 603
pdf_page_end: 604
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 判定与验证
- Deciding versus Verifying
- IV.20 §3.2
- 计算复杂性
- Computational Complexity
- decision
- short proof
- mere fact
- proof
- witness
- verification procedure
- every
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: eb7597437c1fc277156dd5b3d8469bbabcf9a042357a6af8ec20ce2f41eb8598
source_character_count: 2399
content_path: en/computation/section-field-computational-complexity-3-2-deciding-versus-verifying-3abe6eb.md
relations:
- target: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
  type: belongs_to
  label: belongs to
  note: Deciding versus Verifying is a source-section node nested under The P versus NP Question.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Deciding versus Verifying to Distinguishing Prime Numbers from Composite Numbers
    (IV.3 §2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 604
  count: 1
  evidence_en:
  - (Further details can be found in computational number theory [IV.3 §2].) However, we would like to know whether for every
    problem in NP one can do much
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-3-2-deciding-versus-verifying-3abe6eb
definition_count: 4
theory_statement_count: 0
formula_count: 5
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  low: 2
  high: 2
  medium: 1
---

# Deciding versus Verifying

> 中文：**判定与验证**

## Overview

Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Deciding versus Verifying.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §3.2**
- Printed page: **580**
- PDF page: **603**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **The P versus NP Question**: Deciding versus Verifying is a source-section node nested under The P versus NP Question.
- **book cross-reference** → **Distinguishing Prime Numbers from Composite Numbers**: The source explicitly points from Deciding versus Verifying to Distinguishing Prime Numbers from Composite Numbers (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Deciding versus Verifying: complete mathematical theory card

> 中文: **Deciding versus Verifying**

## Source and coverage

- **Source location:** IV.20 §3.2
- **Branch:** computation
- **Definition statements:** 4
- **Theory statements:** 0
- **Formulae:** 5
- **Concept markers:** 8
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. proof

- **Chinese term:** 证明
- **Evidence:** PDF p.603-604; confidence `medium`

Such a proof consists of a factor of N, and is easy to check that this proof is correct.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.603-604; confidence `medium`

(ii) x belongs to S if and only if there is some y such that (x, y) belongs to R.

### D3. proof

- **Chinese term:** 证明
- **Evidence:** PDF p.603-604; confidence `high`

When such a y exists, it is called a proof (or witness) of the fact that x belongs to S.

### D4. verification procedure

- **Chinese term:** verification procedure
- **Evidence:** PDF p.603-604; confidence `high`

The polynomialtime algorithm for determining whether a pair (x, y) belongs to R is called a verification procedure for determining whether x belongs to S.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.603 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
M(N, K) =
```

- **Source transcription:** `M(N, K) =`
- **Context:** wise. If N is prime, then M(N, K) = 0 for every K, while
- **Transcription note:** expression appears truncated

### F2. definition · PDF p.604 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
NP^{1}).
```

- **Source transcription:** `NP1).`
- **Context:** Definition (the complexity class NP1). A decision
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. inequality · PDF p.604 · `high`

$$
|y| \le
$$

- **Source transcription:** `|y| ⩽`
- **Context:** (i) There is a polynomial function p such that |y| ⩽
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.604 · `high`

$$
p(|x|) \text{\text{whenever}} (x, y) \in R.
$$

- **Source transcription:** `p(|x|) whenever (x, y) ∈R.`
- **Context:** (i) There is a polynomial function p such that |y| ⩽ tion problem. In general, any such relation R gives rise to a search problem, “Given a string x, find a string y (ii) x belongs to S if and only if there is some y such
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.604 · `medium`

$$
(x, y)
$$

- **Source transcription:** `(x, y)`
- **Context:** (ii) x belongs to S if and only if there is some y such such that (x, y) belongs to R (if such a y exists).” Now the P versus NP problem asks the following: “Are all (iii) The problem of determining whether a pair (x, y)
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **decision — decision** · PDF p.603
- **short proof — short 证明** · PDF p.603
- **mere fact — mere fact** · PDF p.604
- **proof — 证明** · PDF p.604
- **wit- — wit** · PDF p.604
- **ness — ness** · PDF p.604
- **verification procedure — verification procedure** · PDF p.604
- **every — every** · PDF p.604

## Expanded source cross-references

### R1. Distinguishing Prime Numbers from Composite Numbers (IV.3 §2)

- **Chinese title:** Distinguishing Prime Numbers from Composite Numbers
- **Graph node:** `section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da`
- **Occurrences:** 1
- **Evidence PDF pages:** 604
> (Further details can be found in computational number theory [IV.3 §2].) However, we would like to know whether for every problem in NP one can do much


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
