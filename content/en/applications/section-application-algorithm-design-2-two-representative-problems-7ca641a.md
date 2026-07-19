---
id: section-application-algorithm-design-2-two-representative-problems-7ca641a
lang: en
name: Two Representative Problems
name_other: 两个代表性问题
name_cn: 两个代表性问题
name_en: Two Representative Problems
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “The Mathematics of Algorithm Design,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Two Representative Problems.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“两个代表性问题”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Algorithm Design,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Two Representative Problems.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- traveling salesman problem
- minimum spanning tree
- problem
- brute-force search
- polynomial time
- some
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.5 §2
book_page: 872
book_page_end: 873
pdf_page: 895
pdf_page_end: 896
author: Jon Kleinberg
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 两个代表性问题
- Two Representative Problems
- VII.5 §2
- 算法设计的数学
- The Mathematics of Algorithm Design
- traveling salesman problem
- minimum spanning tree
- problem
- brute-force search
- polynomial time
- some
source_synopsis_en: ''
outline: []
parent: application-algorithm-design
parent_article: application-algorithm-design
content_status: deep-source-theory-card
translation_quality: curated
source_kind: problem
source_sha256: 34a23f9b4407e33c9154bc0bcd516fefe37b677f7892576a6ec8b6c051a7a99d
source_character_count: 7035
content_path: en/applications/section-application-algorithm-design-2-two-representative-problems-7ca641a.md
relations:
- target: application-algorithm-design
  type: belongs_to
  label: belongs to
  note: Two Representative Problems is a source-section node nested under Mathematics of Algorithm Design.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-algorithm-design-2-two-representative-problems-7ca641a
definition_count: 1
theory_statement_count: 1
formula_count: 3
concept_marker_count: 7
expanded_reference_count: 0
formula_confidence:
  medium: 1
  high: 2
---

# Two Representative Problems

> 中文：**两个代表性问题**

## Overview

Within “The Mathematics of Algorithm Design,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Two Representative Problems.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.5 §2**
- Printed page: **872**
- PDF page: **895**
- Author: **Jon Kleinberg**
- Parent article: **Mathematics of Algorithm Design** / 算法设计的数学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematics of Algorithm Design**: Two Representative Problems is a source-section node nested under Mathematics of Algorithm Design.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Two Representative Problems: complete mathematical theory card

> 中文: **Two Representative Problems**

## Source and coverage

- **Source location:** VII.5 §2
- **Branch:** applications
- **Definition statements:** 1
- **Theory statements:** 1
- **Formulae:** 3
- **Concept markers:** 7
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. problem

- **Chinese term:** 问题
- **Evidence:** PDF p.895-896; confidence `high`

The first in this pair is the traveling salesman problem (TSP), which is defined as follows.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.896 · `medium`

$$
(n -1)(n -2)
$$

- **Source transcription:** `(n -1)(n -2)`
- **Context:** defines a tour, so we need to consider (n -1)(n -2)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. definition · PDF p.896 · `high`

$$
(n -3) \cdot \cdot \cdot (3)(2)(1) = (n -1)
$$

- **Source transcription:** `(n -3) · · · (3)(2)(1) = (n -1)`
- **Context:** defines a tour, so we need to consider (n -1)(n -2) described algorithms in words, and made claims about their performance that could be stated and proved as for n = 30 cities, this is an astronomically large quan-
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.896 · `high`

$$
(2n)^{2} = 4n^{2}
$$

- **Source transcription:** `(2n)2= 4n2`
- **Context:** size n, then it requires at most (2n)2= 4n2steps on
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.895-896 · `high`

In other words, one can prove a theorem that says, essentially, “On every input, the algorithm just described produces an optimal solution.” The payoff from this theorem is that we now have a way to compute an optimal road network by an algorithm that is much, much more efficient than brute-force search: it simply needs to sort the pairs of cities by their distances, and then make a single pass through this sorted list to decide which roads to build.


## Mathematical concept inventory

- **traveling salesman prob- — traveling salesman prob** · PDF p.895
- **lem — lem** · PDF p.895
- **minimum spanning tree — minimum spanning tree** · PDF p.895
- **problem — 问题** · PDF p.895
- **brute-force search — brute-force 搜索** · PDF p.896
- **polynomial time — 多项式 time** · PDF p.896
- **some — 若干** · PDF p.896

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
