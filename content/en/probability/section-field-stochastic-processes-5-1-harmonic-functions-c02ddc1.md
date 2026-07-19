---
id: section-field-stochastic-processes-5-1-harmonic-functions-c02ddc1
lang: en
name: Harmonic Functions
name_other: 调和函数
name_cn: 调和函数
name_en: Harmonic Functions
kind: section
kind_label: Source section
branch: probability
branch_name: Probability & Statistics
summary: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Harmonic Functions.” It is indexed as part of Probability & Statistics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“调和函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Harmonic Functions.” It is indexed as part of Probability & Statistics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- harmonic
- last
- Dirichlet problem
- stopping
- time
- strong Markov property
key_ideas: []
questions:
- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?
section: IV.24 §5.1
book_page: 652
book_page_end: 654
pdf_page: 675
pdf_page_end: 677
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#60a5fa'
keywords:
- 调和函数
- Harmonic Functions
- IV.24 §5.1
- 随机过程
- Stochastic Processes
- harmonic
- last
- Dirichlet problem
- stopping
- time
- strong Markov property
source_synopsis_en: ''
outline: []
parent: section-field-stochastic-processes-5-brownian-motion-and-analysis-7d7b3fc
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 11a6a06e26c50319cf740f0f6c3ac8a1cf8ff0094a0966a04f092ede234bdd24
source_character_count: 4977
content_path: en/probability/section-field-stochastic-processes-5-1-harmonic-functions-c02ddc1.md
relations:
- target: section-field-stochastic-processes-5-brownian-motion-and-analysis-7d7b3fc
  type: belongs_to
  label: belongs to
  note: Harmonic Functions is a source-section node nested under Brownian Motion and Analysis.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-5-1-harmonic-functions-c02ddc1
definition_count: 3
theory_statement_count: 2
formula_count: 4
concept_marker_count: 7
expanded_reference_count: 0
formula_confidence:
  high: 4
---

# Harmonic Functions

> 中文：**调和函数**

## Overview

Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Harmonic Functions.” It is indexed as part of Probability & Statistics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Probability & Statistics**
- Source location: **IV.24 §5.1**
- Printed page: **652**
- PDF page: **675**
- Author: **Jean-François Le Gall**
- Parent article: **Stochastic Processes** / 随机过程

## Guiding questions

- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?

## Direct connections

- **belongs to** → **Brownian Motion and Analysis**: Harmonic Functions is a source-section node nested under Brownian Motion and Analysis.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Harmonic Functions: complete mathematical theory card

> 中文: **Harmonic Functions**

## Source and coverage

- **Source location:** IV.24 §5.1
- **Branch:** probability
- **Definition statements:** 3
- **Theory statements:** 2
- **Formulae:** 4
- **Concept markers:** 7
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. harmonic

- **Chinese term:** harmonic
- **Evidence:** PDF p.675-677; confidence `high`

A continuous function h defined on an open subset U of R d is called harmonic if the average value of h over any closed ball contained in U, or equivalently the average value over the boundary of any such ball, is equal to its value at the center of the ball.

### D2. harmonic

- **Chinese term:** harmonic
- **Evidence:** PDF p.675-677; confidence `medium`

A basic result of analysis is that h is harmonic if and only if it is twice continuously differentiable and Δ h = 0.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.675-677; confidence `medium`

Informally, this means that T does not depend on what the Brownian motion does after T.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.675 · `high`

$$
\Delta h = 0.
$$

- **Source transcription:** `Δh = 0.`
- **Context:** if it is twice continuously differentiable and Δh = 0.
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.676 · `high`

$$
h(B_{t})
$$

- **Source transcription:** `h(Bt)`
- **Context:** gale. It follows from this that h(Bt) is a martingale if
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.676 · `high`

$$
B_{t}-B_{T}
$$

- **Source transcription:** `Bt-BT`
- **Context:** T < t, the value of Bt-BT is independent of Bs for s ⩽T.
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.676 · `high`

$$
s \le T.
$$

- **Source transcription:** `s ⩽T.`
- **Context:** T < t, the value of Bt-BT is independent of Bs for s ⩽T.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.675-677 · `medium`

Recall that the Markov property of a Brownian motion states that, given a fixed time T and another time t with T < t, the value of B t - B T is independent of B s for s ⩽ T.

### T2. Theory statement · PDF p.675-677 · `medium`

It may seem that we are applying this principle in the argument above, taking T to be the first time that the Brownian motion reaches the boundary of the ball.


## Mathematical concept inventory

- **harmonic — harmonic** · PDF p.675
- **last — last** · PDF p.676
- **Dirichlet prob- — Dirichlet prob** · PDF p.676
- **lem — lem** · PDF p.676
- **stopping — stopping** · PDF p.676
- **time — time** · PDF p.676
- **strong Markov property — strong Markov 性质** · PDF p.676

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
