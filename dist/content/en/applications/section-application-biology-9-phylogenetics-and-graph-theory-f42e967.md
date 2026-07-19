---
id: section-application-biology-9-phylogenetics-and-graph-theory-f42e967
lang: en
name: Phylogenetics and Graph Theory
name_other: 系统发育学与图论
name_cn: 系统发育学与图论
name_en: Phylogenetics and Graph Theory
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematical Biology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Phylogenetics and Graph Theory.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“系统发育学与图论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学生物学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematical Biology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Phylogenetics and Graph Theory.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- tree
- root
- rooted
- leaves
- rooted phylogenetic
- -tree
- character
- convex
- compatible
- perfect phylogeny problem
- Screening for
- 'Cancer: Theory, Analysis and Design'
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.2 §9
book_page: 846
book_page_end: 847
pdf_page: 869
pdf_page_end: 870
author: Michael C. Reed
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 系统发育学与图论
- Phylogenetics and Graph Theory
- VII.2 §9
- 数学生物学
- Mathematical Biology
- tree
- root
- rooted
- leaves
- rooted phylogenetic
- -tree
- character
- convex
- compatible
- perfect phylogeny problem
- Screening for
- 'Cancer: Theory, Analysis and Design'
source_synopsis_en: ''
outline: []
parent: application-biology
parent_article: application-biology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4bf3e7469dc004f3cdc8743dac27aa9d88fb853a4392ebdf3c84c201ab4e4576
source_character_count: 5315
content_path: en/applications/section-application-biology-9-phylogenetics-and-graph-theory-f42e967.md
relations:
- target: application-biology
  type: belongs_to
  label: belongs to
  note: Phylogenetics and Graph Theory is a source-section node nested under Mathematical Biology.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-graphs
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Phylogenetics and Graph Theory to Graphs (III.34); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 869
  count: 1
  evidence_en:
  - natural when thinking about such questions to draw directed graphs [III.34] in which the vertices, V , are species (past
    or present) and an edge from species ν 1
math_content_version: 0.5.0
source_catalog_id: section-application-biology-9-phylogenetics-and-graph-theory-f42e967
definition_count: 8
theory_statement_count: 0
formula_count: 4
concept_marker_count: 12
expanded_reference_count: 1
formula_confidence:
  high: 4
---

# Phylogenetics and Graph Theory

> 中文：**系统发育学与图论**

## Overview

Within “Mathematical Biology,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Phylogenetics and Graph Theory.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.2 §9**
- Printed page: **846**
- PDF page: **869**
- Author: **Michael C. Reed**
- Parent article: **Mathematical Biology** / 数学生物学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematical Biology**: Phylogenetics and Graph Theory is a source-section node nested under Mathematical Biology.
- **book cross-reference** → **Graphs**: The source explicitly points from Phylogenetics and Graph Theory to Graphs (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Phylogenetics and Graph Theory: complete mathematical theory card

> 中文: **Phylogenetics and Graph Theory**

## Source and coverage

- **Source location:** VII.2 §9
- **Branch:** applications
- **Definition statements:** 8
- **Theory statements:** 0
- **Formulae:** 4
- **Concept markers:** 12
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. tree

- **Chinese term:** tree
- **Evidence:** PDF p.869-870; confidence `high`

A connected graph with no cycles is called a tree.

### D2. rooted

- **Chinese term:** rooted
- **Evidence:** PDF p.869-870; confidence `high`

If we distinguish a particular vertex, ρ, and call it the root, then the tree is called rooted.

### D3. leaves

- **Chinese term:** leaves
- **Evidence:** PDF p.869-870; confidence `medium`

The vertices of the tree that have degree one (i.e., have only one attached edge) are called leaves.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.869-870; confidence `medium`

We say that ν 1 ⩽ ν 2 if the path from ρ to ν 2 contains ν 1 (see figure 2).

### D5. rooted phylogenetic

- **Chinese term:** rooted phylogenetic
- **Evidence:** PDF p.869-870; confidence `high`

Such a tree is called a rooted phylogenetic X -tree.

### D6. character

- **Chinese term:** character
- **Evidence:** PDF p.869-870; confidence `high`

A character is called convex if f can be extended to a function f ¯ from V to C in such a way that for every c ∈ C, the subset f ¯ - 1 (c) of V is a connected subgraph of the tree.

### D7. compatible

- **Chinese term:** 相容
- **Evidence:** PDF p.869-870; confidence `high`

A collection of characters is called compatible if there exists a phylogenetic tree on which they are all convex.

### D8. perfect phylogeny problem

- **Chinese term:** perfect phylogeny 问题
- **Evidence:** PDF p.869-870; confidence `high`

Determining when this is the case and finding an algorithm for constructing such a tree (or a minimal such tree) is called the perfect phylogeny problem.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.869 · `high`

$$
(c)^{- 1}
$$

- **Source transcription:** `-1(c)`
- **Context:** subset f¯-1(c) of V is a connected subgraph of the tree.
- **Transcription note:** clean mathematical typography

### F2. inequality · PDF p.869 · `high`

$$
\nu _{1} \le \nu _{2}
$$

- **Source transcription:** `ν1 ⩽ν2`
- **Context:** tex ν. We say that ν1 ⩽ν2 if the path from ρ to ν2
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.870 · `high`

$$
x, y \in X
$$

- **Source transcription:** `x, y ∈X`
- **Context:** VII.2. Mathematical Biology on the discussion with the surgical team with immedilike an algorithm to construct the tree and the weights.
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.870 · `high`

$$
\delta (x, y) = d_{w} (x, y)
$$

- **Source transcription:** `δ(x, y) = dw(x, y)`
- **Context:** VII.2. Mathematical Biology on the discussion with the surgical team with immedilike an algorithm to construct the tree and the weights.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **tree — tree** · PDF p.869
- **root — 根** · PDF p.869
- **rooted — rooted** · PDF p.869
- **leaves — leaves** · PDF p.869
- **rooted phylogenetic — rooted phylogenetic** · PDF p.869
- **-tree — tree** · PDF p.869
- **character — character** · PDF p.869
- **convex — convex** · PDF p.869
- **compatible — 相容** · PDF p.869
- **perfect phylogeny problem — perfect phylogeny 问题** · PDF p.869
- **Screening for — Screening** · PDF p.870
- **Cancer: Theory, Analysis and Design — Cancer：理论，分析与设计** · PDF p.870

## Expanded source cross-references

### R1. Graphs (III.34)

- **Chinese title:** 图
- **Graph node:** `concept-graphs`
- **Occurrences:** 1
- **Evidence PDF pages:** 869
> natural when thinking about such questions to draw directed graphs [III.34] in which the vertices, V, are species (past or present) and an edge from species ν 1


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
