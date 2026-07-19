---
id: section-field-set-theory-3-2-formulas-and-models-b19bb7b
lang: en
name: Formulas and Models
name_other: 公式与模型
name_cn: 公式与模型
name_en: Formulas and Models
kind: section
kind_label: Source section
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Formulas and Models.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“公式与模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Formulas and Models.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- parameters
- definable with parameters
- in
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: IV.22 §3.2
book_page: 621
book_page_end: 622
pdf_page: 644
pdf_page_end: 645
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 公式与模型
- Formulas and Models
- IV.22 §3.2
- 集合论
- Set Theory
- parameters
- definable with parameters
- in
source_synopsis_en: ''
outline: []
parent: section-field-set-theory-3-the-universe-of-all-sets-5098705
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0360df9b044183fb993657189a680e1dcc64eabc0d8a360760c677e0d7840bf7
source_character_count: 5630
content_path: en/foundations/section-field-set-theory-3-2-formulas-and-models-b19bb7b.md
relations:
- target: section-field-set-theory-3-the-universe-of-all-sets-5098705
  type: belongs_to
  label: belongs to
  note: Formulas and Models is a source-section node nested under The Universe of All Sets.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-logic-model-theory-1-languages-and-theories-60f0731
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Formulas and Models to Languages and Theories (IV.23 §1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 644
  count: 1
  evidence_en:
  - of formal languages, see logic and model theory [IV.23 §1].) Conversely, any formula of the formal language can
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-3-2-formulas-and-models-b19bb7b
definition_count: 4
theory_statement_count: 16
formula_count: 3
concept_marker_count: 3
expanded_reference_count: 1
formula_confidence:
  high: 3
---

# Formulas and Models

> 中文：**公式与模型**

