---
id: section-application-statistics-2-the-basic-problem-of-statistics-585b37d
lang: en
name: The Basic Problem of Statistics
name_other: 统计学的基本问题
name_cn: 统计学的基本问题
name_en: The Basic Problem of Statistics
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematical Statistics,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Basic Problem of Statistics.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“统计学的基本问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数理统计”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematical Statistics,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Basic Problem of Statistics.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- collection
- estimators
- loss function
- squared error
- risk function
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.10 §2
book_page: 918
book_page_end: 918
pdf_page: 941
pdf_page_end: 941
author: Persi Diaconis
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 统计学的基本问题
- The Basic Problem of Statistics
- VII.10 §2
- 数理统计
- Mathematical Statistics
- collection
- estimators
- loss function
- squared error
- risk function
source_synopsis_en: ''
outline: []
parent: application-statistics
parent_article: application-statistics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: problem
source_sha256: baeda68d5eb836aeb6c0d0d971b01ee9afdde23587d5ef7418a355ce62f24137
source_character_count: 2731
content_path: en/applications/section-application-statistics-2-the-basic-problem-of-statistics-585b37d.md
relations:
- target: application-statistics
  type: belongs_to
  label: belongs to
  note: The Basic Problem of Statistics is a source-section node nested under Mathematical Statistics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-statistics-2-the-basic-problem-of-statistics-585b37d
definition_count: 2
theory_statement_count: 0
formula_count: 9
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  medium: 3
  high: 6
---

# The Basic Problem of Statistics

> 中文：**统计学的基本问题**

## Overview

Within “Mathematical Statistics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Basic Problem of Statistics.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.10 §2**
- Printed page: **918**
- PDF page: **941**
- Author: **Persi Diaconis**
- Parent article: **Mathematical Statistics** / 数理统计

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematical Statistics**: The Basic Problem of Statistics is a source-section node nested under Mathematical Statistics.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Basic Problem of Statistics: complete mathematical theory card

> 中文: **The Basic Problem of Statistics**

## Source and coverage

- **Source location:** VII.10 §2
- **Branch:** applications
- **Definition statements:** 2
- **Theory statements:** 0
- **Formulae:** 9
- **Concept markers:** 5
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. estimators

- **Chinese term:** estimators
- **Evidence:** PDF p.941; confidence `medium`

Such functions are called estimators.

### D2. estimators

- **Chinese term:** estimators
- **Evidence:** PDF p.941; confidence `medium`

To evaluate and compare estimators, one more ingredient is needed: you have to know what it means to get the right answer.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.941 · `medium`

$$
|\theta -\theta (x)^ | \text{or} |\theta -\theta (x)^ |/\theta
$$

- **Source transcription:** `|θ -θ(x)^| or |θ -θ(x)^|/θ`
- **Context:** VII. The Influence of Mathematics ants are also used. The risk function R(θ,θ)^ measures the expected loss if θ is the true parameter and the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.941 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
R(\theta ,\theta )^
```

- **Source transcription:** `R(θ,θ)^`
- **Context:** ants are also used. The risk function R(θ,θ)^ measures
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. equation-or-identity · PDF p.941 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
R(\theta,\theta )^ = L(\theta,\theta (x))P^_{\theta} (dx).
```

- **Source transcription:** `R(θ,θ)^ =L(θ,θ(x))P^θ(dx).`
- **Context:** the expected loss if θ is the true parameter and the estimator θ^ is used. That is, Here, the right-hand side is notation for the average value of L(θ,θ(x))^ if x is chosen randomly accord-
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.941 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
L(\theta ,\theta (x))^
```

- **Source transcription:** `L(θ,θ(x))^`
- **Context:** value of L(θ,θ(x))^ if x is chosen randomly accord-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.941 · `high`

$$
P_{\theta}(x)
$$

- **Source transcription:** `Pθ(x)`
- **Context:** tions Pθ(x), indexed by some parameter θ. We see just
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.941 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le \theta \le 1,
```

- **Source transcription:** `⩽θ ⩽1,`
- **Context:** in the sequence chosen independently. Here 0 ⩽θ ⩽1,
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.941 · `high`

$$
\theta ^{S}(1 -\theta )^{T}
$$

- **Source transcription:** `θS(1 -θ)T`
- **Context:** and Pθ(x) is easily seen to be θS(1 -θ)T, where S is
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.941 · `high`

$$
T = 100 -S
$$

- **Source transcription:** `T = 100 -S`
- **Context:** T = 100 -S is the number of times “-” appears. This
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.941 · `high`

$$
(\theta -\theta (x))^{2},
$$

- **Source transcription:** `(θ -θ(x))^2,`
- **Context:** widely used choice is the squared error (θ -θ(x))^2,
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **collection — collection** · PDF p.941
- **estimators — estimators** · PDF p.941
- **loss function — loss 函数** · PDF p.941
- **squared error — squared error** · PDF p.941
- **risk function — risk 函数** · PDF p.941

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
