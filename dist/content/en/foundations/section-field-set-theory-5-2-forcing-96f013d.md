---
id: section-field-set-theory-5-2-forcing-96f013d
lang: en
name: Forcing
name_other: 力迫法
name_cn: 力迫法
name_en: Forcing
kind: section
kind_label: Source section
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Forcing.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
summary_cn: 本节围绕“力迫法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Forcing.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- forcing extension
- equal
- arbitrary
- avoidable
- generic
- Cohen
- Cohen-generic extension
- of
- cofinality
- definable
- regular
- largecardinal axioms
- inaccessible
- proper forcing
- forcing axioms
- cardinal invariants
- class forcing
- partition calculus
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: IV.22 §5.2
book_page: 624
book_page_end: 627
pdf_page: 647
pdf_page_end: 650
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 力迫法
- Forcing
- IV.22 §5.2
- 集合论
- Set Theory
- forcing extension
- equal
- arbitrary
- avoidable
- generic
- Cohen
- Cohen-generic extension
- of
- cofinality
- definable
- regular
- largecardinal axioms
- inaccessible
- proper forcing
- forcing axioms
- cardinal invariants
- class forcing
- partition calculus
source_synopsis_en: ''
outline: []
parent: section-field-set-theory-5-the-continuum-hypothesis-b3eca48
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 8d9edb7ad96fcf3408cf4d8f1b9838378b8af9faa2030ddb6c773c333068bf60
source_character_count: 13954
content_path: en/foundations/section-field-set-theory-5-2-forcing-96f013d.md
relations:
- target: section-field-set-theory-5-the-continuum-hypothesis-b3eca48
  type: belongs_to
  label: belongs to
  note: Forcing is a source-section node nested under The Continuum Hypothesis.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-measures
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Forcing to Measures (III.55); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 650
  count: 1
  evidence_en:
  - vay constructed a model of ZF in which every set of real numbers is lebesgue measurable [III.55], thereby showing that
    AC is necessary for the existence of non-