## Overview

Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Formulas and Models.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **IV.22 §3.2**
- Printed page: **621**
- PDF page: **644**
- Author: **Joan Bagaria**
- Parent article: **Set Theory** / 集合论

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **The Universe of All Sets**: Formulas and Models is a source-section node nested under The Universe of All Sets.
- **book cross-reference** → **Languages and Theories**: The source explicitly points from Formulas and Models to Languages and Theories (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Formulas and Models: complete mathematical theory card

> 中文: **Formulas and Models**

## Source and coverage

- **Source location:** IV.22 §3.2
- **Branch:** foundations
- **Definition statements:** 4
- **Theory statements:** 16
- **Formulae:** 3
- **Concept markers:** 3
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.644-645; confidence `medium`

The symbols of first-order logic are variables such as x, y, z,...; the quantifiers “ ∀ ” (for all) and “ ∃ ” (there exists); the logical connectives “ ¬ ” (not), “ ∧ ” (and), “ ∨ ” (or), “ → ” (if …, then …), and “ ↔ ” (if and only if); the equality symbol “ = ”; and parentheses.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.644-645; confidence `medium`

This reads as: for every set x and every set y, if every set z belongs to x if and only if it belongs to y (i.e., if x and y have the same elements), then x and y are equal.

### D3. in

- **Chinese term:** in
- **Evidence:** PDF p.644-645; confidence `medium`

Usually, by “true” we mean “true in the universe V of all sets,” but it also makes sense to ask about the truth or falsity of a formula in any structure of the form ⟨ M, E ⟩, where E is a binary relation on M.

### D4. definable with parameters

- **Chinese term:** definable parameters
- **Evidence:** PDF p.644-645; confidence `high`

For example, the function-class that, for a fixed set b, takes each set a to the set a ∩ b is defined by the formula ∀ z(z ∈ y ↔ z ∈ x ∧ z ∈ b), which depends on the set b : we call b a parameter and we say that the function-class is definable with parameters.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.644 · `high`

$$
\forall x\forall y(\forall z(z \in x \leftrightarrow z \in y) \to x = y).
$$

- **Source transcription:** `∀x∀y(∀z(z ∈x ↔z ∈y) →x = y).`
- **Context:** axioms, to the well-ordering principle. Formulas and Models
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.645 · `high`

$$
\forall z(z \in y \leftrightarrow z \in x \land z \in b)
$$

- **Source transcription:** `∀z(z ∈y ↔z ∈x ∧z ∈b)`
- **Context:** classes. For example, the function-class that, for a fixed set b, takes each set a to the set a ∩b is defined by the on the set b: we call b a parameter and we say that the function-class is definable with parameters. More
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.645 · `high`

$$
M = \langle M, E\rangle
$$

- **Source transcription:** `M = ⟨M, E⟩`
- **Context:** able model. More precisely, given any model M = ⟨M, E⟩
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Axiom · PDF p.644-645 · `high`

Here is how the axiom of extensionality is expressed in this language: ∀ x ∀ y(∀ z(z ∈ x ↔ z ∈ y) → x = y).

### T2. Formula / identity · PDF p.644-645 · `medium`

It is an example of a formula in our language.

### T3. Formula / identity · PDF p.644-645 · `medium`

(For another discussion of formal languages, see logic and model theory [IV.23 §1].) Conversely, any formula of the formal language can be interpreted as a sentence (in English) about sets, and it makes sense to ask whether the interpreted sentence is true or not.

### T4. Formula / identity · PDF p.644-645 · `medium`

Usually, by “true” we mean “true in the universe V of all sets,” but it also makes sense to ask about the truth or falsity of a formula in any structure of the form ⟨ M, E ⟩, where E is a binary relation on M.

### T5. Axiom · PDF p.644-645 · `high`

For example, the formula ∀ x ∃ y x ∈ y is true in all models ⟨ M, E ⟩ of ZFC, while the formula ∃ x ∀ y y ∈ x is false (because of the axiom of regularity).

### T6. Axiom · PDF p.644-645 · `medium`

Any formula that can be deduced from the axioms of ZFC is true in all models of ZFC.

### T7. Formula / identity · PDF p.644-645 · `medium`

Once we have defined what a formula is, we are in a position to make many statements precise that would otherwise not be.

### T8. Axiom · PDF p.644-645 · `high`

For example, the axiom of replacement involves the notion of a function-class.

### T9. Formula / identity · PDF p.644-645 · `medium`

For example, the operation that takes each set a to the singleton {a} is definable, and this depends on the fact that the statement y = {x} can be expressed by the formula ∀ z(z ∈ y ↔ z = x).

### T10. Formula / identity · PDF p.644-645 · `medium`

For example, the function-class that, for a fixed set b, takes each set a to the set a ∩ b is defined by the formula ∀ z(z ∈ y ↔ z ∈ x ∧ z ∈ b), which depends on the set b : we call b a parameter and we say that the function-class is definable with parameters.

### T11. Formula / identity · PDF p.644-645 · `medium`

More generally, a function-class is a function on sets given by a formula.

### T12. Axiom · PDF p.644-645 · `high`

Since the axiom of replacement is a statement about all function-classes, it is not in fact a single axiom but rather an “axiom scheme,” consisting of one axiom for each function-class.

### T13. Theorem · PDF p.644-645 · `high`

An important consequence of the fact that ZFC can be formalized in first-order logic is that it is subject to a remarkable theorem of Löwenheim and Skolem.

### T14. Theorem · PDF p.644-645 · `high`

The Löwenheim-Skolem theorem is a general result about first-order formal languages; in the particular case of ZFC, it says that if ZFC has a model, then it has a countable model.

### T15. Theorem · PDF p.644-645 · `high`

Does the theorem not lead to a contradiction and therefore imply that there are no models of ZFC?

### T16. Theorem · PDF p.644-645 · `high`

Branches of Mathematics or even some set M, and therefore by the Löwenheim- Skolem theorem also some countable set M, which is a model of ZFC.


## Mathematical concept inventory

- **parameters — parameters** · PDF p.645
- **definable with parameters — definable parameters** · PDF p.645
- **in — in** · PDF p.645

## Expanded source cross-references

### R1. Languages and Theories (IV.23 §1)

- **Chinese title:** Languages and Theories
- **Graph node:** `section-field-logic-model-theory-1-languages-and-theories-60f0731`
- **Occurrences:** 1
- **Evidence PDF pages:** 644
> of formal languages, see logic and model theory [IV.23 §1].) Conversely, any formula of the formal language can


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
