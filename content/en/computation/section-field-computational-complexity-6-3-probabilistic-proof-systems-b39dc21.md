---
id: section-field-computational-complexity-6-3-probabilistic-proof-systems-b39dc21
lang: en
name: Probabilistic Proof Systems
name_other: 概率证明系统
name_cn: 概率证明系统
name_en: Probabilistic Proof Systems
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section organizes the proof strategy, supporting ideas, and mathematical
  dependencies for “Probabilistic Proof Systems.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“概率证明系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section organizes the proof strategy, supporting ideas, and mathematical
  dependencies for “Probabilistic Proof Systems.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- randomized
- probabilistic proof system
- anything
- Interactive Proof Systems
- non
- all
- randomness
- interaction
- space
- memory
- exponential
- are
- teaches
- interactive proof system
- but does
- not allow you to look at the rest of the map
- every
- nonexistence of an NP-proof that
- is in
- Zero-Knowledge Proof Systems
- any
- zeroknowledge proof system
- Probabilistically Checkable Proofs
- PCP system
- constant
- approximately
- exactly once
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §6.3
book_page: 596
book_page_end: 599
pdf_page: 619
pdf_page_end: 622
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 概率证明系统
- Probabilistic Proof Systems
- IV.20 §6.3
- 计算复杂性
- Computational Complexity
- randomized
- probabilistic proof system
- anything
- Interactive Proof Systems
- non
- all
- randomness
- interaction
- space
- memory
- exponential
- are
- teaches
- interactive proof system
- but does
- not allow you to look at the rest of the map
- every
- nonexistence of an NP-proof that
- is in
- Zero-Knowledge Proof Systems
- any
- zeroknowledge proof system
- Probabilistically Checkable Proofs
- PCP system
- constant
- approximately
- exactly once
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-6-randomized-computation-e94e90f
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2a273431c876eae1f9b6fa3f4b820f254b51787b8c224cdce48484a38240f284
source_character_count: 14127
content_path: en/computation/section-field-computational-complexity-6-3-probabilistic-proof-systems-b39dc21.md
relations:
- target: section-field-computational-complexity-6-randomized-computation-e94e90f
  type: belongs_to
  label: belongs to
  note: Probabilistic Proof Systems is a source-section node nested under Randomized Computation.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: application-information-transmission
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Probabilistic Proof Systems to Reliable Transmission of Information (VII.6); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 621
  count: 1
  evidence_en:
  - take will manifest itself in many different places. (This may remind you of error-correcting codes [VII.6]. There is indeed
    an important analogy here, and cross-
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-6-3-probabilistic-proof-systems-b39dc21
definition_count: 3
theory_statement_count: 8
formula_count: 7
concept_marker_count: 30
expanded_reference_count: 1
formula_confidence:
  low: 2
  high: 4
  medium: 1
---

# Probabilistic Proof Systems

> 中文：**概率证明系统**

## Overview

Within “Computational Complexity,” this section organizes the proof strategy, supporting ideas, and mathematical dependencies for “Probabilistic Proof Systems.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §6.3**
- Printed page: **596**
- PDF page: **619**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Randomized Computation**: Probabilistic Proof Systems is a source-section node nested under Randomized Computation.
- **book cross-reference** → **Reliable Transmission of Information**: The source explicitly points from Probabilistic Proof Systems to Reliable Transmission of Information (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Probabilistic Proof Systems: complete mathematical theory card

> 中文: **Probabilistic Proof Systems**

## Source and coverage

- **Source location:** IV.20 §6.3
- **Branch:** computation
- **Definition statements:** 3
- **Theory statements:** 8
- **Formulae:** 7
- **Concept markers:** 30
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. are

- **Chinese term:** 是
- **Evidence:** PDF p.619-622; confidence `medium`

Branches of Mathematics in NP are those with the following property: there is a polynomial-time algorithm M such that x belongs to S if and only if there exists a string y of length polynomial in x with M(x, y) = 1.

### D2. PCP system

- **Chinese term:** PCP 系统
- **Evidence:** PDF p.619-622; confidence `high`

There is indeed an important analogy here, and crossfertilization between the two areas has been very significant.) Such a robust proof system is called a PCP, which stands for “probabilistically checkable proof.” Loosely speaking, a PCP system for a set S consists of a probabilistic polynomial-time verifier who has access to individual bits in a string that represents the (alleged) proof.

### D3. PCP system

- **Chinese term:** PCP 系统
- **Evidence:** PDF p.619-622; confidence `high`

Here we take advantage of the fact that PCP systems are defined to be error free when x ∈ S and the fact that the verifier in the PCP theorem uses only a logarithmic number of coin tosses, so one can efficiently check all possible outcomes.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.619 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
M(x, y) =
```

- **Source transcription:** `M(x, y) =`
- **Context:** nomial in x with M(x, y) = 1. In other words, we can
- **Transcription note:** expression appears truncated

### F2. equation-or-identity · PDF p.620 · `high`

$$
IP = PSPACE.
$$

- **Source transcription:** `IP = PSPACE.`
- **Context:** have interactive proofs. prover can determine which and thereby get the right answer. But if G and H are isomorphic, then the prover has no way of knowing which graph has been permuted,
- **Transcription note:** clean mathematical typography

### F3. probability · PDF p.620 · `high`

$$
-2^{- k}
$$

- **Source transcription:** `-2-k`
- **Context:** isomorphic, then with probability 1-2-kthe prover will
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.620 · `high`

$$
x \notin S
$$

- **Source transcription:** `x ̸∈S`
- **Context:** that can be used to demonstrate that x ̸∈S. It works
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.621 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
P \ne NP).
```

- **Source transcription:** `P ≠NP).`
- **Context:** plexity theory: it allows us to prove that several natural approximation problems are hard (assuming that For example, suppose we are given n linear equations over the two-element field F2. If we choose random val-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.621 · `medium`

$$
P \ne NP
$$

- **Source transcription:** `P ≠NP`
- **Context:** turns out that if P ≠NP then there is no polynomial-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. probability · PDF p.622 · `high`

$$
((1 -p)p)^{- 1}
$$

- **Source transcription:** `((1 -p)p)-1`
- **Context:** fect coin toss by tossing the biased coin an expected proof that x ∈S, which is presented as a string y, there is a certain probability that the verifier accepts A more challenging setting arises if you are given n
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.619-622 · `medium`

The first shows that we can use it to prove many more theorems, the second that we can do so without revealing anything in our proof, and the third that alleged proofs can be written in such a way that verifiers need only look at a tiny handful of bits in order to decide whether they are correct.

### T2. Formula / identity · PDF p.619-622 · `medium`

Similarly, a “zero-knowledge proof” that a certain formula is satisfiable should not reveal a satisfying assignment, or even any partial information (such as the truth value of one of the variables), or irrelevant information that is hard to compute (such as how to factorize an integer that happens to be encoded by the formula).

### T3. Theorem · PDF p.619-622 · `high`

Obviously, if the verifier can determine the answer with no help, then the theorem has a trivial zero-knowledge proof, in which the prover does nothing at all.

### T4. Theorem · PDF p.619-622 · `high`

More generally, we have the following theorem.

### T5. Theorem · PDF p.619-622 · `high`

This theorem has a dramatic effect on the design of cryptographic protocols (see section 7.2).

### T6. Theorem · PDF p.619-622 · `high`

13 On top of its direct conceptual appeal, the PCP theorem (and its variants) has a major application to complexity theory: it allows us to prove that several natural approximation problems are hard (assuming that P ≠ NP).

### T7. Theorem · PDF p.619-622 · `high`

Here we take advantage of the fact that PCP systems are defined to be error free when x ∈ S and the fact that the verifier in the PCP theorem uses only a logarithmic number of coin tosses, so one can efficiently check all possible outcomes.

### T8. Theorem · PDF p.619-622 · `high`

Hence, if S is an NP-complete decision problem, the PCP theorem implies that this optimization problem is NP-hard (that is, at least as hard as any problem in NP).


## Mathematical concept inventory

- **randomized — randomized** · PDF p.619
- **probabilistic proof system — 概率证明系统** · PDF p.619
- **anything — anything** · PDF p.619
- **Interactive Proof Systems — Interactive 证明系统** · PDF p.619
- **non — non** · PDF p.619
- **all — 所有** · PDF p.619
- **random- — 随机** · PDF p.619
- **ness — ness** · PDF p.619
- **interaction — interaction** · PDF p.619
- **space — 空间** · PDF p.620
- **memory — memory** · PDF p.620
- **exponential — exponential** · PDF p.620
- **are — 是** · PDF p.620
- **teaches — teaches** · PDF p.620
- **interactive proof system — interactive 证明系统** · PDF p.620
- **but does — but 会** · PDF p.620
- **not allow you to look at the rest of the map — 映射的非 allow you look 在 rest** · PDF p.620
- **every — every** · PDF p.620
- **nonexistence of an NP-proof that — NP-proof 该的nonexistence** · PDF p.620
- **is in — 是** · PDF p.620
- **Zero-Knowledge Proof Systems — Zero-Knowledge 证明系统** · PDF p.620
- **any — any** · PDF p.621
- **zero- — zero** · PDF p.621
- **knowledge proof system — knowledge 证明系统** · PDF p.621
- **Probabilistically Checkable Proofs — Probabilistically Checkable 证明** · PDF p.621
- **PCP system — PCP 系统** · PDF p.621
- **constant — constant** · PDF p.621
- **approx- — approx** · PDF p.622
- **imately — imately** · PDF p.622
- **exactly once — exactly once** · PDF p.622

## Expanded source cross-references

### R1. Reliable Transmission of Information (VII.6)

- **Chinese title:** 可靠信息传输
- **Graph node:** `application-information-transmission`
- **Occurrences:** 1
- **Evidence PDF pages:** 621
> take will manifest itself in many different places. (This may remind you of error-correcting codes [VII.6]. There is indeed an important analogy here, and cross-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
