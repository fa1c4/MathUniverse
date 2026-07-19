---
id: section-application-cryptography-7-1-new-public-key-methods-f07e387
lang: en
name: New Public-Key Methods
name_other: 新型公钥方法
name_cn: 新型公钥方法
name_en: New Public-Key Methods
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “New Public-Key Methods.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“新型公钥方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “New Public-Key Methods.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- pairings
- bilinear
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.7 §7.1
book_page: 894
book_page_end: 894
pdf_page: 917
pdf_page_end: 917
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- 新型公钥方法
- New Public-Key Methods
- VII.7 §7.1
- 数学与密码学
- Mathematics and Cryptography
- pairings
- bilinear
source_synopsis_en: ''
outline: []
parent: section-application-cryptography-7-some-current-research-topics-e02fac0
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 53f7084a9e09c7a65191c61b707c8b3c4d2241f564feb1dca78e21e772cd64ae
source_character_count: 1735
content_path: en/applications/section-application-cryptography-7-1-new-public-key-methods-f07e387.md
relations:
- target: section-application-cryptography-7-some-current-research-topics-e02fac0
  type: belongs_to
  label: belongs to
  note: New Public-Key Methods is a source-section node nested under Some Current Research Topics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-7-1-new-public-key-methods-f07e387
definition_count: 0
theory_statement_count: 4
formula_count: 2
concept_marker_count: 2
expanded_reference_count: 0
formula_confidence:
  high: 2
---

# New Public-Key Methods

> 中文：**新型公钥方法**

## Overview

Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “New Public-Key Methods.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.7 §7.1**
- Printed page: **894**
- PDF page: **917**
- Author: **Clifford Cocks**
- Parent article: **Mathematics and Cryptography** / 数学与密码学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Some Current Research Topics**: New Public-Key Methods is a source-section node nested under Some Current Research Topics.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# New Public-Key Methods: complete mathematical theory card

> 中文: **New Public-Key Methods**

## Source and coverage

- **Source location:** VII.7 §7.1
- **Branch:** applications
- **Definition statements:** 0
- **Theory statements:** 4
- **Formulae:** 2
- **Concept markers:** 2
- **Explicit references:** 0

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.917 · `high`

$$
w(xA, B) = w(A, xB)
$$

- **Source transcription:** `w(xA, B) = w(A, xB)`
- **Context:** Alice and Bob are now able to communicate without any initial key exchange, using the common key unlike other public-key systems this can be done without any need to share public keys.
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.917 · `high`

$$
w(A, C)w(B, C) \text{and} w(A, B + C) = w(A, B)w(A, C),
$$

- **Source transcription:** `w(A, C)w(B, C) and w(A, B + C) = w(A, B)w(A, C),`
- **Context:** curve is defined or an extension field. A pairing w is bilinear, in the sense that w(A+B, C) = where addition is the group operation defined on points of the curve and multiplication takes place in the field.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.917 · `medium`

One way that such a map can be used is to create an “identity-based cryptosystem.” Here, a user’s identity serves as his or her public key, which eliminates the need for directories or other public-key infrastructure in order to store and propagate public keys.

### T2. Formula / identity · PDF p.917 · `medium`

Suppose that the hash function maps Alice’s identity to the point A on the curve.

### T3. Formula / identity · PDF p.917 · `medium`

The authority calculates Alice’s private key xA and issues it to her when she registers, after making appropriate checks on her identity.

### T4. Formula / identity · PDF p.917 · `medium`

The Influence of Mathematics where B is the point on the curve corresponding to his identity.


## Mathematical concept inventory

- **pairings — pairings** · PDF p.917
- **bilinear — bilinear** · PDF p.917

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
