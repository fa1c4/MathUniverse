---
id: section-application-cryptography-5-public-key-cryptography-26fc6d1
lang: en
name: Public-Key Cryptography
name_other: 公钥密码学
name_cn: 公钥密码学
name_en: Public-Key Cryptography
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Public-Key Cryptography.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“公钥密码学”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Public-Key Cryptography.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- it is
- possible for two entities to communicate information
- in such a way that they start with no secret shared
- information; an adversary has access to all communications between them; at the end the entities have
- shared secret knowledge that the adversary is unable
- to determine
- one-way function
- easy
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.7 §5
book_page: 890
book_page_end: 891
pdf_page: 913
pdf_page_end: 914
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 公钥密码学
- Public-Key Cryptography
- VII.7 §5
- 数学与密码学
- Mathematics and Cryptography
- it is
- possible for two entities to communicate information
- in such a way that they start with no secret shared
- information; an adversary has access to all communications between them; at the end the entities have
- shared secret knowledge that the adversary is unable
- to determine
- one-way function
- easy
source_synopsis_en: ''
outline: []
parent: application-cryptography
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 5e95017f63a55492b7dd04662ae77cf9d01538d213be64c3ae56d2b801c3be10
source_character_count: 4292
content_path: en/applications/section-application-cryptography-5-public-key-cryptography-26fc6d1.md
relations:
- target: application-cryptography
  type: belongs_to
  label: belongs to
  note: Public-Key Cryptography is a source-section node nested under Mathematics and Cryptography.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-computational-complexity
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Public-Key Cryptography to Computational Complexity (IV.20); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 914
  count: 1
  evidence_en:
  - ity is and a further discussion of one-way functions, see computational complexity [IV.20], especially section 7.)
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-5-public-key-cryptography-26fc6d1
definition_count: 0
theory_statement_count: 1
formula_count: 5
concept_marker_count: 9
expanded_reference_count: 1
formula_confidence:
  high: 4
  medium: 1
---

# Public-Key Cryptography

> 中文：**公钥密码学**

## Overview

Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Public-Key Cryptography.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.7 §5**
- Printed page: **890**
- PDF page: **913**
- Author: **Clifford Cocks**
- Parent article: **Mathematics and Cryptography** / 数学与密码学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematics and Cryptography**: Public-Key Cryptography is a source-section node nested under Mathematics and Cryptography.
- **book cross-reference** → **Computational Complexity**: The source explicitly points from Public-Key Cryptography to Computational Complexity (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Public-Key Cryptography: complete mathematical theory card

> 中文: **Public-Key Cryptography**

## Source and coverage

- **Source location:** VII.7 §5
- **Branch:** applications
- **Definition statements:** 0
- **Theory statements:** 1
- **Formulae:** 5
- **Concept markers:** 9
- **Explicit references:** 1

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.913 · `high`

$$
y = H(x)
$$

- **Source transcription:** `y = H(x)`
- **Context:** told the value y = H(x) for some x ∈X, then it is
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.914 · `medium`

$$
(P -1)(Q-1)
$$

- **Source transcription:** `(P -1)(Q-1)`
- **Context:** x. Indeed, the significance of the number (P -1)(Q-1)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.914 · `high`

$$
x^{\phi (N)} \equiv
$$

- **Source transcription:** `xφ(N)≡`
- **Context:** states that xφ(N)≡1 mod N whenever x is coprime
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.914 · `high`

$$
x^{m\phi (N)} \equiv
$$

- **Source transcription:** `xmφ(N)≡`
- **Context:** to N. Therefore, xmφ(N)≡1 mod N as well, so if de
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.914 · `high`

$$
H(x)^{d} \equiv x^{de} \equiv x
$$

- **Source transcription:** `H(x)d≡xde≡x`
- **Context:** H(x)d≡xde≡x mod N. In other words, if you raise x
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.913-914 · `medium`

The following remarkable, counterintuitive proposition forms the basis of public-key cryptography: it is possible for two entities to communicate information in such a way that they start with no secret shared information; an adversary has access to all communications between them; at the end the entities have shared secret knowledge that the adversary is unable to determine.


## Mathematical concept inventory

- **it is — it 是** · PDF p.913
- **possible for two entities to communicate information — 两个entities communicate 信息的possible** · PDF p.913
- **in such a way that they start with no secret shared — such way 该 they start no secret shared** · PDF p.913
- **information; an adversary has access to all commu- — 信息；adversary 具有 access 所有 commu** · PDF p.913
- **nications between them; at the end the entities have — them；在 end entities 具有之间的nications** · PDF p.913
- **shared secret knowledge that the adversary is unable — shared secret knowledge 该 adversary 是 unable** · PDF p.913
- **to determine — determine** · PDF p.913
- **one-way function — one-way 函数** · PDF p.913
- **easy — easy** · PDF p.913

## Expanded source cross-references

### R1. Computational Complexity (IV.20)

- **Chinese title:** 计算复杂性
- **Graph node:** `field-computational-complexity`
- **Occurrences:** 1
- **Evidence PDF pages:** 914
> ity is and a further discussion of one-way functions, see computational complexity [IV.20], especially section 7.)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
