---
id: section-application-cryptography-5-2-diffie-hellman-1a67384
lang: en
name: Diffie-Hellman
name_other: Diffie–Hellman
name_cn: Diffie–Hellman
name_en: Diffie-Hellman
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Diffie-Hellman.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“Diffie–Hellman”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Diffie-Hellman.” It is indexed as part of Applications & Interdisciplinary Mathematics and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- primitive element
- discrete logarithm problem
- Diffie-Hellman problem
- Sophie Germain primes
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.7 §5.2
book_page: 891
book_page_end: 892
pdf_page: 914
pdf_page_end: 915
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#84cc16'
keywords:
- Diffie–Hellman
- Diffie-Hellman
- VII.7 §5.2
- 数学与密码学
- Mathematics and Cryptography
- primitive element
- discrete logarithm problem
- Diffie-Hellman problem
- Sophie Germain primes
source_synopsis_en: ''
outline: []
parent: section-application-cryptography-5-public-key-cryptography-26fc6d1
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 3e683046e9664a7ac11b8b91bda0837e273769156d56325b76f5f2177250da36
source_character_count: 2397
content_path: en/applications/section-application-cryptography-5-2-diffie-hellman-1a67384.md
relations:
- target: section-application-cryptography-5-public-key-cryptography-26fc6d1
  type: belongs_to
  label: belongs to
  note: Diffie-Hellman is a source-section node nested under Public-Key Cryptography.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-5-2-diffie-hellman-1a67384
definition_count: 4
theory_statement_count: 1
formula_count: 5
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  high: 5
---

# Diffie-Hellman

> 中文：**Diffie–Hellman**

## Overview

Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Diffie-Hellman.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.7 §5.2**
- Printed page: **891**
- PDF page: **914**
- Author: **Clifford Cocks**
- Parent article: **Mathematics and Cryptography** / 数学与密码学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Public-Key Cryptography**: Diffie-Hellman is a source-section node nested under Public-Key Cryptography.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Diffie-Hellman: complete mathematical theory card

> 中文: **Diffie-Hellman**

## Source and coverage

- **Source location:** VII.7 §5.2
- **Branch:** applications
- **Definition statements:** 4
- **Theory statements:** 1
- **Formulae:** 5
- **Concept markers:** 4
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. primitive element

- **Chinese term:** primitive element
- **Evidence:** PDF p.914-915; confidence `medium`

To do this, they agree on a large prime number P and a primitive element g modulo P, which means a number g such that g P - 1 ≡ 1 mod P, but g m ̸≡ 1 mod P for any m < P - 1.

### D2. discrete logarithm problem

- **Chinese term:** 离散 logarithm 问题
- **Evidence:** PDF p.914-915; confidence `high`

One method is to solve what is called the discrete logarithm problem.

### D3. Diffie-Hellman problem

- **Chinese term:** Diffie-Hellman 问题
- **Evidence:** PDF p.914-915; confidence `high`

It is not known for certain whether there is a faster way for the adversary to calculate g ab mod P than computing discrete logarithms—this is called the Diffie-Hellman problem — but at present no better method is known.

### D4. Sophie Germain primes

- **Chinese term:** Sophie Germain 素数
- **Evidence:** PDF p.914-915; confidence `medium`

For instance, if P is of the form 2 Q + 1, where Q is also a prime (such numbers are called Sophie Germain primes), then it can be shown that for any a, exactly one of a and - a has the property that its Q th power is congruent to - 1 mod P, and this one is a primitive element.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.915 · `high`

$$
g^{m} \not\equiv
$$

- **Source transcription:** `gm̸≡`
- **Context:** g such that gP-1≡1 mod P, but gm̸≡1 mod P for any
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.915 · `high`

$$
g^{P - 1} \equiv
$$

- **Source transcription:** `gP-1≡`
- **Context:** g such that gP-1≡1 mod P, but gm̸≡1 mod P for any
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.915 · `high`

$$
m < P -1.
$$

- **Source transcription:** `m < P -1.`
- **Context:** primitive element g modulo P, which means a number g such that gP-1≡1 mod P, but gm̸≡1 mod P for any Alice then creates her own private key a, a number randomly chosen between 1 and P -1, and calculates
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.915 · `high`

$$
g_{a} = g^{a}
$$

- **Source transcription:** `ga = ga`
- **Context:** ga = gamod P and sends this to Bob.
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.915 · `high`

$$
g_{b} = g^{b}
$$

- **Source transcription:** `gb = gb`
- **Context:** 1 and P -1 and calculates and sends gb = gbmod P
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.914-915 · `medium`

For instance, if P is of the form 2 Q + 1, where Q is also a prime (such numbers are called Sophie Germain primes), then it can be shown that for any a, exactly one of a and - a has the property that its Q th power is congruent to - 1 mod P, and this one is a primitive element.


## Mathematical concept inventory

- **primitive element — primitive element** · PDF p.915
- **discrete logarithm problem — 离散 logarithm 问题** · PDF p.915
- **Diffie-Hellman problem — Diffie-Hellman 问题** · PDF p.915
- **Sophie Germain primes — Sophie Germain 素数** · PDF p.915

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
