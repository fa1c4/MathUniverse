---
id: section-method-experimental-math-2-5-solving-partial-differential-equations-e07e3f1
lang: en
name: Solving Partial Differential Equations
name_other: 求解偏微分方程
name_cn: 求解偏微分方程
name_en: Solving Partial Differential Equations
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: 'Within “Mathematics: An Experimental Science,” this section develops the topic''s definitions, questions, examples,
  and conceptual relationships for “Solving Partial Differential Equations.” It is indexed as part of Differential Equations
  & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.'
summary_cn: 本节围绕“求解偏微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及微分方程与动力系统知识体系中的位置。
summary_en: 'Within “Mathematics: An Experimental Science,” this section develops the topic''s definitions, questions, examples,
  and conceptual relationships for “Solving Partial Differential Equations.” It is indexed as part of Differential Equations
  & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects: []
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: VIII.5 §2.5
book_page: 993
book_page_end: 994
pdf_page: 1016
pdf_page_end: 1017
author: Herbert S. Wilf
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 求解偏微分方程
- Solving Partial Differential Equations
- VIII.5 §2.5
- 实验数学
- 'Mathematics: An Experimental Science'
source_synopsis_en: ''
outline: []
parent: section-method-experimental-math-2-some-of-the-tools-in-the-toolbox-15284af
parent_article: method-experimental-math
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 39b6cf3ddbae010d3d3ad5eca3811421dd0211cb4a35a1ee85991bb4d581016d
source_character_count: 1019
content_path: en/dynamics-pde/section-method-experimental-math-2-5-solving-partial-differential-equations-e07e3f1.md
relations:
- target: section-method-experimental-math-2-some-of-the-tools-in-the-toolbox-15284af
  type: belongs_to
  label: belongs to
  note: Solving Partial Differential Equations is a source-section node nested under Some of the Tools in the Toolbox.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-concept-waves-solitons-2-1-some-model-equations-12c6156
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Solving Partial Differential Equations to Some Model Equations (III.49 §2.1); 1
    occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 1017
  count: 1
  evidence_en:
  - PDE, so in principle the method of characteristics [III.49 §2.1] gives the solution. As those who have tried that method
    know, it can be fraught with technical
math_content_version: 0.5.0
source_catalog_id: section-method-experimental-math-2-5-solving-partial-differential-equations-e07e3f1
definition_count: 0
theory_statement_count: 1
formula_count: 5
concept_marker_count: 0
expanded_reference_count: 1
formula_confidence:
  high: 5
---

# Solving Partial Differential Equations

> 中文：**求解偏微分方程**

## Overview

Within “Mathematics: An Experimental Science,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Solving Partial Differential Equations.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **VIII.5 §2.5**
- Printed page: **993**
- PDF page: **1016**
- Author: **Herbert S. Wilf**
- Parent article: **Mathematics as an Experimental Science** / 实验数学

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **Some of the Tools in the Toolbox**: Solving Partial Differential Equations is a source-section node nested under Some of the Tools in the Toolbox.
- **book cross-reference** → **Some Model Equations**: The source explicitly points from Solving Partial Differential Equations to Some Model Equations (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Solving Partial Differential Equations: complete mathematical theory card

> 中文: **Solving Partial Differential Equations**

## Source and coverage

- **Source location:** VIII.5 §2.5
- **Branch:** dynamics-pde
- **Definition statements:** 0
- **Theory statements:** 1
- **Formulae:** 5
- **Concept markers:** 0
- **Explicit references:** 1

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.1017 · `high`

$$
(1 -=\alpha x y(\beta - +\alpha ^{\\text{prime}} \beta y)_{\\text{prime}}y)\partial u(x, y)\partial u(x, y)\partial x
$$

- **Source transcription:** `(1 -=αx y(β - +α′ βy)′y)∂u(x, y)∂u(x, y)∂x`
- **Context:** available for solving PDEs. I used the Maple command pdsolve to handle the equation + (γ + (β′+ γ′)y)u(x, y) ∂y
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.1017 · `high`

$$
\partial y + (\gamma + (\beta ^{\\text{prime}}+ \gamma ^{\\text{prime}})y)u(x, y)
$$

- **Source transcription:** `∂y+ (γ + (β′+ γ′)y)u(x, y)`
- **Context:** ∂x = y(β + β′y)∂u(x, y) with u(0, y) = 1. pdsolve found that (1 -αx)-γ/α
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.1017 · `high`

$$
u(0, y) = 1.
$$

- **Source transcription:** `u(0, y) = 1.`
- **Context:** with u(0, y) = 1. pdsolve found that
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.1017 · `high`

$$
(1 -\alpha x)^{- \gamma /\alpha}
$$

- **Source transcription:** `(1 -αx)-γ/α`
- **Context:** ∂y with u(0, y) = 1. pdsolve found that u(x, y)= (1 + (β′/β)y(1 -(1 -αx)-β/α))1+γ′/β′
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.1017 · `high`

$$
u(x, y)=(1 + (\beta ^{\\text{prime}}/\beta )y(1 -(1 -\alpha x)^{- \beta /\alpha} ))^{1 + \gamma \\text{prime} /\beta \\text{prime} }
$$

- **Source transcription:** `u(x, y)=(1 + (β′/β)y(1 -(1 -αx)-β/α))1+γ′/β′`
- **Context:** with u(0, y) = 1. pdsolve found that (1 -αx)-γ/α is the solution, and that enabled me to find explicit formulas for certain combinatorial quantities, with much
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.1016-1017 · `medium`

It was a first-order linear PDE, so in principle the method of characteristics [III.49 §2.1] gives the solution.


## Mathematical concept inventory

No distinct italic definition marker was detected.

## Expanded source cross-references

### R1. Some Model Equations (III.49 §2.1)

- **Chinese title:** Some Model Equations
- **Graph node:** `section-concept-waves-solitons-2-1-some-model-equations-12c6156`
- **Occurrences:** 1
- **Evidence PDF pages:** 1017
> PDE, so in principle the method of characteristics [III.49 §2.1] gives the solution. As those who have tried that method know, it can be fraught with technical


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
