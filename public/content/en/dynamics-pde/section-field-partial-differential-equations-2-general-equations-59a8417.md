---
id: section-field-partial-differential-equations-2-general-equations-59a8417
lang: en
name: General Equations
name_other: 一般方程
name_cn: 一般方程
name_en: General Equations
kind: section
kind_label: Source section
branch: dynamics-pde
branch_name: Differential Equations & Dynamics
summary: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “General Equations.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“一般方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“偏微分方程”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “General Equations.” It is indexed as part of Differential Equations & Dynamics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- degree
- semilinear
- quasilinear equations
- fully nonlinear equations
- Monge-Ampère equation
- Hessian matrix
key_ideas: []
questions:
- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?
section: IV.12 §2
book_page: 461
book_page_end: 462
pdf_page: 484
pdf_page_end: 485
author: Sergiu Klainerman
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb923c'
keywords:
- 一般方程
- General Equations
- IV.12 §2
- 偏微分方程
- Partial Differential Equations
- degree
- semilinear
- quasilinear equations
- fully nonlinear equations
- Monge-Ampère equation
- Hessian matrix
source_synopsis_en: ''
outline: []
parent: field-partial-differential-equations
parent_article: field-partial-differential-equations
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0fc0d24213ba808ed5f747a6a3815164a58e8b0c7c8b796fbf51e4cc86304e87
source_character_count: 3983
content_path: en/dynamics-pde/section-field-partial-differential-equations-2-general-equations-59a8417.md
relations:
- target: field-partial-differential-equations
  type: belongs_to
  label: belongs to
  note: General Equations is a source-section node nested under Partial Differential Equations.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-calabi-yau
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from General Equations to Calabi-Yau Manifolds (III.6); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 485
  count: 1
  evidence_en:
  - to the complex geometry of calabi-yau manifolds [III.6]. Fully nonlinear equations are among the most difficult and least
    well-understood of all PDEs.
