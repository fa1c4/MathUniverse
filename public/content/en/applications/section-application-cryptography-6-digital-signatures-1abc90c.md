---
id: section-application-cryptography-6-digital-signatures-1abc90c
lang: en
name: Digital Signatures
name_other: 数字签名
name_cn: 数字签名
name_en: Digital Signatures
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Digital Signatures.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“数字签名”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Digital Signatures.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- digital signature
- Digital Signature Standard
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.7 §6
book_page: 893
book_page_end: 894
pdf_page: 916
pdf_page_end: 917
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 数字签名
- Digital Signatures
- VII.7 §6
- 数学与密码学
- Mathematics and Cryptography
- digital signature
- Digital Signature Standard
source_synopsis_en: ''
outline: []
parent: application-cryptography
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a8766f53973f63099557ad64340bcfea31344b3b81a704e4eed9399289ee8509
source_character_count: 3237
content_path: en/applications/section-application-cryptography-6-digital-signatures-1abc90c.md
relations:
- target: application-cryptography
  type: belongs_to
  label: belongs to
  note: Digital Signatures is a source-section node nested under Mathematics and Cryptography.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-6-digital-signatures-1abc90c
definition_count: 2
theory_statement_count: 1
formula_count: 2
concept_marker_count: 2
expanded_reference_count: 0
formula_confidence:
  high: 2
---

# Digital Signatures

> 中文：**数字签名**

## Overview

Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Digital Signatures.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.7 §6**
- Printed page: **893**
- PDF page: **916**
- Author: **Clifford Cocks**
- Parent article: **Mathematics and Cryptography** / 数学与密码学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematics and Cryptography**: Digital Signatures is a source-section node nested under Mathematics and Cryptography.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Digital Signatures: complete mathematical theory card

> 中文: **Digital Signatures**

## Source and coverage

- **Source location:** VII.7 §6
- **Branch:** applications
- **Definition statements:** 2
- **Theory statements:** 1
- **Formulae:** 2
- **Concept markers:** 2
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.916-917; confidence `medium`

However, the hash function should ideally also be collision free, which means that, even though there are many pairs of messages that hash to the same value, it is not easy to find any.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.916-917; confidence `medium`

Such hash functions need to be carefully designed, but there are some recognized standard hash functions (two of which are called MD5 and SHA-1).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.916 · `high`

$$
Z = Y^{e}
$$

- **Source transcription:** `Z = Ye`
- **Context:** public. Next, compute Z = Yemod N, which can be
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.916 · `high`

$$
Y^{e} \equiv X
$$

- **Source transcription:** `Ye≡X`
- **Context:** erty that Ye≡X mod N. That is, you must know how
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.916-917 · `medium`

In other words, it proves that the message was written by the attested author and that it has not been modified.


## Mathematical concept inventory

- **digital signature — digital signature** · PDF p.916
- **Digital Signature Standard — Digital Signature 标准** · PDF p.917

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
