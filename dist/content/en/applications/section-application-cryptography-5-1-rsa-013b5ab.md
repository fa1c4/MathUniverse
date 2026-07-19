---
id: section-application-cryptography-5-1-rsa-013b5ab
lang: en
name: RSA
name_other: RSA
name_cn: RSA
name_en: RSA
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “RSA.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“RSA”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “RSA.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- encryption
- exponent
- public
- parameters
- Implementation Details
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.7 §5.1
book_page: 891
book_page_end: 891
pdf_page: 914
pdf_page_end: 914
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- RSA
- VII.7 §5.1
- 数学与密码学
- Mathematics and Cryptography
- encryption
- exponent
- public
- parameters
- Implementation Details
source_synopsis_en: ''
outline: []
parent: section-application-cryptography-5-public-key-cryptography-26fc6d1
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f3bf546d051e6a327420225019025fec9cd92b2b4a0a4b77f35aed6a1e0862d7
source_character_count: 3766
content_path: en/applications/section-application-cryptography-5-1-rsa-013b5ab.md
relations:
- target: section-application-cryptography-5-public-key-cryptography-26fc6d1
  type: belongs_to
  label: belongs to
  note: RSA is a source-section node nested under Public-Key Cryptography.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from RSA to Distinguishing Prime Numbers from Composite Numbers (IV.3 §2); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 914
  count: 1
  evidence_en:
  - easy by the method of “repeated squaring.” This is discussed in computational number theory [IV.3 §2].) While it has not
    been proved that the only way for
- target: concept-euclidean-algorithm
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from RSA to The Euclidean Algorithm and Continued Fractions (III.22); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 914
  count: 1
  evidence_en:
  - To do this efficiently, Alice can use euclid’s algorithm [III.22]. Notice, however, that this would not be possible if
    she did not know the values of P and Q . In
- target: section-field-computational-number-theory-3-factoring-composite-numbers-44cf453
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from RSA to Factoring Composite Numbers (IV.3 §3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 914
  count: 1
  evidence_en:
  - algorithm was found. See computational number theory [IV.3 §3] for discussions of some of them. 5.1.1
- target: concept-modular-arithmetic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from RSA to Modular Arithmetic (III.58); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 914
  count: 1
  evidence_en:
  - is that it equals φ(N) , the number of integers less than N and coprime to N . euler’s theorem [III.58] states that x
    φ(N) ≡ 1 mod N whenever x is coprime
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-5-1-rsa-013b5ab
definition_count: 2
theory_statement_count: 2
formula_count: 4
concept_marker_count: 5
expanded_reference_count: 4
formula_confidence:
  high: 1
  medium: 3
---

# RSA

> 中文：**RSA**

## Overview

Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “RSA.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.7 §5.1**
- Printed page: **891**
- PDF page: **914**
- Author: **Clifford Cocks**
- Parent article: **Mathematics and Cryptography** / 数学与密码学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Public-Key Cryptography**: RSA is a source-section node nested under Public-Key Cryptography.
- **book cross-reference** → **Distinguishing Prime Numbers from Composite Numbers**: The source explicitly points from RSA to Distinguishing Prime Numbers from Composite Numbers (1 aggregated occurrence).
- **book cross-reference** → **Euclidean Algorithm and Continued Fractions**: The source explicitly points from RSA to Euclidean Algorithm and Continued Fractions (1 aggregated occurrence).
- **book cross-reference** → **Factoring Composite Numbers**: The source explicitly points from RSA to Factoring Composite Numbers (1 aggregated occurrence).
- **book cross-reference** → **Modular Arithmetic**: The source explicitly points from RSA to Modular Arithmetic (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# RSA: complete mathematical theory card

> 中文: **RSA**

## Source and coverage

- **Source location:** VII.7 §5.1
- **Branch:** applications
- **Definition statements:** 2
- **Theory statements:** 2
- **Formulae:** 4
- **Concept markers:** 5
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. parameters

- **Chinese term:** parameters
- **Evidence:** PDF p.914; confidence `medium`

The values N and e are called the public parameters because it does not matter if an adversary knows what they are.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.914; confidence `high`

Next, he computes H(x), which is defined to be x e mod N, that is, the remainder when x e is divided by N.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.914 · `high`

$$
N = PQ
$$

- **Source transcription:** `N = PQ`
- **Context:** calculates the integer N = PQ and sends it to Bob,
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.914 · `medium`

$$
(Q -1)
$$

- **Source transcription:** `(Q -1)`
- **Context:** either (P -1) or (Q -1). This assumption was needed
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.914 · `medium`

$$
(P -1)
$$

- **Source transcription:** `(P -1)`
- **Context:** either (P -1) or (Q -1). This assumption was needed
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.914 · `medium`

$$
de \equiv 1 \operatorname{mod} (P -1)(Q -1).
$$

- **Source transcription:** `de ≡1mod (P -1)(Q -1).`
- **Context:** the number d that satisfies the equation xemod N. (These two values of e are also well-suited to calculation by repeated squaring.) To do this efficiently, Alice can use euclid’s algo-
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.914 · `high`

Indeed, the significance of the number (P - 1)(Q - 1) is that it equals φ(N), the number of integers less than N and coprime to N. euler’s theorem [III.58] states that x φ(N) ≡ 1 mod N whenever x is coprime to N.

### T2. Theorem · PDF p.914 · `high`

This assumption was needed when we applied Euler’s theorem, and if it does not hold then the encryption function is not invertible.


## Mathematical concept inventory

- **encryption — 加密** · PDF p.914
- **exponent — exponent** · PDF p.914
- **public — public** · PDF p.914
- **parameters — parameters** · PDF p.914
- **Implementation Details — Implementation Details** · PDF p.914

## Expanded source cross-references

### R1. The Euclidean Algorithm and Continued Fractions (III.22)

- **Chinese title:** 欧几里得算法与连分数
- **Graph node:** `concept-euclidean-algorithm`
- **Occurrences:** 1
- **Evidence PDF pages:** 914
> To do this efficiently, Alice can use euclid’s algorithm [III.22]. Notice, however, that this would not be possible if she did not know the values of P and Q. In

### R2. Modular Arithmetic (III.58)

- **Chinese title:** 模算术
- **Graph node:** `concept-modular-arithmetic`
- **Occurrences:** 1
- **Evidence PDF pages:** 914
> is that it equals φ(N), the number of integers less than N and coprime to N. euler’s theorem [III.58] states that x φ(N) ≡ 1 mod N whenever x is coprime

### R3. Distinguishing Prime Numbers from Composite Numbers (IV.3 §2)

- **Chinese title:** Distinguishing Prime Numbers from Composite Numbers
- **Graph node:** `section-field-computational-number-theory-2-distinguishing-prime-numbers-from-composite-numb-82596da`
- **Occurrences:** 1
- **Evidence PDF pages:** 914
> easy by the method of “repeated squaring.” This is discussed in computational number theory [IV.3 §2].) While it has not been proved that the only way for

### R4. Factoring Composite Numbers (IV.3 §3)

- **Chinese title:** Factoring Composite Numbers
- **Graph node:** `section-field-computational-number-theory-3-factoring-composite-numbers-44cf453`
- **Occurrences:** 1
- **Evidence PDF pages:** 914
> algorithm was found. See computational number theory [IV.3 §3] for discussions of some of them. 5.1.1


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