- target: section-field-dynamics-1-2-continuous-dynamical-systems-51d20cf
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from General Equations to Continuous Dynamical Systems (IV.14 §1.2); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 485
  count: 1
  evidence_en:
  - even first-order) system of equations by increasing the number of unknowns. See the discussion in dynamics [IV.14 §1.2].
    IV.
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from General Equations to Differentiation (I.3 §5.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 485
  count: 1
  evidence_en:
  - 'where u : R n → R is the unknown function, D u is the gradient [I.3 §5.3] of u , D 2 u = (∂ i ∂ j u) 1 ⩽ i,j ⩽ n is the
    Hessian matrix of u , and F : R n × R × R n → R is a'
math_content_version: 0.5.0
source_catalog_id: section-field-partial-differential-equations-2-general-equations-59a8417
definition_count: 2
theory_statement_count: 0
formula_count: 7
concept_marker_count: 6
expanded_reference_count: 3
formula_confidence:
  high: 7
---

# General Equations

> 中文：**一般方程**

## Overview

Within “Partial Differential Equations,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “General Equations.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Differential Equations & Dynamics**
- Source location: **IV.12 §2**
- Printed page: **461**
- PDF page: **484**
- Author: **Sergiu Klainerman**
- Parent article: **Partial Differential Equations** / 偏微分方程

## Guiding questions

- Do solutions exist and are they unique?
- Is long-term behavior stable?
- When do singularities or chaos appear?

## Direct connections

- **belongs to** → **Partial Differential Equations**: General Equations is a source-section node nested under Partial Differential Equations.
- **book cross-reference** → **Calabi–Yau Manifolds**: The source explicitly points from General Equations to Calabi–Yau Manifolds (1 aggregated occurrence).
- **book cross-reference** → **Continuous Dynamical Systems**: The source explicitly points from General Equations to Continuous Dynamical Systems (1 aggregated occurrence).
- **book cross-reference** → **Differentiation**: The source explicitly points from General Equations to Differentiation (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# General Equations: complete mathematical theory card

> 中文: **General Equations**

## Source and coverage

- **Source location:** IV.12 §2
- **Branch:** dynamics-pde
- **Definition statements:** 2
- **Theory statements:** 0
- **Formulae:** 7
- **Concept markers:** 6
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.484-485; confidence `medium`

The simplest distinction, which we have already made, is between scalar equations, such as (1)-(5), which consist of only one equation and one unknown, and systems of equations, such as (12) and (13).

### D2. degree

- **Chinese term:** degree
- **Evidence:** PDF p.484-485; confidence `high`

Another simple but important concept is that of the order of a PDE, which is defined to be the highest derivative that appears in the equation; this concept is analogous to that of the degree of a polynomial.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.485 · `high`

$$
F_{11} (\partial _{1}u, \partial _{2}u)\partial ^{2}
$$

- **Source transcription:** `F11(∂1u, ∂2u)∂2`
- **Context:** product rule to expand the equation, then it takes the quasilinear form 1u + F12(∂1u, ∂2u)∂1∂2u + F22(∂1u, ∂2u)∂2
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.485 · `high`

$$
u_{1} + F_{12} (\partial _{1}u, \partial + F\frac{2}{22}u)\partial (\partial _{1 1}u, \partial \partial _{2}u_{2}u)\partial _{2}
$$

- **Source transcription:** `1u + F12(∂1u, ∂+ F222u)∂(∂11u, ∂∂2u2u)∂2`
- **Context:** quasilinear form F11(∂1u, ∂2u)∂2 2u = 0 for some explicit algebraic functions F11, F12, F22 of the
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.485 · `high`

$$
u_{2} = 0
$$

- **Source transcription:** `2u = 0`
- **Context:** 1u + F12(∂1u, ∂2u)∂1∂2u + F22(∂1u, ∂2u)∂2 for some explicit algebraic functions F11, F12, F22 of the lower-order derivatives of u. While quasilinear equa-
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.485 · `high`

$$
(D^{2}u) = F(x, u, Du),
$$

- **Source transcription:** `(D2u) = F(x, u, Du),`
- **Context:** no linearity properties whatsoever. A typical example is the Monge-Ampère equation where u : Rn→R is the unknown function, Du is the gradient [I.3 §5.3] of u, D2u = (∂i∂ju)1⩽i,j⩽n is the
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.485 · `high`

$$
u :\mathbb{R}^{n} \to \mathbb{R}
$$

- **Source transcription:** `u : Rn→R`
- **Context:** where u : Rn→R is the unknown function, Du is the
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.485 · `high`

$$
u, D^{2}u = (\partial _{i}\partial _{j}u)_{1 \le i,j \le n}
$$

- **Source transcription:** `u, D2u = (∂i∂ju)1⩽i,j⩽n`
- **Context:** det(D2u) = F(x, u, Du), where u : Rn→R is the unknown function, Du is the Hessian matrix of u, and F : Rn× R × Rn→R is a given function. This equation arises in many geometric
- **Transcription note:** clean mathematical typography

### F7. matrix · PDF p.485 · `high`

$$
F :\mathbb{R}^{n} \times \mathbb{R} \times \mathbb{R}^{n} \to \mathbb{R}
$$

- **Source transcription:** `F : Rn× R × Rn→R`
- **Context:** Hessian matrix of u, and F : Rn× R × Rn→R is a
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **degree — degree** · PDF p.485
- **semilinear — semilinear** · PDF p.485
- **quasilinear equations — quasilinear 方程** · PDF p.485
- **fully nonlinear equations — 完全非线性方程** · PDF p.485
- **Monge-Ampère equation — Monge-Ampère 方程** · PDF p.485
- **Hessian matrix — Hessian matrix** · PDF p.485

## Expanded source cross-references

### R1. Differentiation (I.3 §5.3)

- **Chinese title:** Differentiation
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **Occurrences:** 1
- **Evidence PDF pages:** 485
> where u : R n → R is the unknown function, D u is the gradient [I.3 §5.3] of u, D 2 u = (∂ i ∂ j u) 1 ⩽ i,j ⩽ n is the Hessian matrix of u, and F : R n × R × R n → R is a

### R2. Calabi-Yau Manifolds (III.6)

- **Chinese title:** 卡拉比-丘流形
- **Graph node:** `concept-calabi-yau`
- **Occurrences:** 1
- **Evidence PDF pages:** 485
> to the complex geometry of calabi-yau manifolds [III.6]. Fully nonlinear equations are among the most difficult and least well-understood of all PDEs.

### R3. Continuous Dynamical Systems (IV.14 §1.2)

- **Chinese title:** Continuous Dynamical Systems
- **Graph node:** `section-field-dynamics-1-2-continuous-dynamical-systems-51d20cf`
- **Occurrences:** 1
- **Evidence PDF pages:** 485
> even first-order) system of equations by increasing the number of unknowns. See the discussion in dynamics [IV.14 §1.2]. IV.


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
