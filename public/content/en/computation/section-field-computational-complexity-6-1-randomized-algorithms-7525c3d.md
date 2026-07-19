---
id: section-field-computational-complexity-6-1-randomized-algorithms-7525c3d
lang: en
name: Randomized Algorithms
name_other: 随机算法
name_cn: 随机算法
name_en: Randomized Algorithms
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “Randomized Algorithms.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“随机算法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive
  procedures for “Randomized Algorithms.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- how many
- whatever the input
- bounded error, probabilistic polynomial time
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §6.1
book_page: 595
book_page_end: 595
pdf_page: 618
pdf_page_end: 618
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 随机算法
- Randomized Algorithms
- IV.20 §6.1
- 计算复杂性
- Computational Complexity
- how many
- whatever the input
- bounded error, probabilistic polynomial time
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-6-randomized-computation-e94e90f
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b8c304b0bc4260523961a6fc188973fe4a339298acffd2a3fb4ca1f90b22e215
source_character_count: 3440
content_path: en/computation/section-field-computational-complexity-6-1-randomized-algorithms-7525c3d.md
relations:
- target: section-field-computational-complexity-6-randomized-computation-e94e90f
  type: belongs_to
  label: belongs to
  note: Randomized Algorithms is a source-section node nested under Randomized Computation.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Randomized Algorithms to Distinguishing Prime Numbers from Composite Numbers (IV.3
    §2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 618
  count: 1
  evidence_en:
  - ues of k . Details of how the test works can be found in computational number theory [IV.3 §2]. It is not hard to give
    a rigorous definition of a ran-
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Randomized Algorithms to Random Variables, Mean, and Variance (III.71 §4); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 618
  count: 1
  evidence_en:
  - then M(x) is not a fixed output string, but rather a random variable [III.71 §4]. If, for example, the output is a single
    bit, then we shall make statements such as,
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-6-1-randomized-algorithms-7525c3d
definition_count: 0
theory_statement_count: 0
formula_count: 8
concept_marker_count: 3
expanded_reference_count: 2
formula_confidence:
  high: 5
  low: 2
  medium: 1
---

# Randomized Algorithms

> 中文：**随机算法**

## Overview

Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “Randomized Algorithms.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §6.1**
- Printed page: **595**
- PDF page: **618**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Randomized Computation**: Randomized Algorithms is a source-section node nested under Randomized Computation.
- **book cross-reference** → **Distinguishing Prime Numbers from Composite Numbers**: The source explicitly points from Randomized Algorithms to Distinguishing Prime Numbers from Composite Numbers (1 aggregated occurrence).
- **book cross-reference** → **Random Variables, Mean, and Variance**: The source explicitly points from Randomized Algorithms to Random Variables, Mean, and Variance (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Randomized Algorithms: complete mathematical theory card

> 中文: **Randomized Algorithms**

## Source and coverage

- **Source location:** IV.20 §6.1
- **Branch:** computation
- **Definition statements:** 0
- **Theory statements:** 0
- **Formulae:** 8
- **Concept markers:** 3
- **Explicit references:** 2

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.618 · `high`

$$
P = NP
$$

- **Source transcription:** `P = NP`
- **Context:** but it is known that if P = NP then P = BPP as
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.618 · `high`

$$
P = BPP
$$

- **Source transcription:** `P = BPP`
- **Context:** but it is known that if P = NP then P = BPP as
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.618 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{4}^{k},
```

- **Source transcription:** `4)k,`
- **Context:** As we mentioned earlier, a deterministic polynomialto detect it for any of the k numbers is at most (1 time algorithm was recently discovered for primality which is very small indeed for even modestly large val-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. equation-or-identity · PDF p.618 · `high`

$$
P = BPP.
$$

- **Source transcription:** `P = BPP.`
- **Context:** opposite, namely that P = BPP.
- **Transcription note:** clean mathematical typography

### F5. probability · PDF p.618 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
M(x) =
```

- **Source transcription:** `M(x) =`
- **Context:** “The probability that M(x) = 1 is p.” The actual value
- **Transcription note:** expression appears truncated

### F6. matrix · PDF p.618 · `medium`

$$
{0, 1}
$$

- **Source transcription:** `{0, 1}`
- **Context:** permanent of a {0, 1} matrix), computing the volume
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. definition · PDF p.618 · `high`

$$
[M(x) \ne f(x)] \le ^{1}
$$

- **Source transcription:** `[M(x) ≠f(x)] ⩽1`
- **Context:** there exists a probabilistic polynomial-time machine M of a polytope (defined by linear inequalities) in high 3for every x ∈I. dimension (see [I.4 §9] for more about this problem),
- **Transcription note:** clean mathematical typography

### F8. definition · PDF p.618 · `high`

$$
x \in I.
$$

- **Source transcription:** `x ∈I.`
- **Context:** of a polytope (defined by linear inequalities) in high such that Pr[M(x) ≠f(x)] ⩽1 dimension (see [I.4 §9] for more about this problem), computing various parameters of physical systems, etc.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **how many — 如何许多** · PDF p.618
- **whatever the input — whatever input** · PDF p.618
- **bounded error, probabilistic polynomial time — bounded error，概率多项式 time** · PDF p.618

## Expanded source cross-references

### R1. Random Variables, Mean, and Variance (III.71 §4)

- **Chinese title:** Random Variables, Mean, and Variance
- **Graph node:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **Occurrences:** 1
- **Evidence PDF pages:** 618
> then M(x) is not a fixed output string, but rather a random variable [III.71 §4]. If, for example, the output is a single bit, then we shall make statements such as,

### R2. Distinguishing Prime Numbers from Composite Numbers (IV.3 §2)

- **Chinese title:** Distinguishing Prime Numbers from Composite Numbers
- **Graph node:** `section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da`
- **Occurrences:** 1
- **Evidence PDF pages:** 618
> ues of k. Details of how the test works can be found in computational number theory [IV.3 §2]. It is not hard to give a rigorous definition of a ran-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
