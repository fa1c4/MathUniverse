---
id: section-field-computational-complexity-2-2-intrinsic-complexity-of-problems-4ef56a6
lang: en
name: Intrinsic Complexity of Problems
name_other: 问题的内在复杂性
name_cn: 问题的内在复杂性
name_en: Intrinsic Complexity of Problems
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Intrinsic Complexity of Problems.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“问题的内在复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Intrinsic Complexity of Problems.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- computational complexity
- complexity theory
- intrinsic complexity
- intrinsically
- efficiently computable
- complexity at most
- all
- the
- is
- every possible
- solvable in
- polynomial time
- complexity
- class
- asymptotic analysis
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §2.2
book_page: 578
book_page_end: 579
pdf_page: 601
pdf_page_end: 602
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 问题的内在复杂性
- Intrinsic Complexity of Problems
- IV.20 §2.2
- 计算复杂性
- Computational Complexity
- computational complexity
- complexity theory
- intrinsic complexity
- intrinsically
- efficiently computable
- complexity at most
- all
- the
- is
- every possible
- solvable in
- polynomial time
- complexity
- class
- asymptotic analysis
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: problem
source_sha256: d30432be08a58bf40755a79ff617e5a28de0aa78246e5cef115b26a801466f34
source_character_count: 2181
content_path: en/computation/section-field-computational-complexity-2-2-intrinsic-complexity-of-problems-4ef56a6.md
relations:
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: belongs_to
  label: belongs to
  note: Intrinsic Complexity of Problems is a source-section node nested under Efficiency and Complexity.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-2-2-intrinsic-complexity-of-problems-4ef56a6
definition_count: 2
theory_statement_count: 0
formula_count: 8
concept_marker_count: 16
expanded_reference_count: 0
formula_confidence:
  high: 5
  low: 2
  medium: 1
---

# Intrinsic Complexity of Problems

> 中文：**问题的内在复杂性**

## Overview

Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Intrinsic Complexity of Problems.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §2.2**
- Printed page: **578**
- PDF page: **601**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Efficiency and Complexity**: Intrinsic Complexity of Problems is a source-section node nested under Efficiency and Complexity.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Intrinsic Complexity of Problems: complete mathematical theory card

> 中文: **Intrinsic Complexity of Problems**

## Source and coverage

- **Source location:** IV.20 §2.2
- **Branch:** computation
- **Definition statements:** 2
- **Theory statements:** 0
- **Formulae:** 8
- **Concept markers:** 16
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. intrinsically

- **Chinese term:** intrinsically
- **Evidence:** PDF p.601-602; confidence `medium`

But does that mean that the task of primality testing is intrinsically hard?

### D2. complexity at most

- **Chinese term:** 复杂性在多数
- **Evidence:** PDF p.601-602; confidence `medium`

If T : N → N is some integer function, we say that the task has complexity at most T if there is an algorithm M that solves the task such that T M ⩽ T (i.e., T M (n) ⩽ T(n) for every n).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.602 · `high`

$$
T :\mathbb{N} \to \mathbb{N}
$$

- **Source transcription:** `T : N →N`
- **Context:** this is as follows. If T : N →N is some integer function,
- **Transcription note:** clean mathematical typography

### F2. inequality · PDF p.602 · `high`

$$
T_{M} \le T
$$

- **Source transcription:** `TM ⩽T`
- **Context:** an algorithm M that solves the task such that TM ⩽T
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.602 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n).
```

- **Source transcription:** `n).`
- **Context:** an algorithm M that solves the task such that TM ⩽T efficient algorithms. Understanding it is the major goal of computational complexity theory. Here is a formal If you want to show that a computational task is not
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. inequality · PDF p.602 · `high`

$$
T_{M} (n) \le T(n)
$$

- **Source transcription:** `TM(n) ⩽T(n)`
- **Context:** an algorithm M that solves the task such that TM ⩽T efficient algorithms. Understanding it is the major goal of computational complexity theory. Here is a formal If you want to show that a computational task is not
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.602 · `high`

$$
f_{M} (x)
$$

- **Source transcription:** `fM(x)`
- **Context:** then M(x) is the output of x. (Earlier we wrote fM(x)
- **Transcription note:** clean mathematical typography

### F6. definition · PDF p.602 · `medium`

$$
M(x)
$$

- **Source transcription:** `M(x)`
- **Context:** for this function.) Since we are considering decision sically hard? Then you have to prove, for every possible low-complexity algorithm M, that M does not solve this Definition. A decision problem S ⊆I is solvable in
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.602 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
M(x) =
```

- **Source transcription:** `M(x) =`
- **Context:** nating in polynomial time, such that M(x) = 1 if and
- **Transcription note:** expression appears truncated

### F8. mathematical-expression · PDF p.602 · `high`

$$
x \in S.
$$

- **Source transcription:** `x ∈S.`
- **Context:** nating in polynomial time, such that M(x) = 1 if and weak. Notice a big difference between the two kinds of research: one can find algorithms without knowing how the concept of “algorithm” is formalized, but to ana-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

No explicit theorem-like statement was detected in this source interval.

## Mathematical concept inventory

- **computational complex- — 计算复** · PDF p.601
- **ity — ity** · PDF p.601
- **complexity theory — 复杂性理论** · PDF p.601
- **intrinsic complexity — intrinsic 复杂性** · PDF p.601
- **intrinsically — intrinsically** · PDF p.602
- **efficiently computable — efficiently computable** · PDF p.602
- **complexity at most — 复杂性在多数** · PDF p.602
- **all — 所有** · PDF p.602
- **the — the** · PDF p.602
- **is — 是** · PDF p.602
- **every possible — every possible** · PDF p.602
- **solvable in — solvable** · PDF p.602
- **polynomial time — 多项式 time** · PDF p.602
- **complexity — 复杂性** · PDF p.602
- **class — class** · PDF p.602
- **asymptotic analysis — asymptotic 分析** · PDF p.602

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
