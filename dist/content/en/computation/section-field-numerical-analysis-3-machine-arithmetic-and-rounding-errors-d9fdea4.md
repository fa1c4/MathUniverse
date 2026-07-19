---
id: section-field-numerical-analysis-3-machine-arithmetic-and-rounding-errors-d9fdea4
lang: en
name: Machine Arithmetic and Rounding Errors
name_other: 机器算术与舍入误差
name_cn: 机器算术与舍入误差
name_en: Machine Arithmetic and Rounding Errors
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Machine Arithmetic and Rounding Errors.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“机器算术与舍入误差”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Machine Arithmetic and Rounding Errors.” It is indexed as part of Computation, Algorithms & Numerics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- IEEE arithmetic
- machine epsilon
- numerical instability
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.21 §3
book_page: 605
book_page_end: 606
pdf_page: 628
pdf_page_end: 629
author: Lloyd N. Trefethen
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 机器算术与舍入误差
- Machine Arithmetic and Rounding Errors
- IV.21 §3
- 数值分析
- Numerical Analysis
- IEEE arithmetic
- machine epsilon
- numerical instability
source_synopsis_en: ''
outline: []
parent: field-numerical-analysis
parent_article: field-numerical-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ed9e9b4d8ee5bdfdefda1e6f142a54aa6cf6a0e556a3232bb572e5f54bc00741
source_character_count: 4788
content_path: en/computation/section-field-numerical-analysis-3-machine-arithmetic-and-rounding-errors-d9fdea4.md
relations:
- target: field-numerical-analysis
  type: belongs_to
  label: belongs to
  note: Machine Arithmetic and Rounding Errors is a source-section node nested under Numerical Analysis.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-numerical-analysis-3-machine-arithmetic-and-rounding-errors-d9fdea4
definition_count: 2
theory_statement_count: 0
formula_count: 8
concept_marker_count: 3
expanded_reference_count: 0
formula_confidence:
  high: 6
  low: 1
  medium: 1
---

# Machine Arithmetic and Rounding Errors

> 中文：**机器算术与舍入误差**

## Overview

Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Machine Arithmetic and Rounding Errors.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.21 §3**
- Printed page: **605**
- PDF page: **628**
- Author: **Lloyd N. Trefethen**
- Parent article: **Numerical Analysis** / 数值分析

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Numerical Analysis**: Machine Arithmetic and Rounding Errors is a source-section node nested under Numerical Analysis.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Machine Arithmetic and Rounding Errors: complete mathematical theory card

> 中文: **Machine Arithmetic and Rounding Errors**

## Source and coverage

- **Source location:** IV.21 §3
- **Branch:** computation
- **Definition statements:** 2
- **Theory statements:** 0
- **Formulae:** 8
- **Concept markers:** 3
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.628-629; confidence `medium`

An IEEE (double precision) real number consists of a 64-bit word divided into 53 bits for a signed fraction in base 2 and 11 bits for a signed exponent.

### D2. machine epsilon

- **Chinese term:** machine epsilon
- **Evidence:** PDF p.628-629; confidence `medium`

Here ε is a very small quantity, no greater in absolute value than a number known as machine epsilon, denoted by ε mach, that measures the accuracy of the computer.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.629 · `high`

$$
\approx ^{- 53}1.1 \times 10^{- 16}
$$

- **Source transcription:** `-53≈1.1 × 10-16`
- **Context:** for a signed exponent. Since 2-53≈1.1 × 10-16, IEEE
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.629 · `high`

$$
\approx ^{\pm 2 10}10^{\pm 308},
$$

- **Source transcription:** `±210≈10±308,`
- **Context:** ative accuracy of about 16 digits. Since 2±210≈10±308,
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.629 · `high`

$$
.^{- 308}
$$

- **Source transcription:** `-308.`
- **Context:** down to about 10-308.
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.629 · `high`

$$
*y = (x \ast y)(1 + \varepsilon ).
$$

- **Source transcription:** `*y = (x ∗y)(1 + ε).`
- **Context:** *y = (x ∗y)(1 + ε).
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.629 · `high`

$$
y = (x \ast y)(1 + \varepsilon ).
$$

- **Source transcription:** `y = (x ∗y)(1 + ε).`
- **Context:** that there is no underflow or overflow, x ⃝ Here ε is a very small quantity, no greater in absolute value than a number known as machine epsilon,
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.629 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 2^{- 53} \approx 1.1 \times
```

- **Source transcription:** `= 2-53≈1.1 ×`
- **Context:** computer. In the IEEE system, εmach = 2-53≈1.1 ×
- **Transcription note:** expression appears truncated

### F7. mathematical-expression · PDF p.629 · `high`

$$
10^{- 16}.
$$

- **Source transcription:** `10-16.`
- **Context:** 10-16.
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.629 · `medium`

$$
[1, 2]
$$

- **Source transcription:** `[1, 2]`
- **Context:** Thus, on a computer, the interval [1, 2], for example,
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **IEEE arithmetic — IEEE 算术** · PDF p.629
- **machine epsilon — machine epsilon** · PDF p.629
- **numerical instability — 数值 instability** · PDF p.629

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
