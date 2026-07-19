---
id: section-concept-expanders-4-applications-of-expanders-a8dbd1e
lang: en
name: Applications of Expanders
name_other: 扩展图的应用
name_cn: 扩展图的应用
name_en: Applications of Expanders
kind: section
kind_label: Source section
branch: combinatorics
branch_name: Combinatorics
summary: Within “Expanders,” this section develops applications and explains how the underlying ideas are used for “Applications
  of Expanders.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
summary_cn: 本节围绕“扩展图的应用”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“扩展图”以及组合数学知识体系中的位置。
summary_en: Within “Expanders,” this section develops applications and explains how the underlying ideas are used for “Applications
  of Expanders.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- random walk
- transition matrix
- powers
- exponentiation
- exponent
- nothing
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: III.24 §4
book_page: 198
book_page_end: 199
pdf_page: 221
pdf_page_end: 222
author: Avi Wigderson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 扩展图的应用
- Applications of Expanders
- III.24 §4
- 扩展图
- Expanders
- random walk
- transition matrix
- powers
- exponentiation
- exponent
- nothing
source_synopsis_en: ''
outline: []
parent: concept-expanders
parent_article: concept-expanders
content_status: deep-source-theory-card
translation_quality: curated
source_kind: application
source_sha256: 1d3948890f4f66bd88e4eef84fa34635ccfdf73ef5c25f5899a13c5700b7e162
source_character_count: 4214
content_path: en/combinatorics/section-concept-expanders-4-applications-of-expanders-a8dbd1e.md
relations:
- target: concept-expanders
  type: belongs_to
  label: belongs to
  note: Applications of Expanders is a source-section node nested under Expanders.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-operator-algebras-4-4-k-theory-2b5f379
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Applications of Expanders to K -Theory (IV.15 §4.4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
  evidence_en:
  - certain variants of the famous baum-connes conjecture [IV.15 §4.4]. And certain bipartite graphs called “lossless expanders”
    have been used to produce linear
- target: concept-probability-distributions
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Applications of Expanders to Probability Distributions (III.71); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
  evidence_en:
  - Suppose that this is the case, and let p be any probability distribution [III.71] on the vertices of G . Then we can write
    p as a linear combination
- target: application-information-transmission
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Applications of Expanders to Reliable Transmission of Information (VII.6); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
  evidence_en:
  - codes with efficient decodings. (See reliable transmission of information [VII.6] for a description of what this means.)
math_content_version: 0.5.0
source_catalog_id: section-concept-expanders-4-applications-of-expanders-a8dbd1e
definition_count: 3
theory_statement_count: 2
formula_count: 18
concept_marker_count: 7
expanded_reference_count: 3
formula_confidence:
  high: 14
  medium: 4
---

# Applications of Expanders

> 中文：**扩展图的应用**

## Overview

Within “Expanders,” this section develops applications and explains how the underlying ideas are used for “Applications of Expanders.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Combinatorics**
- Source location: **III.24 §4**
- Printed page: **198**
- PDF page: **221**
- Author: **Avi Wigderson**
- Parent article: **Expanders** / 扩展图

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Expanders**: Applications of Expanders is a source-section node nested under Expanders.
- **book cross-reference** → **K -Theory**: The source explicitly points from Applications of Expanders to K -Theory (1 aggregated occurrence).
- **book cross-reference** → **Probability Distributions**: The source explicitly points from Applications of Expanders to Probability Distributions (1 aggregated occurrence).
- **book cross-reference** → **Reliable Transmission of Information**: The source explicitly points from Applications of Expanders to Reliable Transmission of Information (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Applications of Expanders: complete mathematical theory card

> 中文: **Applications of Expanders**

## Source and coverage

- **Source location:** III.24 §4
- **Branch:** combinatorics
- **Definition statements:** 3
- **Theory statements:** 2
- **Formulae:** 18
- **Concept markers:** 7
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.221-222; confidence `medium`

The fact that expanders are highly connected means that such a network is highly “fault tolerant,” in the sense that one cannot cut off part of the network without destroying a large number of individual communication lines.

### D2. nothing

- **Chinese term:** nothing
- **Evidence:** PDF p.221-222; confidence `medium`

However, it can be shown that nothing is lost in accuracy: again, the probability that the estimate differs from the true mean by more than ϵ is at most e - ϵ 2 k.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.221-222; confidence `medium`

(See reliable transmission of information [VII.6] for a description of what this means.)


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.221 · `high`

$$
v_{i - 1}
$$

- **Source transcription:** `vi-1`
- **Context:** sen neighbor of vi-1. Random walks on graphs can be
- **Transcription note:** clean mathematical typography

### F2. probability · PDF p.221 · `high`

$$
v_{m} = v
$$

- **Source transcription:** `vm = v`
- **Context:** be before the probability that vm = v is approximately
- **Transcription note:** clean mathematical typography

### F3. probability · PDF p.221 · `high`

$$
v_{k} = v
$$

- **Source transcription:** `vk = v`
- **Context:** If we let pk(v) be the probability that vk = v, then
- **Transcription note:** clean mathematical typography

### F4. probability · PDF p.221 · `high`

$$
p_{k}(v)
$$

- **Source transcription:** `pk(v)`
- **Context:** If we let pk(v) be the probability that vk = v, then
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.221 · `high`

$$
p_{k + 1} = d^{- 1} Ap_{k}
$$

- **Source transcription:** `pk+1 = d-1Apk`
- **Context:** it is not hard to show that pk+1 = d-1Apk. In other
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.222 · `high`

$$
d^{- 1} \lambda _{i}
$$

- **Source transcription:** `d-1λi`
- **Context:** ui is an eigenvector of T with eigenvalue d-1λi. If T
- **Transcription note:** clean mathematical typography

### F7. probability · PDF p.222 · `high`

$$
(d^{- 1} \lambda _{i})^{k}
$$

- **Source transcription:** `(d-1λi)k`
- **Context:** is applied k times, then the new distribution will be what this means.) rapidly to zero, except that it equals 1 when i = 1. III.25
- **Transcription note:** clean mathematical typography

### F8. probability · PDF p.222 · `high`

$$
(d_{i}^{- 1} \lambda _{i})^{k}u_{i}. \text{if} \lambda (G)
$$

- **Source transcription:** `i(d-1λi)kui. If λ(G)`
- **Context:** is applied k times, then the new distribution will be what this means.) rapidly to zero, except that it equals 1 when i = 1. III.25
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.222 · `high`

