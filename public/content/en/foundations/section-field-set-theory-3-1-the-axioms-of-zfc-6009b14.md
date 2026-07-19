---
id: section-field-set-theory-3-1-the-axioms-of-zfc-6009b14
lang: en
name: The Axioms of ZFC
name_other: ZFC 公理
name_cn: ZFC 公理
name_en: The Axioms of ZFC
kind: section
kind_label: Source section
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “The Axioms of ZFC.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“ZFC 公理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “The Axioms of ZFC.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- functionclass
- pairing axiom
- axiom of separation
- definable property
- axiom
- of foundation
- models of ZFC
- first-order logic for sets
- variables
- quantifiers
- logical connectives
- for sets
- formula
- atomic formulas
- if and only if
- is an ordinal and
- rank
- function-class
- a pair ⟨ M
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: IV.22 §3.1
book_page: 620
book_page_end: 621
pdf_page: 643
pdf_page_end: 644
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- ZFC 公理
- The Axioms of ZFC
- IV.22 §3.1
- 集合论
- Set Theory
- functionclass
- pairing axiom
- axiom of separation
- definable property
- axiom
- of foundation
- models of ZFC
- first-order logic for sets
- variables
- quantifiers
- logical connectives
- for sets
- formula
- atomic formulas
- if and only if
- is an ordinal and
- rank
- function-class
- a pair ⟨ M
source_synopsis_en: ''
outline: []
parent: section-field-set-theory-3-the-universe-of-all-sets-5098705
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4506ee50e95c65bb98a4334b20a34cdbdfa4c5cc1c0dfb6662c508cd4b994109
source_character_count: 6094
content_path: en/foundations/section-field-set-theory-3-1-the-axioms-of-zfc-6009b14.md
relations:
- target: section-field-set-theory-3-the-universe-of-all-sets-5098705
  type: belongs_to
  label: belongs to
  note: The Axioms of ZFC is a source-section node nested under The Universe of All Sets.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Axioms of ZFC to Fields (I.3 §2.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 643
  count: 1
  evidence_en:
  - 'tion of axioms for algebraic structures, e.g., the axioms for groups [I.3 §2.1], or fields [I.3 §2.2]: in both cases
    they give rules for creating new objects from old ones,'
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Axioms of ZFC to Groups (I.3 §2.1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 643
  count: 1
  evidence_en:
  - 'tion of axioms for algebraic structures, e.g., the axioms for groups [I.3 §2.1], or fields [I.3 §2.2]: in both cases
    they give rules for creating new objects from old ones,'
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-3-1-the-axioms-of-zfc-6009b14
definition_count: 8
theory_statement_count: 22
formula_count: 19
concept_marker_count: 21
expanded_reference_count: 2
formula_confidence:
  medium: 2
  low: 3
  high: 14
---

# The Axioms of ZFC

> 中文：**ZFC 公理**

## Overview

Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Axioms of ZFC.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **IV.22 §3.1**
- Printed page: **620**
- PDF page: **643**
- Author: **Joan Bagaria**
- Parent article: **Set Theory** / 集合论

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **The Universe of All Sets**: The Axioms of ZFC is a source-section node nested under The Universe of All Sets.
- **book cross-reference** → **Fields**: The source explicitly points from The Axioms of ZFC to Fields (1 aggregated occurrence).
- **book cross-reference** → **Groups**: The source explicitly points from The Axioms of ZFC to Groups (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Axioms of ZFC: complete mathematical theory card

> 中文: **The Axioms of ZFC**

## Source and coverage

- **Source location:** IV.22 §3.1
- **Branch:** foundations
- **Definition statements:** 8
- **Theory statements:** 22
- **Formulae:** 19
- **Concept markers:** 21
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. models of ZFC

- **Chinese term:** ZFC的模型
- **Evidence:** PDF p.643-644; confidence `medium`

These are called models of ZFC.

### D2. models of ZFC

- **Chinese term:** ZFC的模型
- **Evidence:** PDF p.643-644; confidence `medium`

Since, for reasons to be explained below, models of ZFC are x whose not easy to come by, one is also interested in models of fragments of ZFC: that is, of axiom systems A that consist of just some of the axioms of ZFC.

### D3. a pair ⟨ M

- **Chinese term:** pair ⟨ M
- **Evidence:** PDF p.643-644; confidence `high`

A model of a fragment A of ZFC is defined to be a pair ⟨ M, E ⟩, where M is a nonempty set and E is a binary relation on M, IV.22.

### D4. if and only if

- **Chinese term:** if与only if
- **Evidence:** PDF p.643-644; confidence `medium`

For example, if A includes the union axiom, then for every element x of M there must be an element y of M such that zEy if and only if there exists w such that zEw and wEx.

### D5. if and only if

- **Chinese term:** if与only if
- **Evidence:** PDF p.643-644; confidence `medium`

For example, take the pair ⟨ N, E ⟩, where mEn if and only if the m th digit (counting from right to left) in the binary expansion of n is 1.

### D6. is an ordinal and

- **Chinese term:** 是 ordinal与
- **Evidence:** PDF p.643-644; confidence `high`

To see this, consider the function defined by F(x) = y if and only if x is an ordinal and y = V x.

### D7. Definition 7

- **Chinese term:** Definition 7
- **Evidence:** PDF p.643-644; confidence `medium`

The range of F restricted to λ then consists of all V β with β < λ.

### D8. rank

- **Chinese term:** rank
- **Evidence:** PDF p.643-644; confidence `high`

This α is called the rank of X and it marks the stage of the cumulative hierarchy where X was formed.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.643 · `medium`

$$
{A, B}
$$

- **Source transcription:** `{A, B}`
- **Context:** the set {A, B} exists. In particular, {A} exists. Apply-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.643 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
y = {\phi (u) :
```

- **Source transcription:** `y = {φ(u) :`
- **Context:** class1restricted to x, then there is a set y = {φ(u) :
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.643 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u \in x}.
```

- **Source transcription:** `u ∈x}.`
- **Context:** (iv) Replacement. If x is a set and φ is a functionclass1restricted to x, then there is a set y = {φ(u) : " (v) Union. For every set x, there is a set
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. mathematical-expression · PDF p.644 · `high`

$$
\langle V_{\omega}, \in \rangle
$$

- **Source transcription:** `⟨Vω, ∈⟩`
- **Context:** The set ⟨Vω, ∈⟩is a model of all the axioms of ZFC
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.644 · `high`

$$
\langle V_{\omega + \omega}, \in \rangle
$$

- **Source transcription:** `⟨Vω+ω, ∈⟩`
- **Context:** except infinity, and ⟨Vω+ω, ∈⟩is a model of ZFC except
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.644 · `high`

$$
V_{\omega + \omega + 1}
$$

- **Source transcription:** `Vω+ω+1`
- **Context:** equal ω+n. The range of φ belongs to Vω+ω+1 but not
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.644 · `high`

$$
V_{\omega + \omega}
$$

- **Source transcription:** `Vω+ω`
- **Context:** to Vω+ω because the ordinal ω + ω does not belong to
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.644 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
V_{\omega + n} .)
```

- **Source transcription:** `Vω+n.)`
- **Context:** any set Vω+n and Vω+ω is the union of the sets Vω+n.)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.644 · `high`

$$
V_{\omega + n}
$$

- **Source transcription:** `Vω+n`
- **Context:** any set Vω+n and Vω+ω is the union of the sets Vω+n.)
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.644 · `medium`

$$
\neg \varphi, (\varphi \land \psi ), (\varphi \lor \psi ),
$$

- **Source transcription:** `¬ϕ, (ϕ ∧ψ), (ϕ ∨ψ),`
- **Context:** and ψ are formulas, then so are ¬ϕ, (ϕ ∧ψ), (ϕ ∨ψ),
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.644 · `high`

$$
(\varphi \to \psi ), (\varphi \leftrightarrow \psi ), \forall x\varphi, \text{and} \exists x\varphi
$$

- **Source transcription:** `(ϕ →ψ), (ϕ ↔ψ), ∀xϕ, and ∃xϕ`
- **Context:** and ψ are formulas, then so are ¬ϕ, (ϕ ∧ψ), (ϕ ∨ψ), The other way of thinking of the ZFC axioms is that they tell us how to build up the hierarchy of the Vαs. are the formal counterpart of sentences in English (or
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.644 · `high`

$$
V_{\alpha + 1}
$$

- **Source transcription:** `Vα+1`
- **Context:** set axiom is what we use to get from Vα to Vα+1. The
- **Transcription note:** clean mathematical typography

### F13. definition · PDF p.644 · `high`

$$
F(x) = y
$$

- **Source transcription:** `F(x) = y`
- **Context:** sider the function defined by F(x) = y if and only if
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.644 · `high`

$$
y = V_{x}
$$

- **Source transcription:** `y = Vx`
- **Context:** x is an ordinal and y = Vx. The range of F restricted
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.644 · `high`

$$
\forall x\exists y x \in y
$$

- **Source transcription:** `∀x∃y x ∈y`
- **Context:** For example, the formula ∀x∃y x ∈y is true in all
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.644 · `high`

$$
\exists x\forall y y \in x
$$

- **Source transcription:** `∃x∀y y ∈x`
- **Context:** models ⟨M, E⟩of ZFC, while the formula ∃x∀y y ∈x is
- **Transcription note:** clean mathematical typography

### F17. definition · PDF p.644 · `high`

$$
X \in V_{\alpha + 1}
$$

- **Source transcription:** `X ∈Vα+1`
- **Context:** there is a first α such that X ∈Vα+1. This α is called the
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.644 · `high`

$$
y = {x}
$$

- **Source transcription:** `y = {x}`
- **Context:** depends on the fact that the statement y = {x} can
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.644 · `high`

$$
\forall z(z \in y \leftrightarrow z = x)
$$

- **Source transcription:** `∀z(z ∈y ↔z = x)`
- **Context:** be expressed by the formula ∀z(z ∈y ↔z = x). It is
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Axiom · PDF p.643-644 · `high`

Usually a further axiom appears on this list, called the pairing axiom.

### T2. Theory statement · PDF p.643-644 · `medium`

It asserts that for any two sets A and B the set {A, B} exists.

### T3. Axiom · PDF p.643-644 · `high`

Applying the union axiom to the set {A, B} one then gets the union A ∪ B of A and B.

### T4. Axiom · PDF p.643-644 · `high`

Another important axiom that appeared in Zermelo’s original list, one that is both natural and very useful, is the axiom of separation.

### T5. Theory statement · PDF p.643-644 · `medium`

It states that for every set A and every definable property P, the set of elements of A that have the property P is also a set.

### T6. Axiom · PDF p.643-644 · `high`

But this axiom is a consequence of the axiom of replacement, so there is no need to include it in the list.

### T7. Axiom · PDF p.643-644 · `high`

Using the axiom of separation one can easily prove the existence of the empty set ∅, as well as the intersection A ∩ B and difference A - B of any two sets A and B.

### T8. Axiom · PDF p.643-644 · `high`

The axiom of regularity is also known as the axiom of foundation and it is usually stated as follows: every nonempty set X has an ∈ -minimal element, i.e., an element that no element of X belongs to.

### T9. Axiom · PDF p.643-644 · `high`

We chose the formulation in terms of the V α s to stress the fact that this is a natural axiom based on the construction of the universe of all sets.

### T10. Axiom · PDF p.643-644 · `high`

Since, for reasons to be explained below, models of ZFC are x whose not easy to come by, one is also interested in models of fragments of ZFC: that is, of axiom systems A that consist of just some of the axioms of ZFC.

### T11. Axiom · PDF p.643-644 · `high`

For example, if A includes the union axiom, then for every element x of M there must be an element y of M such that zEy if and only if there exists w such that zEw and wEx.

### T12. Axiom · PDF p.643-644 · `high`

(If we replaced E by ∈ and “element of M ” by “set” in the last sentence, then we would recover the usual union axiom.) The set ⟨ V ω, ∈⟩ is a model of all the axioms of ZFC except infinity, and ⟨ V ω + ω, ∈⟩ is a model of ZFC except replacement.

### T13. Axiom · PDF p.643-644 · `high`

This is a model of ZFC without the axiom of infinity, as the reader may care to check.

### T14. Axiom · PDF p.643-644 · `high`

Axiom (i), the axiom of extensionality, states that a set is something entirely determined by its elements.

### T15. Axiom · PDF p.643-644 · `high`

The powerset axiom is what we use to get from V α to V α + 1.

### T16. Axiom · PDF p.643-644 · `high`

The axiom of infinity allows the construction to go into the transfinite.

### T17. Axiom · PDF p.643-644 · `high`

Indeed, in the context of the other ZFC axioms, this axiom is equivalent to the assertion that ω exists.

### T18. Axiom · PDF p.643-644 · `high`

The axiom of replacement is used to continue the construction of V at limit stages λ.

### T19. Axiom · PDF p.643-644 · `high`

By the axiom of replacement these sets form a set.

### T20. Axiom · PDF p.643-644 · `high`

Now, by an application of the union axiom to this set one obtains V λ.

### T21. Axiom · PDF p.643-644 · `high`

Finally, the axiom of regularity states that all sets are obtained in this way: that is, the universe of all sets is precisely V.

### T22. Axiom · PDF p.643-644 · `high`

The axiom of choice is equivalent, in the context of the other ZFC axioms, to the well-ordering principle.


## Mathematical concept inventory

- **function- — 函数** · PDF p.643
- **class — class** · PDF p.643
- **pairing axiom — pairing axiom** · PDF p.643
- **axiom of separation — separation的axiom** · PDF p.643
- **definable property — definable 性质** · PDF p.643
- **axiom — 公理** · PDF p.643
- **of foundation — foundation** · PDF p.643
- **models of ZFC — ZFC的模型** · PDF p.643
- **first-order logic for sets — 集合的first-order 逻辑** · PDF p.644
- **variables — 变量** · PDF p.644
- **quantifiers — 量词** · PDF p.644
- **logical connec- — 逻辑 connec** · PDF p.644
- **tives — tives** · PDF p.644
- **for sets — 集合** · PDF p.644
- **formula — 公式** · PDF p.644
- **atomic formulas — atomic 公式** · PDF p.644
- **if and only if — if与only if** · PDF p.644
- **is an ordinal and — 是 ordinal与** · PDF p.644
- **rank — rank** · PDF p.644
- **function-class — function-class** · PDF p.644
- **a pair ⟨ M — pair ⟨ M** · PDF p.643

## Expanded source cross-references

### R1. Groups (I.3 §2.1)

- **Chinese title:** Groups
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **Occurrences:** 1
- **Evidence PDF pages:** 643
> tion of axioms for algebraic structures, e.g., the axioms for groups [I.3 §2.1], or fields [I.3 §2.2]: in both cases they give rules for creating new objects from old ones,

### R2. Fields (I.3 §2.2)

- **Chinese title:** Fields
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f`
- **Occurrences:** 1
- **Evidence PDF pages:** 643
> tion of axioms for algebraic structures, e.g., the axioms for groups [I.3 §2.1], or fields [I.3 §2.2]: in both cases they give rules for creating new objects from old ones,


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
