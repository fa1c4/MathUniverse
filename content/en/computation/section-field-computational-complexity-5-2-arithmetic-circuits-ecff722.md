---
id: section-field-computational-complexity-5-2-arithmetic-circuits-ecff722
lang: en
name: Arithmetic Circuits
name_other: 算术电路
name_cn: 算术电路
name_en: Arithmetic Circuits
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Arithmetic Circuits.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“算术电路”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Arithmetic Circuits.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- fixed
- explicit
- degree
- univariate
- multivariate
- Univariate Polynomials
- If
- is bounded above by a power
- of
- then integer factorization has polynomial-size
- circuits
- Multivariate Polynomials
- constant total degree
- linear
- not polynomial-time reducible
- to
- projection
- proof
- permanent
- proof systems
- pigeonhole principle
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §5.2
book_page: 589
book_page_end: 591
pdf_page: 612
pdf_page_end: 614
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 算术电路
- Arithmetic Circuits
- IV.20 §5.2
- 计算复杂性
- Computational Complexity
- fixed
- explicit
- degree
- univariate
- multivariate
- Univariate Polynomials
- If
- is bounded above by a power
- of
- then integer factorization has polynomial-size
- circuits
- Multivariate Polynomials
- constant total degree
- linear
- not polynomial-time reducible
- to
- projection
- proof
- permanent
- proof systems
- pigeonhole principle
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-5-lower-bounds-94141b4
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2873d91520dea833e3f63c1d4333354252d9dc27387d4ac37689df7591c68d85
source_character_count: 10348
content_path: en/computation/section-field-computational-complexity-5-2-arithmetic-circuits-ecff722.md
relations:
- target: section-field-computational-complexity-5-lower-bounds-94141b4
  type: belongs_to
  label: belongs to
  note: Arithmetic Circuits is a source-section node nested under Lower Bounds.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Arithmetic Circuits to Determinants (III.15); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 613
  count: 1
  evidence_en:
  - as the symmetric polynomials and the determinant [III.15] (which can be regarded as a polynomial in the entries of the
    matrix). Establishing a stronger lower
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Arithmetic Circuits to Fields (I.3 §2.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
  evidence_en:
  - ical values, by which we mean values in Q or R or indeed in any field [I.3 §2.2]. If F is a field, then we can consider
    a DAG in which the inputs are now elements of
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Arithmetic Circuits to Linear Maps and Matrices (I.3 §4.2); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 614
  count: 1
  evidence_en:
  - 'date for the last open problem is matrix multiplication [I.3 §4.2]: given two m × m matrices A , B , how many operations
    are needed to compute their product?'
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-5-2-arithmetic-circuits-ecff722
definition_count: 2
theory_statement_count: 5
formula_count: 17
concept_marker_count: 23
expanded_reference_count: 3
formula_confidence:
  high: 11
  low: 1
  medium: 5
---

# Arithmetic Circuits

> 中文：**算术电路**

## Overview

Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Arithmetic Circuits.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §5.2**
- Printed page: **589**
- PDF page: **612**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Lower Bounds**: Arithmetic Circuits is a source-section node nested under Lower Bounds.
- **book cross-reference** → **Determinants**: The source explicitly points from Arithmetic Circuits to Determinants (1 aggregated occurrence).
- **book cross-reference** → **Fields**: The source explicitly points from Arithmetic Circuits to Fields (1 aggregated occurrence).
- **book cross-reference** → **Linear Maps and Matrices**: The source explicitly points from Arithmetic Circuits to Linear Maps and Matrices (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Arithmetic Circuits: complete mathematical theory card

> 中文: **Arithmetic Circuits**

## Source and coverage

- **Source location:** IV.20 §5.2
- **Branch:** computation
- **Definition statements:** 2
- **Theory statements:** 5
- **Formulae:** 17
- **Concept markers:** 23
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.612-614; confidence `medium`

We shall now leave Boolean functions and operations and look instead at arithmetical operations and functions that take numerical values, by which we mean values in Q or R or indeed in any field [I.3 §2.2].

### D2. projection

- **Chinese term:** projection
- **Evidence:** PDF p.612-614; confidence `high`

One restricted type of reduction that makes sense in this algebraic context is called projection.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.613 · `high`

$$
(x + y)(x -y)
$$

- **Source transcription:** `(x + y)(x -y)`
- **Context:** when we said that (x + y)(x -y) involves one mul-
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.613 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p_{d}(x) =
```

- **Source transcription:** `pd(x) =`
- **Context:** Two concrete examples are illuminating. Let pd(x) =
- **Transcription note:** expression appears truncated

### F3. equation-or-identity · PDF p.613 · `high`

$$
x^{d}, \text{and} q_{d}(x) = (x + 1)(x + 2) \cdot \cdot \cdot (x + d)
$$

- **Source transcription:** `xd, and qd(x) = (x + 1)(x + 2) · · · (x + d)`
- **Context:** some constant c. Two concrete examples are illuminating. Let pd(x) = already seen that S(pd) ⩽2 log d, so the trivial lower bound is relatively tight. On the other hand, it is a major
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.613 · `high`

$$
S(p_{d}) \le
$$

- **Source transcription:** `S(pd) ⩽`
- **Context:** already seen that S(pd) ⩽2 log d, so the trivial lower
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.613 · `high`

$$
S(q_{d})
$$

- **Source transcription:** `S(qd)`
- **Context:** open problem to determine S(qd), and the conjecture is
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.613 · `medium`

$$
(n/2)
$$

- **Source transcription:** `(n/2)`
- **Context:** is at least exp(n/2). Again, this follows from an easy
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. inequality · PDF p.613 · `high`

$$
S(x\frac{n}{1}+ x\frac{n}{2}+ \cdot \cdot \cdot + x\frac{n}{n}) \ge cn \log n.
$$

- **Source transcription:** `S(x1n+ x2n+ · · · + xnn) ⩾cn log n.`
- **Context:** algebraic geometry. Theorem. There is a positive constant c such that The same techniques extend to prove lower bounds of similar strength for other natural polynomials such
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.613 · `medium`

$$
p, S(p)
$$

- **Source transcription:** `p, S(p)`
- **Context:** degree-d polynomials p, S(p) is proportional to d.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.613 · `high`

$$
ax+b
$$

- **Source transcription:** `ax+b`
- **Context:** every a, b ∈F the circuit ax+b has size two, and so there are infinitely
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.613 · `high`

$$
a, b \in F
$$

- **Source transcription:** `a, b ∈F`
- **Context:** every a, b ∈F the circuit ax+b has size two, and so there are infinitely
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.614 · `high`

$$
M = 3^{m},
$$

- **Source transcription:** `M = 3m,`
- **Context:** projection of this kind is known to exist with M = 3m,
- **Transcription note:** clean mathematical typography

### F12. matrix · PDF p.614 · `medium`

$$
m \times 2m
$$

- **Source transcription:** `m × 2m`
- **Context:** a 2m × 2m matrix, think of it as a 2 × 2 matrix, each
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.614 · `medium`

$$
m \times m
$$

- **Source transcription:** `m × m`
- **Context:** to share a hole. More formally, there is no injection denoted #P, which extends NP). Thus, it is natural Proof Complexity
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.614 · `high`

$$
P = NP
$$

- **Source transcription:** `P = NP`
- **Context:** If so, then P = NP: therefore, the answer is likely to
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.614 · `high`

$$
n = m^{2}
$$

- **Source transcription:** `n = m2`
- **Context:** bound, where we denote by n = m2the natural input
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.614 · `medium`

$$
P \ne NP
$$

- **Source transcription:** `P ≠NP`
- **Context:** proving that P ≠NP, though it would probably not
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. inequality · PDF p.614 · `high`

$$
S_{F}(MM) \le cn^{1. 19}.
$$

- **Source transcription:** `SF(MM) ⩽cn1.19.`
- **Context:** Theorem. For every field F there is a constant c such 5.3 The concept of proof distinguishes mathematics from So what is the complexity of MM (even if one counts
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.612-614 · `medium`

A simple dimension argument shows that for most degreed polynomials p, S (p) is proportional to d.

### T2. Conjecture · PDF p.612-614 · `high`

On the other hand, it is a major open problem to determine S (q d), and the conjecture is that S (q d) grows more quickly than any power of log d.

### T3. Theorem · PDF p.612-614 · `high`

The following theorem is proved using elementary tools from algebraic geometry.

### T4. Formula / identity · PDF p.612-614 · `medium`

We have already mentioned the determinant, but we shall also look at the permanent, which is defined by the determinant formula, except that now all the signs are positive.

### T5. Conjecture · PDF p.612-614 · `high`

Thus, it is natural to conjecture that PER is not polynomial-time reducible to DET.


## Mathematical concept inventory

- **fixed — fixed** · PDF p.613
- **explicit — 显式** · PDF p.613
- **degree — degree** · PDF p.613
- **univariate — univariate** · PDF p.613
- **multivari- — multivari** · PDF p.613
- **ate — ate** · PDF p.613
- **Univariate Polynomials — Univariate 多项式** · PDF p.613
- **If — If** · PDF p.613
- **is bounded above by a power — 是 bounded above power** · PDF p.613
- **of — of** · PDF p.613
- **then integer factorization has polynomial-size — then 整数因子分解具有 polynomial-size** · PDF p.613
- **circuits — circuits** · PDF p.613
- **Multivariate Polynomials — Multivariate 多项式** · PDF p.613
- **constant total degree — constant total degree** · PDF p.613
- **linear — 线性** · PDF p.613
- **not polynomial-time reducible — 非 polynomial-time reducible** · PDF p.614
- **to — to** · PDF p.614
- **projection — projection** · PDF p.614
- **proof — 证明** · PDF p.614
- **permanent — permanent** · PDF p.614
- **proof systems — 证明系统** · PDF p.614
- **pigeon- — pigeon** · PDF p.614
- **hole principle — 洞原理** · PDF p.614

## Expanded source cross-references

### R1. Fields (I.3 §2.2)

- **Chinese title:** Fields
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f`
- **Occurrences:** 1
- **Evidence PDF pages:** 612
> ical values, by which we mean values in Q or R or indeed in any field [I.3 §2.2]. If F is a field, then we can consider a DAG in which the inputs are now elements of

### R2. Linear Maps and Matrices (I.3 §4.2)

- **Chinese title:** Linear Maps and Matrices
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **Occurrences:** 1
- **Evidence PDF pages:** 614
> date for the last open problem is matrix multiplication [I.3 §4.2]: given two m × m matrices A, B, how many operations are needed to compute their product?

### R3. Determinants (III.15)

- **Chinese title:** 行列式
- **Graph node:** `concept-determinants`
- **Occurrences:** 1
- **Evidence PDF pages:** 613
> as the symmetric polynomials and the determinant [III.15] (which can be regarded as a polynomial in the entries of the matrix). Establishing a stronger lower


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