- target: section-field-extremal-combinatorics-2-2-ramsey-theory-261d783
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Forcing to Ramsey Theory (IV.19 §2.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 650
  count: 1
  evidence_en:
  - ias proved the consistency of the infinitary form of ramsey’s theorem [IV.19 §2.2]; Saharon Shelah proved the undecidability
    of the Whitehead problem in group
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-5-2-forcing-96f013d
definition_count: 4
theory_statement_count: 6
formula_count: 17
concept_marker_count: 19
expanded_reference_count: 2
formula_confidence:
  high: 15
  medium: 2
---

# Forcing

> 中文：**力迫法**

## Overview

Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Forcing.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **IV.22 §5.2**
- Printed page: **624**
- PDF page: **647**
- Author: **Joan Bagaria**
- Parent article: **Set Theory** / 集合论

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **The Continuum Hypothesis**: Forcing is a source-section node nested under The Continuum Hypothesis.
- **book cross-reference** → **Measures**: The source explicitly points from Forcing to Measures (1 aggregated occurrence).
- **book cross-reference** → **Ramsey Theory**: The source explicitly points from Forcing to Ramsey Theory (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Forcing: complete mathematical theory card

> 中文: **Forcing**

## Source and coverage

- **Source location:** IV.22 §5.2
- **Branch:** foundations
- **Definition statements:** 4
- **Theory statements:** 6
- **Formulae:** 17
- **Concept markers:** 19
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.647-650; confidence `medium`

Now choose a bijection g from N to N 2 and let c(n) = 1 if and only if g(n) ∈ A.

### D2. avoidable

- **Chinese term:** avoidable
- **Evidence:** PDF p.647-650; confidence `high`

A real number c is called generic, or Cohen, over M if it avoids all avoidable properties that can be defined in M, that is, properties that can be defined by means of formulas that may mention sets in M.

### D3. Cohen-generic extension

- **Chinese term:** Cohen-generic extension
- **Evidence:** PDF p.647-650; confidence `high`

The model M[c] is called a Cohen-generic extension of M.

### D4. Cohen

- **Chinese term:** Cohen
- **Evidence:** PDF p.647-650; confidence `high`

These statements are by no means easy to prove, but very roughly what Cohen showed was that a formula ϕ is true in M[c] if and only if there is an initial segment p of c that “forces” ϕ to be true.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.648 · `high`

$$
A \subset \mathbb{N}^{2}
$$

- **Source transcription:** `A ⊂N2`
- **Context:** a bijection from N to α and define a subset A ⊂N2to be
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.648 · `high`

$$
{(m, n) \in \mathbb{N}^{2} : f(m) < f(n)}
$$

- **Source transcription:** `{(m, n) ∈N2: f(m) < f(n)}`
- **Context:** a bijection from N to α and define a subset A ⊂N2to be goes from a model M of ZFC to a forcing extension ing method is far more complex, both conceptually If g is sufficiently explicit (as it can easily be chosen to
- **Transcription note:** clean mathematical typography

### F3. definition · PDF p.648 · `high`

$$
c(n) = 1 \text{\text{if} \text{and} only \text{if}} g(n) \in A.
$$

- **Source transcription:** `c(n) = 1 if and only if g(n) ∈A.`
- **Context:** a bijection from N to α and define a subset A ⊂N2to be goes from a model M of ZFC to a forcing extension ing method is far more complex, both conceptually If g is sufficiently explicit (as it can easily be chosen to
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.648 · `high`

$$
L_{\alpha}(c)
$$

- **Source transcription:** `Lα(c)`
- **Context:** contain Lα(c), i.e., all sets that can be constructed in
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.648 · `high`

$$
M[c] = L_{\gamma}
$$

- **Source transcription:** `M[c] = Lγ`
- **Context:** model of ZFC, then we may end up with M[c] = Lγ for
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.648 · `medium`

$$
[0, 1]
$$

- **Source transcription:** `[0, 1]`
- **Context:** r as just the binary representation of a real in [0, 1]. In
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.648 · `high`

$$
M = L_{\alpha},
$$

- **Source transcription:** `M = Lα,`
- **Context:** out. The reason for this is that if, as before, M = Lα,
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.648 · `high`

$$
M[c] = L_{\alpha}(c)
$$

- **Source transcription:** `M[c] = Lα(c)`
- **Context:** and we want to ensure that M[c] = Lα(c) is still a
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.648 · `high`

$$
g(n) \in A.
$$

- **Source transcription:** `g(n) ∈A.`
- **Context:** 0 for some n such that g(n) ∈A.
- **Transcription note:** clean mathematical typography

### F10. inequality · PDF p.649 · `high`

$$
\langle c_{\alpha} : \alpha < \aleph ^{M}
$$

- **Source transcription:** `⟨cα : α < ℵM`
- **Context:** by ordinals less than ℵM 2. A generic object will be a 2⟩of Cohen reals over M, all different, and so CH is false in the generic extension
- **Transcription note:** clean mathematical typography

### F11. inequality · PDF p.649 · `high`

$$
M[\langle c_{\alpha} : \alpha < \aleph \frac{M}{2}\rangle ].
$$

- **Source transcription:** `M[⟨cα : α < ℵM2⟩].`
- **Context:** 2⟩of Cohen reals over M, all different, and so CH is false in the generic extension However, there is an important point that needs to be addressed. When we add the new real numbers to M,
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.649 · `high`

$$
L_{\alpha}(c).
$$

- **Source transcription:** `Lα(c).`
- **Context:** M were of the form Lα, then M[c] would just be Lα(c).
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.649 · `high`

$$
\langle c_{n} : n \in \mathbb{N}\rangle
$$

- **Source transcription:** `⟨cn : n ∈N⟩`
- **Context:** this by adding a countable collection ⟨cn : n ∈N⟩of
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.649 · `high`

$$
M[\langle c_{n} : n \in \mathbb{N}\rangle ]
$$

- **Source transcription:** `M[⟨cn : n ∈N⟩]`
- **Context:** M[⟨cn : n ∈N⟩] that contains all the ordinals and the
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.649 · `medium`

$$
M[c], c
$$

- **Source transcription:** `M[c], c`
- **Context:** ular, when we build L inside M[c], c does not belong to
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.649 · `high`

$$
A = {c_{n} : n \in \mathbb{N}}
$$

- **Source transcription:** `A = {cn : n ∈N}`
- **Context:** unordered set A = {cn : n ∈N}. Thus, N is just L(A), as
- **Transcription note:** clean mathematical typography

### F17. inequality · PDF p.650 · `high`

$$
\kappa > 2^{\aleph 0}
$$

- **Source transcription:** `κ > 2ℵ0`
- **Context:** κ > 2ℵ0, if each pair of elements of κ is painted either
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.647-650 · `high`

However, by the Löwenheim-Skolem theorem, every model M of ZFC has a countable submodel N that satisfies exactly the same sentences of the language of set theory as M.

### T2. Axiom · PDF p.647-650 · `high`

The reason for this is that if, as before, M = L α, and we want to ensure that M[c] = L α (c) is still a model of ZFC, then we do not want c to have any special property that would interfere in the construction of M[c] and cause some ZFC axiom not to hold any more.

### T3. Formula / identity · PDF p.647-650 · `medium`

These statements are by no means easy to prove, but very roughly what Cohen showed was that a formula ϕ is true in M[c] if and only if there is an initial segment p of c that “forces” ϕ to be true.

### T4. Formula / identity · PDF p.647-650 · `medium`

But since the whole sequence of c n s is generic over L, no formula can distinguish one of the c n s from another unless they appear as parameters in the formula.

### T5. Conjecture · PDF p.647-650 · `high`

He also constructed a model of ZFC where every definable set of real numbers is Lebesgue measurable; therefore, nonmeasurable sets, although they can be proved to exist (see the example in section 6.1 below), cannot be explicitly given; Solovay and Stanley Tennenbaum developed the theory of iterated forcing and used it to prove the consistency of Suslin’s hypothesis (see section 10 below); Adrian Mathias proved the consistency of the infinitary form of ramsey’s theorem [IV.19 §2.2]; Saharon Shelah proved the undecidability of the Whitehead problem in group theory; and Richard Laver proved the consistency of the Borel conjecture; to cite just a few remarkable examples from the 1970s.

### T6. Theory statement · PDF p.647-650 · `medium`

Another important development has been the use of class forcing by Anthony Dodd and Ronald Jensen for coding the universe into a single real number, which shows that, amazingly, one can always use forcing to turn any model M into a model of the form L(r) for some real number r.


## Mathematical concept inventory

- **forcing extension — 力迫 extension** · PDF p.648
- **equal — 相等** · PDF p.648
- **arbitrary — arbitrary** · PDF p.648
- **avoidable — avoidable** · PDF p.649
- **generic — generic** · PDF p.649
- **Cohen — Cohen** · PDF p.649
- **Cohen-generic extension — Cohen-generic extension** · PDF p.649
- **of — of** · PDF p.649
- **cofinality — cofinality** · PDF p.649
- **definable — definable** · PDF p.650
- **regular — regular** · PDF p.650
- **large- — 大** · PDF p.650
- **cardinal axioms — cardinal 公理** · PDF p.650
- **inaccessible — inaccessible** · PDF p.650
- **proper forcing — proper 力迫** · PDF p.650
- **forcing axioms — 力迫公理** · PDF p.650
- **cardinal invariants — cardinal 不变量** · PDF p.650
- **class forcing — class 力迫** · PDF p.650
- **partition calculus — partition calculus** · PDF p.650

## Expanded source cross-references

### R1. Measures (III.55)

- **Chinese title:** 测度
- **Graph node:** `concept-measures`
- **Occurrences:** 1
- **Evidence PDF pages:** 650
> vay constructed a model of ZF in which every set of real numbers is lebesgue measurable [III.55], thereby showing that AC is necessary for the existence of non-

### R2. Ramsey Theory (IV.19 §2.2)

- **Chinese title:** Ramsey Theory
- **Graph node:** `section-field-extremal-combinatorics-2-2-ramsey-theory-261d783`
- **Occurrences:** 1
- **Evidence PDF pages:** 650
> ias proved the consistency of the infinitary form of ramsey’s theorem [IV.19 §2.2]; Saharon Shelah proved the undecidability of the Whitehead problem in group


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
