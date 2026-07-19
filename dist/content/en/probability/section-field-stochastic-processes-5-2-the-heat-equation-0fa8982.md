---
id: section-field-stochastic-processes-5-2-the-heat-equation-0fa8982
lang: en
name: The Heat Equation
name_other: 热方程
name_cn: 热方程
name_en: The Heat Equation
kind: section
kind_label: Source section
branch: probability
branch_name: Probability & Statistics
summary: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Heat Equation.” It is indexed as part of Probability & Statistics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“热方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Heat Equation.” It is indexed as part of Probability & Statistics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- the expected value of f(B t
key_ideas: []
questions:
- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?
section: IV.24 §5.2
book_page: 654
book_page_end: 654
pdf_page: 677
pdf_page_end: 677
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#60a5fa'
keywords:
- 热方程
- The Heat Equation
- IV.24 §5.2
- 随机过程
- Stochastic Processes
- the expected value of f(B t
source_synopsis_en: ''
outline: []
parent: section-field-stochastic-processes-5-brownian-motion-and-analysis-7d7b3fc
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 6e0402b101ea24aa1a51b18d46798cf98959e0f90543a341101e3528c2be42f6
source_character_count: 2343
content_path: en/probability/section-field-stochastic-processes-5-2-the-heat-equation-0fa8982.md
relations:
- target: section-field-stochastic-processes-5-brownian-motion-and-analysis-7d7b3fc
  type: belongs_to
  label: belongs to
  note: The Heat Equation is a source-section node nested under Brownian Motion and Analysis.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-heat-equation
  type: explains
  label: explains
  note: The source section The Heat Equation directly explains or develops the knowledge node Heat Equation.
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: concept-heat-equation
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Heat Equation to The Heat Equation (III.36); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 677
  count: 1
  evidence_en:
  - perature distribution at time 0, then the heat equation [III.36] models what happens to the temperature at subsequent
    times. To find a solution to this equation
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-5-2-the-heat-equation-0fa8982
definition_count: 3
theory_statement_count: 3
formula_count: 8
concept_marker_count: 1
expanded_reference_count: 1
formula_confidence:
  high: 8
---

# The Heat Equation

> 中文：**热方程**

## Overview

Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Heat Equation.” It is indexed as part of Probability & Statistics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Probability & Statistics**
- Source location: **IV.24 §5.2**
- Printed page: **654**
- PDF page: **677**
- Author: **Jean-François Le Gall**
- Parent article: **Stochastic Processes** / 随机过程

## Guiding questions

- How likely is an event?
- How should averages and fluctuations be described?
- What inferences are supported by the data?

## Direct connections

- **belongs to** → **Brownian Motion and Analysis**: The Heat Equation is a source-section node nested under Brownian Motion and Analysis.
- **explains** → **Heat Equation**: The source section The Heat Equation directly explains or develops the knowledge node Heat Equation.
- **book cross-reference** → **Heat Equation**: The source explicitly points from The Heat Equation to Heat Equation (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Heat Equation: complete mathematical theory card

> 中文: **The Heat Equation**

## Source and coverage

- **Source location:** IV.24 §5.2
- **Branch:** probability
- **Definition statements:** 3
- **Theory statements:** 3
- **Formulae:** 8
- **Concept markers:** 1
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.677; confidence `high`

To find a solution to this equation with initial value f means to find a continuous function u(t, x), defined for every t ⩾ 0 and x ∈ R d, that solves the partial differential equation ∂u ∂t = 1 2 Δ u whenever t > 0, and that satisfies the condition u(0, x) = f(x) for every x.

### D2. the expected value of f(B t

- **Chinese term:** f(B t的expected 值
- **Evidence:** PDF p.677; confidence `high`

(The factor 1 2 in this equation is not important but it makes the probabilistic interpretation easier to express.) The heat equation also has a simple solution in terms of Brownian motion: u(t, x) is defined to be the expected value of f(B t) when B t is a Brownian motion that starts at x.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.677; confidence `medium`

This means that we specify an initial value f(x) for the temperature of each point x ∈ U and stipulate that the temperature at the boundary is kept at 0.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.677 · `high`

$$
x \in \mathbb{R}^{d}
$$

- **Source transcription:** `x ∈Rd`
- **Context:** u(t, x), defined for every t ⩾0 and x ∈Rd, that solves
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.677 · `high`

$$
\partial u\partial t= 1
$$

- **Source transcription:** `∂u∂t= 1`
- **Context:** u(t, x), defined for every t ⩾0 and x ∈Rd, that solves the partial differential equation 2Δu whenever t
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.677 · `high`

$$
u(0, x) = f(x)
$$

- **Source transcription:** `u(0, x) = f(x)`
- **Context:** > 0, and that satisfies the condition 2in this equation is not important but it makes the probabilistic
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.677 · `high`

$$
f(B_{t})
$$

- **Source transcription:** `f(Bt)`
- **Context:** expected value of f(Bt) when Bt is a Brownian motion
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.677 · `high`

$$
x \in U, u(t, x) = 0
$$

- **Source transcription:** `x ∈U, u(t, x) = 0`
- **Context:** late that the temperature at the boundary is kept at 0. In other words, we want to find a function u(t, x) for every time t ⩾0 and every x in the boundary of U, and u satisfies the heat equation inside U. In
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.677 · `high`

$$
(B_{t})
$$

- **Source transcription:** `(Bt)`
- **Context:** Brownian motion (Bt) starting at x. Let gt = f(Bt) if
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.677 · `high`

$$
g_{t} = f(B_{t})
$$

- **Source transcription:** `gt = f(Bt)`
- **Context:** Brownian motion (Bt) starting at x. Let gt = f(Bt) if
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.677 · `high`

$$
g_{t} = 0
$$

- **Source transcription:** `gt = 0`
- **Context:** it has not left U at any time before t, and let gt = 0
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.677 · `medium`

The preceding probabilistic representation is quite easy to derive since one can write down an explicit formula for the expectation of f(B t) in terms of the Gaussian density function.

### T2. Formula / identity · PDF p.677 · `medium`

Given this formula, all we have to do is differentiate it and check that the equation is satisfied.

### T3. Formula / identity · PDF p.677 · `medium`

However, the connection between Brownian motion and the heat equation is much deeper, and in many other cases there is a probabilistic representation for a solution but no explicit formula.


## Mathematical concept inventory

- **the expected value of f(B t — f(B t的expected 值** · PDF p.677

## Expanded source cross-references

### R1. The Heat Equation (III.36)

- **Chinese title:** 热方程
- **Graph node:** `concept-heat-equation`
- **Occurrences:** 1
- **Evidence PDF pages:** 677
> perature distribution at time 0, then the heat equation [III.36] models what happens to the temperature at subsequent times. To find a solution to this equation


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