$$
i = 1.
$$

- **Source transcription:** `i = 1.`
- **Context:** rapidly to zero, except that it equals 1 when i = 1.
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.222 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** set, f is a function from V to the interval [0, 1], and
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.222 · `medium`

$$
\times 2\times 2\times 2\times 2\times 2\times
$$

- **Source transcription:** `×2×2×2×2×2×`
- **Context:** equal to 2×2×2×2×2×2×2. Since repeated multipli-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F12. integral · PDF p.222 · `high`

$$
k^{-}1 \int^{k}
$$

- **Source transcription:** `k-1 k`
- **Context:** v1, v2,..., vk of points in V and calculate the average cations of this kind occur throughout mathematics, it i=1f (vi). If k is large and the viare chosen indeis useful to have a less cumbersome notation for them,
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.222 · `high`

$$
f (v_{i = 1 i})
$$

- **Source transcription:** `i=1f (vi)`
- **Context:** i=1f (vi). If k is large and the viare chosen inde-
- **Transcription note:** clean mathematical typography

### F14. probability · PDF p.222 · `high`

$$
.^{- ϵ 2 k}
$$

- **Source transcription:** `-ϵ2k.`
- **Context:** average: the probability that they differ by more than ϵ More generally, if a is any real number and m is any positive integer, then amstands for a × a × · · · × a, This idea is very simple, but actually implementing
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.222 · `medium`

$$
a \times a \times \cdot \cdot \cdot \times a,
$$

- **Source transcription:** `a × a × · · · × a,`
- **Context:** positive integer, then amstands for a × a × · · · × a,
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.222 · `medium`

$$
(|V|)
$$

- **Source transcription:** `(|V|)`
- **Context:** above procedure needed about log(|V|) bits of ran-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.222 · `high`

$$
(|V|) + k
$$

- **Source transcription:** `(|V|) + k`
- **Context:** making log(|V|) + k log(d) bits in all. Since V is very
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.222 · `high`

$$
-ϵ^{2}k
$$

- **Source transcription:** `-ϵ2k`
- **Context:** more than ϵ is at most e-ϵ2k. Thus, there are no costs
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.221-222 · `medium`

However, it can be shown that nothing is lost in accuracy: again, the probability that the estimate differs from the true mean by more than ϵ is at most e - ϵ 2 k.

### T2. Conjecture · PDF p.221-222 · `high`

For instance, they were used by Gromov to give counterexamples to certain variants of the famous baum-connes conjecture [IV.15 §4.4].


## Mathematical concept inventory

- **random walk — 随机 walk** · PDF p.221
- **transition matrix — 转变 matrix** · PDF p.221
- **powers — powers** · PDF p.222
- **exponentiation — 幂运算** · PDF p.222
- **expo- — expo** · PDF p.222
- **nent — nent** · PDF p.222
- **nothing — nothing** · PDF p.222

## Expanded source cross-references

### R1. Probability Distributions (III.71)

- **Chinese title:** 概率分布
- **Graph node:** `concept-probability-distributions`
- **Occurrences:** 1
- **Evidence PDF pages:** 222
> Suppose that this is the case, and let p be any probability distribution [III.71] on the vertices of G. Then we can write p as a linear combination

### R2. K -Theory (IV.15 §4.4)

- **Chinese title:** K -Theory
- **Graph node:** `section-field-operator-algebras-4-4-k-theory-2b5f379`
- **Occurrences:** 1
- **Evidence PDF pages:** 222
> certain variants of the famous baum-connes conjecture [IV.15 §4.4]. And certain bipartite graphs called “lossless expanders” have been used to produce linear

### R3. Reliable Transmission of Information (VII.6)

- **Chinese title:** 可靠信息传输
- **Graph node:** `application-information-transmission`
- **Occurrences:** 1
- **Evidence PDF pages:** 222
> codes with efficient decodings. (See reliable transmission of information [VII.6] for a description of what this means.)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
