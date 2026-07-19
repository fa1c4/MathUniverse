---
id: concept-zf-axioms
lang: en
name: Zermelo–Fraenkel Axioms
name_other: 策梅洛–弗兰克尔公理
name_cn: 策梅洛–弗兰克尔公理
name_en: Zermelo–Fraenkel Axioms
kind: concept
kind_label: Mathematical concept
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Zermelo–Fraenkel Axioms is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 现代集合论的标准公理系统；加上选择公理后记作 ZFC。
summary_en: Zermelo–Fraenkel Axioms is presented as a central concept associated with Foundations, Logic & Set Theory. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects: []
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: III.99
book_page: 314
book_page_end: 315
pdf_page: 337
pdf_page_end: 338
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#a78bfa'
keywords:
- 策梅洛–弗兰克尔公理
- Zermelo–Fraenkel Axioms
- III.99
- 基础、逻辑与集合
- Foundations, Logic & Set Theory
source_synopsis_en: Zermelo–Fraenkel Axioms is presented as a central concept associated with Foundations, Logic & Set Theory.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: e8b45415aa07e38524fd7bf7ee00e65446bf0580374ec9999a58f7e14bb073c1
source_character_count: null
content_path: en/foundations/concept-zf-axioms.md
relations:
- target: branch-foundations
  type: belongs_to
  label: belongs to
  note: Zermelo–Fraenkel Axioms belongs to Foundations, Logic & Set Theory.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-choice-axiom
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Zermelo–Fraenkel Axioms to The Axiom of Choice (III.1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 337
  count: 1
  evidence_en:
  - By convention, the ZF axioms do not include the axiom of choice [III.1]; when one does include the axiom of choice, the
    axioms are usually called the “ZFC
- target: section-field-logic-model-theory-1-languages-and-theories-60f0731
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Zermelo–Fraenkel Axioms to Languages and Theories (IV.23 §1); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 337
  count: 1
  evidence_en:
  - The ZF axioms are written in the language of firstorder logic [IV.23 §1]. So each axiom can mention variables (which are
    interpreted as ranging over all
- target: section-field-set-theory-3-1-the-axioms-of-zfc-6009b14
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Zermelo–Fraenkel Axioms to The Axioms of ZFC (IV.22 §3.1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 337
  count: 1
  evidence_en:
  - For a more detailed discussion of the ZF axioms see set theory [IV.22 §3.1].
math_content_version: 0.5.0
source_catalog_id: concept-zf-axioms
definition_count: 0
theory_statement_count: 5
formula_count: 1
concept_marker_count: 0
expanded_reference_count: 3
formula_confidence:
  high: 1
---

# Zermelo–Fraenkel Axioms

> 中文：**策梅洛–弗兰克尔公理**

## Overview

Zermelo–Fraenkel Axioms is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **III.99**
- Printed page: **314**
- PDF page: **337**

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **Foundations, Logic & Set Theory**: Zermelo–Fraenkel Axioms belongs to Foundations, Logic & Set Theory.
- **book cross-reference** → **Axiom of Choice**: The source explicitly points from Zermelo–Fraenkel Axioms to Axiom of Choice (1 aggregated occurrence).
- **book cross-reference** → **Languages and Theories**: The source explicitly points from Zermelo–Fraenkel Axioms to Languages and Theories (1 aggregated occurrence).
- **book cross-reference** → **The Axioms of ZFC**: The source explicitly points from Zermelo–Fraenkel Axioms to The Axioms of ZFC (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Zermelo-Fraenkel Axioms: complete mathematical theory card

> 中文: **策梅洛-弗兰克尔公理**

## Source and coverage

- **Source location:** III.99
- **Branch:** foundations
- **Definition statements:** 0
- **Theory statements:** 5
- **Formulae:** 1
- **Concept markers:** 0
- **Explicit references:** 3

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.337 · `high`

$$
(\forall x)(\forall y)(\exists z)(\forall t)(t \in z ⇐\Rightarrow t = x \text{or} t = y).
$$

- **Source transcription:** `(∀x)(∀y)(∃z)(∀t)(t ∈z ⇐⇒t = x or t = y).`
- **Context:** example, the pair-set axiom above would be formally written as By convention, the ZF axioms do not include the axiom of choice [III.1]; when one does include the
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Axiom · PDF p.337-338 · `high`

For example, there is an axiom that states that, given sets x and y, there exists a “pair set,” whose members are precisely x and y.

### T2. Axiom · PDF p.337-338 · `high`

So, for example, there is an axiom that says that every set has a power set (the set of all its subsets), and this axiom allows us to build up a huge collection of sets starting with just the empty set: one obtains the power set of the empty set, the power set of the power set of the empty set, and so on.

### T3. Axiom · PDF p.337-338 · `high`

So each axiom can mention variables (which are interpreted as ranging over all sets), as well as the usual logical operations, and also one “primitive relation,” namely membership.

### T4. Axiom · PDF p.337-338 · `high`

For example, the pair-set axiom above would be formally written as (∀ x)(∀ y)(∃ z)(∀ t)(t ∈ z ⇐⇒ t = x or t = y).

### T5. Axiom · PDF p.337-338 · `high`

By convention, the ZF axioms do not include the axiom of choice [III.1]; when one does include the axiom of choice, the axioms are usually called the “ZFC axioms.” For a more detailed discussion of the ZF axioms see set theory [IV.22 §3.1].


## Mathematical concept inventory

No distinct italic definition marker was detected.

## Expanded source cross-references

### R1. The Axiom of Choice (III.1)

- **Chinese title:** 选择公理
- **Graph node:** `concept-choice-axiom`
- **Occurrences:** 1
- **Evidence PDF pages:** 337
> By convention, the ZF axioms do not include the axiom of choice [III.1]; when one does include the axiom of choice, the axioms are usually called the “ZFC

### R2. The Axioms of ZFC (IV.22 §3.1)

- **Chinese title:** The Axioms of ZFC
- **Graph node:** `section-field-set-theory-3-1-the-axioms-of-zfc-6009b14`
- **Occurrences:** 1
- **Evidence PDF pages:** 337
> For a more detailed discussion of the ZF axioms see set theory [IV.22 §3.1].

### R3. Languages and Theories (IV.23 §1)

- **Chinese title:** Languages and Theories
- **Graph node:** `section-field-logic-model-theory-1-languages-and-theories-60f0731`
- **Occurrences:** 1
- **Evidence PDF pages:** 337
> The ZF axioms are written in the language of firstorder logic [IV.23 §1]. So each axiom can mention variables (which are interpreted as ranging over all


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
