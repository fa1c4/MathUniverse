---
id: section-field-computational-complexity-5-3-proof-complexity-af4ee96
lang: en
name: Proof Complexity
name_other: 证明复杂性
name_cn: 证明复杂性
name_en: Proof Complexity
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section organizes the proof strategy, supporting ideas, and mathematical
  dependencies for “Proof Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“证明复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section organizes the proof strategy, supporting ideas, and mathematical
  dependencies for “Proof Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- propositional formula
- tautology
- every
- first
- propositional
- proof system
- proof
- total length of the alleged theorem and
- length of the alleged theorem
- refutation
- are
- fails
- existence
- deduction
- rules
- Frege system
- cut rule
- Logical Proof Systems
- resolution
- automated theorem provers
- resolution rule
- Algebraic Proof Systems
- conjunctive normal form
- polynomial calculus
- Geometric Proof Systems
- combinatorial optimization
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §5.3
book_page: 591
book_page_end: 595
pdf_page: 614
pdf_page_end: 618
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 证明复杂性
- Proof Complexity
- IV.20 §5.3
- 计算复杂性
- Computational Complexity
- propositional formula
- tautology
- every
- first
- propositional
- proof system
- proof
- total length of the alleged theorem and
- length of the alleged theorem
- refutation
- are
- fails
- existence
- deduction
- rules
- Frege system
- cut rule
- Logical Proof Systems
- resolution
- automated theorem provers
- resolution rule
- Algebraic Proof Systems
- conjunctive normal form
- polynomial calculus
- Geometric Proof Systems
- combinatorial optimization
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-5-lower-bounds-94141b4
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4988f7a68ae1310c5279e40ce99b67e1c768a61554c0d358387c350c93736057
source_character_count: 16582
content_path: en/computation/section-field-computational-complexity-5-3-proof-complexity-af4ee96.md
relations:
- target: section-field-computational-complexity-5-lower-bounds-94141b4
  type: belongs_to
  label: belongs to
  note: Proof Complexity is a source-section node nested under Lower Bounds.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-core-axiom-2-2-functions-2e3888a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Proof Complexity to Functions (I.2 §2.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 615
  count: 1
  evidence_en:
  - '[I.2 §2.2] f from a finite set X to a smaller finite set Y . Let us reformulate this theorem and then discuss'
- target: result-godel
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Proof Complexity to Gödel’s Theorem (V.15); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 615
  count: 1
  evidence_en:
  - '[VI.92] famously proved in his incompleteness theorem [V.15]. However, we are considering just propositional formulas
    with finite proofs, and for these there'
- target: result-nullstellensatz
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Proof Complexity to Hilbert’s Nullstellensatz (V.17); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 617
  count: 1
  evidence_en:
  - A famous theorem known as hilbert’s nullstellensatz [V.17] tells us that the answer is yes. It states that if f 1 , f
    2 , . . . , f n are polynomials (with any number of
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-5-3-proof-complexity-af4ee96
definition_count: 11
theory_statement_count: 26
formula_count: 24
concept_marker_count: 29
expanded_reference_count: 3
formula_confidence:
  low: 8
  high: 14
  medium: 2
---

# Proof Complexity

> 中文：**证明复杂性**

## Overview

Within “Computational Complexity,” this section organizes the proof strategy, supporting ideas, and mathematical dependencies for “Proof Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §5.3**
- Printed page: **591**
- PDF page: **614**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Lower Bounds**: Proof Complexity is a source-section node nested under Lower Bounds.
- **book cross-reference** → **Functions**: The source explicitly points from Proof Complexity to Functions (1 aggregated occurrence).
- **book cross-reference** → **Gödel's Theorem**: The source explicitly points from Proof Complexity to Gödel's Theorem (1 aggregated occurrence).
- **book cross-reference** → **Hilbert's Nullstellensatz**: The source explicitly points from Proof Complexity to Hilbert's Nullstellensatz (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Proof Complexity: complete mathematical theory card

> 中文: **Proof Complexity**

## Source and coverage

- **Source location:** IV.20 §5.3
- **Branch:** computation
- **Definition statements:** 11
- **Theory statements:** 26
- **Formulae:** 24
- **Concept markers:** 29
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.614-618; confidence `medium`

This can be used to describe a hypothetical mapping if we interpret x ij = 1 to mean that the i th pigeon is placed in the j th hole.

### D2. propositional

- **Chinese term:** propositional
- **Evidence:** PDF p.614-618; confidence `medium`

A (propositional) proof system is a polynomial-time Turing machine M with the property that T is a tautology if and only if there exists a (“ proof ”) π such that M(π, T) = 1.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.614-618; confidence `medium`

A bit more formally, for any formula T in n variables, M TT (π, T) = 1 if and only if π is a list of all binary strings of length n, and for each such string σ we have T(σ) = 1.

### D4. tautology

- **Chinese term:** tautology
- **Evidence:** PDF p.614-618; confidence `medium`

That is, if T is a tautology, we define its complexity L M (T) to be the length of the shortest string π such that M(π, T) = 1.

### D5. propositional formula

- **Chinese term:** propositional 公式
- **Evidence:** PDF p.614-618; confidence `medium`

It follows quite easily from the NP-completeness of SAT, the problem of satisfying propositional formulas (and the fact that a formula is satisfiable if and only if its negation is not a tautology).

### D6. proof system

- **Chinese term:** 证明系统
- **Evidence:** PDF p.614-618; confidence `medium`

There exists a proof system M such that L M is polynomial if and only if NP = co NP.

### D7. proof

- **Chinese term:** 证明
- **Evidence:** PDF p.614-618; confidence `high`

Each line of the proof consists of a mathematical statement, or formula, which follows from earlier statements by means of one of these rules.

### D8. deduction

- **Chinese term:** deduction
- **Evidence:** PDF p.614-618; confidence `medium`

However, the deduction rules considered below are even simpler, and more importantly they are natural. is the statement that follows from its predecessors by means of the specified rule.

### D9. Frege system

- **Chinese term:** Frege 系统
- **Evidence:** PDF p.614-618; confidence `medium`

The major open n problem in proof complexity is to find any tautology (as usual we mean a family of tautologies) that has no polynomial-size proof in the Frege system.

### D10. resolution

- **Chinese term:** resolution
- **Evidence:** PDF p.614-618; confidence `high`

The most widely studied system is called resolution.

### D11. proof system

- **Chinese term:** 证明系统
- **Evidence:** PDF p.614-618; confidence `high`

The most basic proof system is called Cutting Planes (CP).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.615 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x_{ij} =
```

- **Source transcription:** `xij =`
- **Context:** pret xij = 1 to mean that the ith pigeon is placed
- **Transcription note:** expression appears truncated

### F2. mathematical-expression · PDF p.615 · `high`

$$
i \ne i^{\\text{prime}}
$$

- **Source transcription:** `i ≠i′`
- **Context:** xij = 0 for every j, or we can find i ≠i′and j such that
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.615 · `high`

$$
x_{ij} = x_{i \\text{prime} j} = 1.^{5}
$$

- **Source transcription:** `xij = xi′j = 1.5`
- **Context:** xij = xi′j = 1.5These conditions are easily expressible
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.615 · `high`

$$
to_{n} PHP^{m - 1}
$$

- **Source transcription:** `nto PHPm-1`
- **Context:** each other in a number of ways. • The standard proof uses symmetry and induction. It reduces PHPm n-1by saying that once the
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.615 · `high`

$$
M(\pi, T) = 1.^{7}
$$

- **Source transcription:** `M(π, T) = 1.7`
- **Context:** nomial-time Turing machine M with the property that T is a tautology if and only if there exists a (“proof ”) π As a simple example, consider the following “truthtable” proof system MTT, which corresponds to the
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.615 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(\pi , T) =
```

- **Source transcription:** `(π, T) =`
- **Context:** MTT(π, T) = 1 if and only if π is a list of all binary
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.615 · `high`

$$
T(\sigma ) = 1.
$$

- **Source transcription:** `T(σ) = 1.`
- **Context:** MTT(π, T) = 1 if and only if π is a list of all binary strings of length n, and for each such string σ we have 6. Here, efficiency of the verification procedure refers to its running time measured in terms of the total length of the alleged theorem and
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.616 · `high`

$$
L_{M} (T)
$$

- **Source transcription:** `LM(T)`
- **Context:** LM(T) to be the length of the shortest string π such
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.616 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
M(\pi , T) =
```

- **Source transcription:** `M(π, T) =`
- **Context:** that M(π, T) = 1. We then measure the efficiency of the
- **Transcription note:** expression appears truncated

### F10. mathematical-expression · PDF p.616 · `high`

$$
L_{M} (n)
$$

- **Source transcription:** `LM(n)`
- **Context:** proof system itself (i.e., M) by defining LM(n) to be the
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.616 · `high`

$$
L_{\Pi} (T)
$$

- **Source transcription:** `LΠ(T)`
- **Context:** So we turn to studying the proof length LΠ(T) of tau-
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.616 · `medium`

$$
(A \lor C), (B \lor \neg C)
$$

- **Source transcription:** `(A ∨C), (B ∨¬C)`
- **Context:** from the two formulas (A ∨C), (B ∨¬C) we can derive
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.617 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
L_{Frege} (PHP^{n + 1}
```

- **Source transcription:** `LFrege(PHPn+1`
- **Context:** ciple can be carried out efficiently in the Frege system (but this is not a trivial fact), which tells us that) is polynomial in n. The major open n
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.617 · `high`

$$
g_{i i}f_{i}\equiv
$$

- **Source transcription:** `igifi≡`
- **Context:** variables) that have no common root, then there exist polynomials g1,..., gn such that cient are such proofs? Can we always have proofs (i.e., gis) of length polynomial in the description of the fis?
- **Transcription note:** clean mathematical typography

### F15. definition · PDF p.617 · `medium`

$$
(A \lor x), (B \lor \neg x)
$$

- **Source transcription:** `(A ∨x), (B ∨¬x)`
- **Context:** tations are simply clauses (disjunctions), so the cut rule defined earlier simplifies to the resolution rule: from where A, B are clauses and x is a variable. A major result of proof complexity is that proving the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.617 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
) = 2^{\Omega (n)}
```

- **Source transcription:** `) = 2Ω(n)`
- **Context:** pigeonhole principle is hard in the resolution system. Theorem. Lresolution(PHPn+1 n The proof of this result is related in an interest-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. inequality · PDF p.617 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{n} \ge
```

