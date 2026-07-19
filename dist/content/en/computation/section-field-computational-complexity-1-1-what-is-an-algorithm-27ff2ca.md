---
id: section-field-computational-complexity-1-1-what-is-an-algorithm-27ff2ca
lang: en
name: What Is an Algorithm?
name_other: 什么是算法？
name_cn: 什么是算法？
name_en: What Is an Algorithm?
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “What Is an Algorithm?.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“什么是算法？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive
  procedures for “What Is an Algorithm?.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- correctness
- simple steps
- fixed size
- local changes
- computation
- algorithm
- Turing
- machine
- before
- not
- input
- efficiently
- search
- problems
- decision problems
- is a valid solution of problem instance
- solves the search problem
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §1.1
book_page: 575
book_page_end: 577
pdf_page: 598
pdf_page_end: 600
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 什么是算法？
- What Is an Algorithm?
- IV.20 §1.1
- 计算复杂性
- Computational Complexity
- correctness
- simple steps
- fixed size
- local changes
- computation
- algorithm
- Turing
- machine
- before
- not
- input
- efficiently
- search
- problems
- decision problems
- is a valid solution of problem instance
- solves the search problem
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-1-algorithms-and-computation-d53e029
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 7a90972eaa2ec83182096bb940bb9cedaf51cbd00a3b052cc21665eea5413ec4
source_character_count: 8203
content_path: en/computation/section-field-computational-complexity-1-1-what-is-an-algorithm-27ff2ca.md
relations:
- target: section-field-computational-complexity-1-algorithms-and-computation-d53e029
  type: belongs_to
  label: belongs to
  note: What Is an Algorithm? is a source-section node nested under Algorithms and Computation.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-dynamics
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from What Is an Algorithm? to Dynamics (IV.14); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 599
  count: 1
  evidence_en:
  - plex modification of the environment if they are iterated many times. (See dynamics [IV.14] for further discussion of
    this phenomenon.)
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-1-1-what-is-an-algorithm-27ff2ca
definition_count: 5
theory_statement_count: 0
formula_count: 2
concept_marker_count: 18
expanded_reference_count: 1
formula_confidence:
  high: 2
---

# What Is an Algorithm?

> 中文：**什么是算法？**

## Overview

Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “What Is an Algorithm?.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §1.1**
- Printed page: **575**
- PDF page: **598**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Algorithms and Computation**: What Is an Algorithm? is a source-section node nested under Algorithms and Computation.
- **book cross-reference** → **Dynamics**: The source explicitly points from What Is an Algorithm? to Dynamics (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# What Is an Algorithm?: complete mathematical theory card

> 中文: **What Is an Algorithm?**

## Source and coverage

- **Source location:** IV.20 §1.1
- **Branch:** computation
- **Definition statements:** 5
- **Theory statements:** 0
- **Formulae:** 2
- **Concept markers:** 18
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.598-600; confidence `medium`

If N is composite, then it has a factor between √ 2 and N, so it is prime if and only if the answer to all these questions is no.

### D2. simple steps

- **Chinese term:** simple steps
- **Evidence:** PDF p.598-600; confidence `medium`

There is also a third, more subtle, condition, which goes to the heart of what is meant by the word “algorithm.” It is that it should consist of simple steps.

### D3. not

- **Chinese term:** 非
- **Evidence:** PDF p.598-600; confidence `medium`

This is needed in order to rule out ridiculous “procedures” such as, “See whether N has any nontrivial factors; declare N to be prime if and only if it does not.” The problem with this is that we cannot see, just like that, whether N has nontrivial factors.

### D4. computation

- **Chinese term:** 计算
- **Evidence:** PDF p.598-600; confidence `medium`

(This rule will typically have some internal structure, such as a list of simpler rules together with specifications of the circumstances under which they should be applied.) In general, this is what we mean by a computation : it modifies an environment by means of repeated applications of a fixed rule.

### D5. machine

- **Chinese term:** machine
- **Evidence:** PDF p.598-600; confidence `medium`

For this reason we can define a very simple “environment” for a Turing machine: it is a “tape,” infinitely long in both directions, that consists of a row of “cells,” each of which contains either a 0 or a 1.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.600 · `high`

$$
(x, y) \in R
$$

- **Source transcription:** `(x, y) ∈R`
- **Context:** common notation for the same thing is (x, y) ∈R.) For
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.600 · `high`

$$
f_{M} (x)
$$

- **Source transcription:** `fM(x)`
- **Context:** we say that M solves the search problem R if fM(x) is
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **correctness — correctness** · PDF p.599
- **simple steps — simple steps** · PDF p.599
- **fixed size — fixed 大小** · PDF p.599
- **local changes — 局部 changes** · PDF p.599
- **computation — 计算** · PDF p.599
- **algorithm — 算法** · PDF p.599
- **Turing — Turing** · PDF p.599
- **machine — machine** · PDF p.599
- **before — 之前** · PDF p.599
- **not — 非** · PDF p.600
- **input — input** · PDF p.600
- **efficiently — efficiently** · PDF p.600
- **search — 搜索** · PDF p.600
- **problems — 问题** · PDF p.600
- **decision problems — decision 问题** · PDF p.600
- **is a valid solu- — 是 valid solu** · PDF p.600
- **tion of problem instance — 问题 instance的tion** · PDF p.600
- **solves the search problem — solves 搜索问题** · PDF p.600

## Expanded source cross-references

### R1. Dynamics (IV.14)

- **Chinese title:** 动力系统
- **Graph node:** `field-dynamics`
- **Occurrences:** 1
- **Evidence PDF pages:** 599
> plex modification of the environment if they are iterated many times. (See dynamics [IV.14] for further discussion of this phenomenon.)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
