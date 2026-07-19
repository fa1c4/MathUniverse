---
id: section-field-computational-complexity-1-2-what-does-an-algorithm-compute-402d1ed
lang: en
name: What Does an Algorithm Compute?
name_other: 算法计算什么？
name_cn: 算法计算什么？
name_en: What Does an Algorithm Compute?
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “What Does an Algorithm Compute?.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“算法计算什么？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive
  procedures for “What Does an Algorithm Compute?.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- encode
- finite
- computes
- computable
- instance
- solves the problem
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §1.2
book_page: 577
book_page_end: 578
pdf_page: 600
pdf_page_end: 601
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 算法计算什么？
- What Does an Algorithm Compute?
- IV.20 §1.2
- 计算复杂性
- Computational Complexity
- encode
- finite
- computes
- computable
- instance
- solves the problem
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-1-algorithms-and-computation-d53e029
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0cb6831f532a97017276a4f155ddf708fdf35d49db84d682a3f7ce2c03372e37
source_character_count: 5621
content_path: en/computation/section-field-computational-complexity-1-2-what-does-an-algorithm-compute-402d1ed.md
relations:
- target: section-field-computational-complexity-1-algorithms-and-computation-d53e029
  type: belongs_to
  label: belongs to
  note: What Does an Algorithm Compute? is a source-section node nested under Algorithms and Computation.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-halting
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from What Does an Algorithm Compute? to The Insolubility of the Halting Problem (V.20);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 600
  count: 1
  evidence_en:
  - details, see the insolubility of the halting problem [V.20].) However, complexity theory deals only with computable functions,
    and studies which of these can
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from What Does an Algorithm Compute? to Relations (I.2 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 600
  count: 1
  evidence_en:
  - 'this solution might not be unique. We can model this by means of a binary relation [I.2 §2.3] R on the set I : for a
    pair (x, y) of strings in I , we say that y is a valid solu-'
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-1-2-what-does-an-algorithm-compute-402d1ed
definition_count: 11
theory_statement_count: 0
formula_count: 6
concept_marker_count: 6
expanded_reference_count: 2
formula_confidence:
  high: 5
  medium: 1
---

# What Does an Algorithm Compute?

> 中文：**算法计算什么？**

## Overview

Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive procedures for “What Does an Algorithm Compute?.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §1.2**
- Printed page: **577**
- PDF page: **600**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Algorithms and Computation**: What Does an Algorithm Compute? is a source-section node nested under Algorithms and Computation.
- **book cross-reference** → **Insolubility of the Halting Problem**: The source explicitly points from What Does an Algorithm Compute? to Insolubility of the Halting Problem (1 aggregated occurrence).
- **book cross-reference** → **Relations**: The source explicitly points from What Does an Algorithm Compute? to Relations (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# What Does an Algorithm Compute?: complete mathematical theory card

> 中文: **What Does an Algorithm Compute?**

## Source and coverage

- **Source location:** IV.20 §1.2
- **Branch:** computation
- **Definition statements:** 11
- **Theory statements:** 0
- **Formulae:** 6
- **Concept markers:** 6
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. finite

- **Chinese term:** 有限
- **Evidence:** PDF p.600-601; confidence `medium`

To be precise, we consider the set of all finite sequences of 0s and 1s, and we call this set I.

### D2. computes

- **Chinese term:** computes
- **Evidence:** PDF p.600-601; confidence `medium`

If M is the Turing machine and f M is the corresponding function, then we say that M computes f M.

### D3. computable

- **Chinese term:** computable
- **Evidence:** PDF p.600-601; confidence `medium`

We say that f is computable if this is possible: that is, if there exists a Turing machine M such that the corresponding function f M is equal to f.

### D4. instance

- **Chinese term:** instance
- **Evidence:** PDF p.600-601; confidence `high`

We can model this by means of a binary relation [I.2 §2.3] R on the set I : for a pair (x, y) of strings in I, we say that y is a valid solution of problem instance x if xRy.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.600-601; confidence `high`

(This notation means that x is related to y in the way specified by R; another common notation for the same thing is (x, y) ∈ R.) For example, we might let x and y be binary expansions of positive integers N and K, respectively, and say that xRy if and only if N is a composite number and K is a nontrivial factor of N.

### D6. computes

- **Chinese term:** computes
- **Evidence:** PDF p.600-601; confidence `medium`

Informally, this search problem would be, “Find a nontrivial factor of N.” If M is an algorithm that computes a certain function f M : I → I, then we say that M solves the search problem R if f M (x) is a valid solution of x for every problem instance x that has a solution.

### D7. Definition 7

- **Chinese term:** Definition 7
- **Evidence:** PDF p.600-601; confidence `medium`

Notice that here and in the paragraph before last we are using the word “problem” in a slightly unusual way, to mean a general class of questions rather than just one.

### D8. Definition 8

- **Chinese term:** Definition 8
- **Evidence:** PDF p.600-601; confidence `medium`

The idea is that a subset S of I consists of all the strings where the answer is yes.

### D9. Definition 9

- **Chinese term:** Definition 9
- **Evidence:** PDF p.600-601; confidence `medium`

So if the problem is to determine primality, then S would consist of all binary expansions of prime numbers, at least if we chose the obvious encoding of the problem.

### D10. Definition 10

- **Chinese term:** Definition 10
- **Evidence:** PDF p.600-601; confidence `medium`

When do we say that a machine M solves the decision problem S?

### D11. solves the problem

- **Chinese term:** solves 问题
- **Evidence:** PDF p.600-601; confidence `medium`

That is, we say that M solves the problem S if the associated function f M is a function from I to the set {0, 1} such that f M (x) = 1 whenever x ∈ S and f M (x) = 0 otherwise.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.600 · `high`

$$
x, f_{M} (x)
$$

- **Source transcription:** `x, fM(x)`
- **Context:** binary expansion x, fM(x) is the binary expansion of a
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.600 · `medium`

$$
{0, 1}
$$

- **Source transcription:** `{0, 1}`
- **Context:** to give a name to the set of {0, 1}-sequences. To be
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. equation-or-identity · PDF p.600 · `high`

$$
|x| = 7.
$$

- **Source transcription:** `|x| = 7.`
- **Context:** for instance, if x is the string 0100101, then |x| = 7.
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.600 · `high`

$$
f_{M} :\mathbb{N} \to \mathbb{N}
$$

- **Source transcription:** `fM : N →N`
- **Context:** graph as computing a function fM : N →N, and solving
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.600 · `high`

$$
f_{M} (N)
$$

- **Source transcription:** `fM(N)`
- **Context:** fM(N) is a nontrivial factor of N. We stress that the
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.601 · `high`

$$
f_{M} (x) = 1 \text{\text{whenever}} x \in S \text{and} f_{M} (x) = 0
$$

- **Source transcription:** `fM(x) = 1 whenever x ∈S and fM(x) = 0`
- **Context:** That is, we say that M solves the problem S if the associated function fM is a function from I to the set {0, 1} otherwise. Most of this article will be focused on decision prob-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **encode — encode** · PDF p.600
- **finite — 有限** · PDF p.600
- **computes — computes** · PDF p.600
- **computable — computable** · PDF p.600
- **instance — instance** · PDF p.601
- **solves the problem — solves 问题** · PDF p.601

## Expanded source cross-references

### R1. Relations (I.2 §2.3)

- **Chinese title:** Relations
- **Graph node:** `section-core-axiom-2-3-relations-a58f68b`
- **Occurrences:** 1
- **Evidence PDF pages:** 600
> this solution might not be unique. We can model this by means of a binary relation [I.2 §2.3] R on the set I : for a pair (x, y) of strings in I, we say that y is a valid solu-

### R2. The Insolubility of the Halting Problem (V.20)

- **Chinese title:** 停机问题不可解
- **Graph node:** `result-halting`
- **Occurrences:** 1
- **Evidence PDF pages:** 600
> details, see the insolubility of the halting problem [V.20].) However, complexity theory deals only with computable functions, and studies which of these can


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