- **Source transcription:** `n) ⩾`
- **Context:** we have the following theorem. Theorem. For every n and every m > n, LPC(PHPm 2n/2, over every field. 5.3.3
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. inequality · PDF p.617 · `high`

$$
m > n, L
$$

- **Source transcription:** `m > n, L`
- **Context:** Theorem. For every n and every m > n, LPC(PHPm
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.617 · `high`

$$
2^{n/ 2}
$$

- **Source transcription:** `2n/2`
- **Context:** 2n/2, over every field.
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.617 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
{f_{1} = xy +
```

- **Source transcription:** `{f1 = xy +`
- **Context:** How would you prove that the system {f1 = xy +
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. equation-or-identity · PDF p.617 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
1, f_{2} = 2yz -1, f_{3} = xz + 1, f_{4} = x + y + z -1}
```

- **Source transcription:** `1, f2 = 2yz -1, f3 = xz + 1, f4 = x + y + z -1}`
- **Context:** polynomials without a common root.10 How would you prove that the system {f1 = xy + has no common root (over any field)? A quick way is to observe that zf1 -xf2 + yf3 -f4 ≡1. Clearly, a com-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.617 · `high`

$$
{0, 1}^{n}.
$$

- **Source transcription:** `{0, 1}n.`
- **Context:** in Rnand their relationship to the Boolean cube {0, 1}n.
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.617 · `high`

$$
zf_{1} -xf_{2} + yf_{3} -f_{4} \equiv
$$

- **Source transcription:** `zf1 -xf2 + yf3 -f4 ≡`
- **Context:** observe that zf1 -xf2 + yf3 -f4 ≡1. Clearly, a com-
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.617 · `high`

$$
-_{i}x_{i}
$$

- **Source transcription:** `i-xi`
- **Context:** i-xi, which ensure Boolean values.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.614-618 · `high`

We warn the reader in advance that the theorem we are about to discuss may seem too trivial to give us any insight into the nature of proofs: however, it turns out to be highly relevant.

### T2. Theorem · PDF p.614-618 · `high`

The theorem in question is the well-known pigeonhole principle, which states that if you have more pigeons than holes then at least two pigeons will have to share a hole.

### T3. Theorem · PDF p.614-618 · `high`

Let us reformulate this theorem and then discuss the complexity of proving it.

### T4. Theory statement · PDF p.614-618 · `medium`

The pigeonhole principle states that either some pigeon is not mapped anywhere or two pigeons are mapped to the same hole.

### T5. Formula / identity · PDF p.614-618 · `medium`

5 These conditions are easily expressible as a propositional formula in the variables x ij (that is, an expression built out of the x ij using “ ∧ ”, “ ∨ ”, and “ ¬ ”), and the pigeonhole principle is the statement that this formula is a tautology : that is, it is satisfied by every assignment of true or false values (or equivalently 1 or 0) to the variables.

### T6. Formula / identity · PDF p.614-618 · `medium`

Our proof system must be strong enough to capture this symmetry (which amounts to a renaming of the variables), and it must also allow us to use induction. • At the other extreme, one can obtain a trivial proof, which requires only “mechanical reasoning,” by simply presenting an evaluation of the formula for every possible input.

### T7. Formula / identity · PDF p.614-618 · `medium`

As there are mn variables, the proof length is 2 mn, which is exponential in the size of the formula describing the assertion PHP m n. • A more sophisticated (“mechanical”) proof uses counting.

### T8. Theory statement · PDF p.614-618 · `medium`

Note that we have not ruled out the possibility that some pigeon is mapped to more than one hole—we could do so, but the principle remains valid even if we do not.

### T9. Formula / identity · PDF p.614-618 · `medium`

Branches of Mathematics exists an assignment of truth values to the variables that falsifies the formula.

### T10. Theorem · PDF p.614-618 · `high`

6 Actually, even the first two requirements are too much to expect from strong proof systems, as gödel [VI.92] famously proved in his incompleteness theorem [V.15].

### T11. Theorem · PDF p.614-618 · `high`

Basically, this machine will declare a formula T to be a theorem if evaluating T on each possible input makes T true.

### T12. Formula / identity · PDF p.614-618 · `medium`

A bit more formally, for any formula T in n variables, M TT (π, T) = 1 if and only if π is a list of all binary strings of length n, and for each such string σ we have T(σ) = 1.

### T13. Theorem · PDF p.614-618 · `high`

Here, efficiency of the verification procedure refers to its running time measured in terms of the total length of the alleged theorem and proof.

### T14. Theorem · PDF p.614-618 · `high`

In contrast, in sections 3.2 and 6.3, we consider the running time as a function of the length of the alleged theorem (or, alternatively, allow only proofs of a priori bounded length).

### T15. Theorem · PDF p.614-618 · `high`

In agreement with standard formalisms (see below), the proof is seen as coming before the theorem.

### T16. Formula / identity · PDF p.614-618 · `medium`

The point, of course, is that for typical interesting formulas such as the pigeonhole principle, whose size depends polynomially on the number of variables, the input length is extremely long, since the proof π has length exponential in the length of the formula.

### T17. Theorem · PDF p.614-618 · `high`

The following theorem provides a basic connection between this question and computational complexity, and in particular with the major question of section 3.4.

### T18. Formula / identity · PDF p.614-618 · `medium`

It follows quite easily from the NP-completeness of SAT, the problem of satisfying propositional formulas (and the fact that a formula is satisfiable if and only if its negation is not a tautology).

### T19. Formula / identity · PDF p.614-618 · `medium`

Each line of the proof consists of a mathematical statement, or formula, which follows from earlier statements by means of one of these rules.

### T20. Theory statement · PDF p.614-618 · `medium`

The counting-based proof of the pigeonhole principle can be carried out efficiently in the Frege system (but this is not a trivial fact), which tells us that L Frege (PHP n + 1) is polynomial in n.

### T21. Theorem · PDF p.614-618 · `high`

Its importance stems from its use by most propositional (as well as first-order) automated theorem provers.

### T22. Theory statement · PDF p.614-618 · `medium`

A major result of proof complexity is that proving the pigeonhole principle is hard in the resolution system.

### T23. Formula / identity · PDF p.614-618 · `medium`

First, one puts such a formula into conjunctive normal form, or CNF: that is, one expresses it as the conjunction of a collection of clauses.

### T24. Theorem · PDF p.614-618 · `high`

Branches of Mathematics A famous theorem known as hilbert’s nullstellensatz [V.17] tells us that the answer is yes.

### T25. Theory statement · PDF p.614-618 · `medium`

It states that if f 1, f 2,..., f n are polynomials (with any number of variables) that have no common root, then there exist polynomials g 1,..., g n such that i g i f i ≡ 1.

### T26. Theorem · PDF p.614-618 · `high`

For example, encoding the pigeonhole principle as a contradicting set of constant degree polynomials, we have the following theorem.


## Mathematical concept inventory

- **propositional formula — propositional 公式** · PDF p.615
- **tautology — tautology** · PDF p.615
- **every — every** · PDF p.615
- **first — first** · PDF p.615
- **propositional — propositional** · PDF p.615
- **proof system — 证明系统** · PDF p.615
- **proof — 证明** · PDF p.615
- **total length of the alleged theorem and — alleged 定理与的total length** · PDF p.615
- **length of the alleged theorem — alleged 定理的length** · PDF p.615
- **refutation — refutation** · PDF p.616
- **are — 是** · PDF p.616
- **fails — fails** · PDF p.616
- **existence — 存在性** · PDF p.616
- **deduction — deduction** · PDF p.616
- **rules — rules** · PDF p.616
- **Frege system — Frege 系统** · PDF p.616
- **cut rule — cut rule** · PDF p.616
- **Logical Proof Systems — 逻辑证明系统** · PDF p.616
- **resolution — resolution** · PDF p.617
- **automated theo- — automated theo** · PDF p.617
- **rem provers — rem provers** · PDF p.617
- **resolution rule — resolution rule** · PDF p.617
- **Algebraic Proof Systems — 代数证明系统** · PDF p.617
- **conjunctive normal form — conjunctive 正态 form** · PDF p.617
- **poly- — poly** · PDF p.617
- **nomial calculus — nomial calculus** · PDF p.617
- **Geometric Proof Systems — 几何证明系统** · PDF p.617
- **combinato- — combinato** · PDF p.617
- **rial optimization — rial 优化** · PDF p.617

## Expanded source cross-references

### R1. Functions (I.2 §2.2)

- **Chinese title:** Functions
- **Graph node:** `section-core-axiom-2-2-functions-2e3888a`
- **Occurrences:** 1
- **Evidence PDF pages:** 615
> [I.2 §2.2] f from a finite set X to a smaller finite set Y. Let us reformulate this theorem and then discuss

### R2. Gödel’s Theorem (V.15)

- **Chinese title:** 哥德尔不完备定理
- **Graph node:** `result-godel`
- **Occurrences:** 1
- **Evidence PDF pages:** 615
> [VI.92] famously proved in his incompleteness theorem [V.15]. However, we are considering just propositional formulas with finite proofs, and for these there

### R3. Hilbert’s Nullstellensatz (V.17)

- **Chinese title:** 希尔伯特零点定理
- **Graph node:** `result-nullstellensatz`
- **Occurrences:** 1
- **Evidence PDF pages:** 617
> A famous theorem known as hilbert’s nullstellensatz [V.17] tells us that the answer is yes. It states that if f 1, f 2,..., f n are polynomials (with any number of


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
