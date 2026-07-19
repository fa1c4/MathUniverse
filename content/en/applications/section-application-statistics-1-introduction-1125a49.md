---
id: section-application-statistics-1-introduction-1125a49
lang: en
name: Introduction
name_other: 引言
name_cn: 引言
name_en: Introduction
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematical Statistics,” this section introduces the setting, motivation, and vocabulary for “Introduction.”
  It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
summary_cn: 本节围绕“引言”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数理统计”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematical Statistics,” this section introduces the setting, motivation, and vocabulary for “Introduction.”
  It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- sample mean
- trimmed
- mean
- probability distribution
- always
- frustrated
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.10 §1
book_page: 916
book_page_end: 918
pdf_page: 939
pdf_page_end: 941
author: Persi Diaconis
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 引言
- Introduction
- VII.10 §1
- 数理统计
- Mathematical Statistics
- sample mean
- trimmed
- mean
- probability distribution
- always
- frustrated
source_synopsis_en: ''
outline: []
parent: application-statistics
parent_article: application-statistics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2fef786e754424d8fd9a6ba99e248bdb2f419c4b071bdd5b33e35809d053e3a7
source_character_count: 6451
content_path: en/applications/section-application-statistics-1-introduction-1125a49.md
relations:
- target: application-statistics
  type: belongs_to
  label: belongs to
  note: Introduction is a source-section node nested under Mathematical Statistics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-probability-distributions
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Introduction to Probability Distributions (III.71); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 939
  count: 1
  evidence_en:
  - nonintuitive “shrinkage estimators” even when the data are drawn from a probability distribution [III.71] as natural as
    the bell-shaped curve (that is, are normally
- target: section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Introduction to The Normal Distribution and the Central Limit Theorem (III.71 §5);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 939
  count: 1
  evidence_en:
  - natural as the bell-shaped curve (that is, are normally distributed [III.71 §5]). To get an idea of why the mean may not
    always give
math_content_version: 0.5.0
source_catalog_id: section-application-statistics-1-introduction-1125a49
definition_count: 7
theory_statement_count: 0
formula_count: 5
concept_marker_count: 6
expanded_reference_count: 2
formula_confidence:
  low: 2
  high: 3
---

# Introduction

> 中文：**引言**

## Overview

Within “Mathematical Statistics,” this section introduces the setting, motivation, and vocabulary for “Introduction.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.10 §1**
- Printed page: **916**
- PDF page: **939**
- Author: **Persi Diaconis**
- Parent article: **Mathematical Statistics** / 数理统计

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematical Statistics**: Introduction is a source-section node nested under Mathematical Statistics.
- **book cross-reference** → **Probability Distributions**: The source explicitly points from Introduction to Probability Distributions (1 aggregated occurrence).
- **book cross-reference** → **The Normal Distribution and the Central Limit Theorem**: The source explicitly points from Introduction to The Normal Distribution and the Central Limit Theorem (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Introduction: complete mathematical theory card

> 中文: **Introduction**

## Source and coverage

- **Source location:** VII.10 §1
- **Branch:** applications
- **Definition statements:** 7
- **Theory statements:** 0
- **Formulae:** 5
- **Concept markers:** 6
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. sample mean

- **Chinese term:** sample 含义
- **Evidence:** PDF p.939-941; confidence `medium`

An obvious way of doing this is to use the sample mean (x 1 + x 2 + · · · + x n)/n.

### D2. trimmed

- **Chinese term:** trimmed
- **Evidence:** PDF p.939-941; confidence `medium`

However, modern statisticians use many other estimators, such as the median or the trimmed mean (where you throw away the largest and smallest 10% of the measurements and take the average of what is left).

### D3. probability distribution

- **Chinese term:** 概率分布
- **Evidence:** PDF p.939-941; confidence `medium`

One benefit of the undertaking is the discovery that the mean turns out to be inferior to nonintuitive “shrinkage estimators” even when the data are drawn from a probability distribution [III.71] as natural as the bell-shaped curve (that is, are normally distributed [III.71 §5]).

### D4. always

- **Chinese term:** always
- **Evidence:** PDF p.939-941; confidence `medium`

To get an idea of why the mean may not always give you the most useful estimate, consider the following situation.

### D5. mean

- **Chinese term:** 含义
- **Evidence:** PDF p.939-941; confidence `medium`

Mathematical Statistics means, then your guess for θ n will be the number of times the n th coin shows heads, divided by 5.

### D6. probability distribution

- **Chinese term:** 概率分布
- **Evidence:** PDF p.939-941; confidence `high`

This function P(x) is called a probability distribution.

### D7. probability distribution

- **Chinese term:** 概率分布
- **Evidence:** PDF p.939-941; confidence `high`

You are given the probability distribution P(x) and a subset A ⊂X, and you must compute or approximate P(A), which is defined to be the sum of P(x) for x in A.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.939 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x_{1} + x_{2} +
```

- **Source transcription:** `(x1 + x2 +`
- **Context:** way of doing this is to use the sample mean (x1 + x2 +
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. mathematical-expression · PDF p.939 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\cdot \cdot \cdot + x_{n})/n
```

- **Source transcription:** `· · · + xn)/n`
- **Context:** · · · + xn)/n. However, modern statisticians use many
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.939 · `high`

$$
(\theta _{1},..., \theta _{100} )
$$

- **Source transcription:** `(θ1,..., θ100)`
- **Context:** mate be for the sequence (θ1,..., θ100)? If you use the
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.940 · `high`

$$
.265+0.212(y-0.265)
$$

- **Source transcription:** `.265+0.212(y-0.265)`
- **Context:** and replaces it by 0.265+0.212(y-0.265). The number
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.940 · `high`

$$
P(x) = 1/2^{100}
$$

- **Source transcription:** `P(x) = 1/2100`
- **Context:** P(x) = 1/2100for every sequence x. Finally, A might be
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **sample mean — sample 含义** · PDF p.939
- **trimmed — trimmed** · PDF p.939
- **mean — 含义** · PDF p.939
- **probability distribution — 概率分布** · PDF p.940
- **always — always** · PDF p.940
- **frustrated — frustrated** · PDF p.941

## Expanded source cross-references

### R1. Probability Distributions (III.71)

- **Chinese title:** 概率分布
- **Graph node:** `concept-probability-distributions`
- **Occurrences:** 1
- **Evidence PDF pages:** 939
> nonintuitive “shrinkage estimators” even when the data are drawn from a probability distribution [III.71] as natural as the bell-shaped curve (that is, are normally

### R2. The Normal Distribution and the Central Limit Theorem (III.71 §5)

- **Chinese title:** The Normal Distribution and the Central Limit Theorem
- **Graph node:** `section-concept-probability-distributions-5-the-normal-distribution-and-the-central-limit-th-f28336a`
- **Occurrences:** 1
- **Evidence PDF pages:** 939
> natural as the bell-shaped curve (that is, are normally distributed [III.71 §5]). To get an idea of why the mean may not always give


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
