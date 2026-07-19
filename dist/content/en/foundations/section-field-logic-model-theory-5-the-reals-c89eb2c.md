---
id: section-field-logic-model-theory-5-the-reals-c89eb2c
lang: en
name: The Reals
name_other: 实数
name_cn: 实数
name_en: The Reals
kind: section
kind_label: Source section
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Reals.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“实数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Reals.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- completely
- axiomatize
- could
- real closed
- definable
- semialgebraic
- o-minimal
- cells
- exponential variety
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: IV.23 §5
book_page: 643
book_page_end: 645
pdf_page: 666
pdf_page_end: 668
author: David Marker
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 实数
- The Reals
- IV.23 §5
- 逻辑与模型论
- Logic and Model Theory
- completely
- axiomatize
- could
- real closed
- definable
- semialgebraic
- o-minimal
- cells
- exponential variety
source_synopsis_en: ''
outline: []
parent: field-logic-model-theory
parent_article: field-logic-model-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: f2bfb0c3a309c96e6cd98a438049948755f6dd2f69bd14f1bf733f69f72c49f1
source_character_count: 9324
content_path: en/foundations/section-field-logic-model-theory-5-the-reals-c89eb2c.md
relations:
- target: field-logic-model-theory
  type: belongs_to
  label: belongs to
  note: The Reals is a source-section node nested under Logic and Model Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-logic-model-theory-5-the-reals-c89eb2c
definition_count: 11
theory_statement_count: 13
formula_count: 32
concept_marker_count: 9
expanded_reference_count: 0
formula_confidence:
  high: 28
  low: 4
---

# The Reals

> 中文：**实数**

## Overview

Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Reals.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **IV.23 §5**
- Printed page: **643**
- PDF page: **666**
- Author: **David Marker**
- Parent article: **Logic and Model Theory** / 逻辑与模型论

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **Logic and Model Theory**: The Reals is a source-section node nested under Logic and Model Theory.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Reals: complete mathematical theory card

> 中文: **The Reals**

## Source and coverage

- **Source location:** IV.23 §5
- **Branch:** foundations
- **Definition statements:** 11
- **Theory statements:** 13
- **Formulae:** 32
- **Concept markers:** 9
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.666-668; confidence `medium`

Of course, x is a square if and only if x ⩾ 0.

### D2. real closed

- **Chinese term:** real closed
- **Evidence:** PDF p.666-668; confidence `high`

An ordered field that satisfies the intermediate-value property is called a real closed field.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.666-668; confidence `medium`

Then K 2 φ if and only if R 2 φ.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.666-668; confidence `medium`

But the very simple nature of quantifier-free sentences in L or means that K 2 ψ Q 2 ψ R 2 ψ.

### D5. real closed

- **Chinese term:** real closed
- **Evidence:** PDF p.666-668; confidence `medium`

Since φ and ψ are equivalent in all real closed fields, it follows that K 2 φ if and only if R 2 φ.

### D6. real closed

- **Chinese term:** real closed
- **Evidence:** PDF p.666-668; confidence `medium`

By the completeness theorem, φ is true in every real closed field if and only if we can prove φ from the axioms for real closed fields, and φ is false in every real closed field if and only if we can prove ¬ φ from the axioms for real closed fields.

### D7. definable

- **Chinese term:** definable
- **Evidence:** PDF p.666-668; confidence `high`

A subset X of M is called definable, with respect to some language L that describes M, if there is an L -formula φ with a free variable x such that X = {x ∈ M : φ(x)}.

### D8. semialgebraic

- **Chinese term:** semialgebraic
- **Evidence:** PDF p.666-668; confidence `medium`

If K is an ordered field, we say that X ⊆ K n is semialgebraic if it is a finite Boolean combination of sets of the form {x ∈ K n : p(x) = 0} {x ∈ K n : q(x) > 0}, and where p, q ∈ K[X 1,..., X n].

### D9. definable

- **Chinese term:** definable
- **Evidence:** PDF p.666-668; confidence `medium`

We say that R ∗ is o-minimal if every subset of R definable using L ∗ -formulas is a finite union of points and intervals.

### D10. definable

- **Chinese term:** definable
- **Evidence:** PDF p.666-668; confidence `medium`

To explain this, we inductively define a collection of basic sets called cells as follows. • A subset X of R is a cell if and only if it is either a point or an interval. • If X is a cell in R n and f is a continuous definable function from X to R, then the graph of f (which is a subset of R n + 1) is a cell. • If X is a cell in R n and f and g are continuous definable functions from X to R such that f(x) > g(x) for every x ∈ X, then {(x, y) : x ∈ X and f(x) > y > g(x)} is a cell, as are {(x, y) : x ∈ X and f(x) > y} and {(x, y) : x ∈ X and y > f(x)}.

### D11. exponential variety

- **Chinese term:** exponential variety
- **Evidence:** PDF p.666-668; confidence `medium`

We say that R n is an exponential variety if it is the zero set of a finite system of exponential terms.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. inequality · PDF p.666 · `high`

$$
k < l.
$$

- **Source transcription:** `k < l.`
- **Context:** k = l and sentences of the form k < l.
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.666 · `high`

$$
\exists y x = y \cdot y,
$$

- **Source transcription:** `∃y x = y · y,`
- **Context:** formula that is true in R can be proved from the real-closedfield axioms. One says that these axioms completely which asserts “x is a square,” is not equivalent to a
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.666 · `high`

$$
\forall x\forall y (x > 0 \land y > 0) \to x \cdot y > 0;
$$

- **Source transcription:** `∀x∀y (x > 0 ∧y > 0) →x · y > 0;`
- **Context:** (i) the axioms for ordered fields, such as the sentence follows that K 2 φ if and only if R 2 φ. By the completeness theorem, φ is true in every real (ii) the intermediate-value property for polynomials,
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.666 · `high`

$$
a < b \text{and} p(a) < 0 <
$$

- **Source transcription:** `a < b and p(a) < 0 <`
- **Context:** which states that if p(x) is a polynomial and there axioms for real closed fields, and φ is false in every real closed field if and only if we can prove ¬φ from p(b), then there exists a real number c such that
- **Transcription note:** clean mathematical typography

### F5. inequality · PDF p.666 · `high`

$$
a < c < b \text{and} p(c) = 0.
$$

- **Source transcription:** `a < c < b and p(c) = 0.`
- **Context:** p(b), then there exists a real number c such that the axioms for real closed fields. It follows that the Lortheory of the real field is decidable. Indeed, if φ is true The intermediate-value property is expressed not by
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.666 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\forall d_{0} \cdot \cdot \cdot \forall \sumd_{n}\forall d_{i}aa\forall _{i}b< 0 <
```

- **Source transcription:** `∀d0 · · · ∀ \sumdn∀diaa∀ib< 0 <`
- **Context:** then ¬φ is true in R, so for the same reason ¬φ has a proof. Therefore, to decide whether φ is true, one can dibi→∃c dici= 0
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. equation-or-identity · PDF p.666 · `high`

$$
d_{i}b^{i}\to \exists c d_{i}c^{i} = 0
$$

- **Source transcription:** `dibi→∃cdici= 0`
- **Context:** \sum diai< 0 <, real closed fields until one proves either φ or ¬φ.
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.666 · `high`

$$
{x \in M : \phi (x)}
$$

- **Source transcription:** `{x ∈M : φ(x)}`
- **Context:** {x ∈M : φ(x)}. Quantifier elimination gives us a good
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.666 · `high`

$$
X \subseteq K^{n}
$$

- **Source transcription:** `X ⊆Kn`
- **Context:** an ordered field, we say that X ⊆Knis semialgebraic
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.666 · `high`

$$
{x \in K^{n} : p(x) = 0}
$$

- **Source transcription:** `{x ∈Kn: p(x) = 0}`
- **Context:** if it is a finite Boolean combination of sets of the form free Lor-formula ψ such that φ and ψ are equivalent in every real closed field. K 2 ψ Q 2 ψ R 2 ψ.
- **Transcription note:** clean mathematical typography

### F11. inequality · PDF p.666 · `high`

$$
{x \in K^{n} : q(x) > 0},
$$

- **Source transcription:** `{x ∈Kn: q(x) > 0},`
- **Context:** every real closed field. K 2 ψ Q 2 ψ R 2 ψ. and
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.667 · `high`

$$
p, q \in K[X_{1},..., X_{n}]
$$

- **Source transcription:** `p, q ∈K[X1,..., Xn]`
- **Context:** where p, q ∈K[X1,..., Xn]. By quantifier elimination,
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.667 · `high`

$$
f : X \to \mathbb{R}
$$

- **Source transcription:** `f : X →R`
- **Context:** (ii) If f : X →R is a definable function, then there is
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.667 · `high`

$$
x \in \mathbb{R}^{n} : \forall ϵ > 0 \exists y \in A
$$

- **Source transcription:** `x ∈Rn: ∀ϵ > 0 ∃y ∈A`
- **Context:** n \sum (xi -yi)2< ϵ.
- **Transcription note:** clean mathematical typography

### F15. inequality · PDF p.667 · `high`

$$
(x_{i = 1 i} -y_{i})^{2} < ϵ
$$

- **Source transcription:** `i=1(xi -yi)2< ϵ`
- **Context:** \sum x ∈Rn: ∀ϵ > 0 ∃y ∈A This is a definable set, and hence a semialgebraic set. Semialgebraic subsets of the real line are particularly
- **Transcription note:** clean mathematical typography

### F16. inequality · PDF p.667 · `high`

$$
{x \in \mathbb{R} : f(x) > 0}
$$

- **Source transcription:** `{x ∈R : f(x) > 0}`
- **Context:** set {x ∈R : f(x) > 0} is a finite union of open inter-
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.667 · `high`

$$
\mathbb{R}^{n + m}
$$

- **Source transcription:** `Rn+m`
- **Context:** • Suppose that X is a definable subset of Rn+m. For
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.667 · `high`

$$
\mathbb{R}^{\ast} =\mathbb{R}
$$

- **Source transcription:** `R∗= R`
- **Context:** L∗= Lexp and R∗= Rexp. We say that R∗is o-minimal if
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.667 · `high`

$$
L^{\ast} = L
$$

- **Source transcription:** `L∗= L`
- **Context:** L∗= Lexp and R∗= Rexp. We say that R∗is o-minimal if
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.667 · `high`

$$
a \in \mathbb{R}^{m}
$$

- **Source transcription:** `a ∈Rm`
- **Context:** each a ∈Rm, let Xa be the “cross-section” {x ∈
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.667 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\mathbb{R}^{n} : (x, a) \in X}
```

- **Source transcription:** `Rn: (x, a) ∈X}`
- **Context:** Rn: (x, a) ∈X}. Then there are only finitely many
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. definition · PDF p.667 · `high`

$$
\mathbb{R}^{n} when n > 1.
$$

- **Source transcription:** `Rnwhen n > 1.`
- **Context:** is defined in terms of the one-dimensional set R, it has remarkably strong consequences for definable subsets To explain this, we inductively define a collection of basic sets called cells as follows.
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.667 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
{(x, y, z) : x = \exp(y)^{2} -z^{3} ∧
```

- **Source transcription:** `{(x, y, z) : x = exp(y)2-z3∧`
- **Context:** true. We say that Rnis an exponential variety if it is the zero set of a finite system of exponential terms. exp(exp(z)) = y -x} is an exponential variety. Theorem. Every Lexp-definable subset of Rnis of the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. equation-or-identity · PDF p.667 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(z)) = y -x}
```

- **Source transcription:** `(z)) = y -x}`
- **Context:** exp(exp(z)) = y -x} is an exponential variety.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F25. mathematical-expression · PDF p.667 · `high`

$$
{x \in \mathbb{R}^{n} : \exists y \in \mathbb{R}^{m} (x, y) \in V}
$$

- **Source transcription:** `{x ∈Rn: ∃y ∈Rm(x, y) ∈V}`
- **Context:** Theorem. Every Lexp-definable subset of Rnis of the form for some exponential variety V ⊆Rn+m. In other words, the definable sets, though not expo-
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.667 · `high`

$$
V \subseteq \mathbb{R}^{n + m}.
$$

- **Source transcription:** `V ⊆Rn+m.`
- **Context:** for some exponential variety V ⊆Rn+m.
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.667 · `high`

$$
\mathbb{R}^{n + 1}
$$

- **Source transcription:** `Rn+1`
- **Context:** • If X is a cell in Rnand f is a continuous definable function from X to R, then the graph of f (which • If X is a cell in Rnand f and g are continuous definable functions from X to R such that
- **Transcription note:** clean mathematical typography

### F28. inequality · PDF p.667 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x \in X and f(x) > y > g(x) x \in X}, then {(x, y) :
```

- **Source transcription:** `x ∈X and f(x) > y > g(x) x ∈X}, then {(x, y) :`
- **Context:** • If X is a cell in Rnand f and g are continuous definable functions from X to R such that Cells are topologically simple definable sets that play the role of open intervals in R. It is not hard to see
- **Transcription note:** clean mathematical typography

### F29. inequality · PDF p.667 · `high`

$$
f(x) > g(x)
$$

- **Source transcription:** `f(x) > g(x)`
- **Context:** • If X is a cell in Rnand f and g are continuous definable functions from X to R such that Cells are topologically simple definable sets that play the role of open intervals in R. It is not hard to see
- **Transcription note:** clean mathematical typography

### F30. inequality · PDF p.667 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
X{(x, y) and y > f(x) : x \in X and}. f(x) > y} and {(x, y) : x \in
```

- **Source transcription:** `X{(x, y) and y > f(x) : x ∈X and}. f(x) > y} and {(x, y) : x ∈`
- **Context:** • If X is a cell in Rnand f and g are continuous definable functions from X to R such that Cells are topologically simple definable sets that play the role of open intervals in R. It is not hard to see
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.667 · `high`

$$
(0, 1)^{n}
$$

- **Source transcription:** `(0, 1)n`
- **Context:** that any cell is homeomorphic to (0, 1)nfor some n.
- **Transcription note:** clean mathematical typography

### F32. probability · PDF p.668 · `high`

$$
\mathbb{Q}(\lambda _{1},..., \lambda _{n}, e^{\lambda 1},..., e^{\lambda n} )
$$

- **Source transcription:** `Q(λ1,..., λn, eλ1,..., eλn)`
- **Context:** bers that are linearly independent over Q. Then the field sets of vertices. The argument above shows that with probability 1 least n.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.666-668 · `medium`

For instance, the formula ∃ y x = y · y, which asserts “ x is a square,” is not equivalent to a quantifier-free formula in the language of rings.

### T2. Theory statement · PDF p.666-668 · `medium`

An amazing result of Tarski shows that this is the only obstruction to quantifier elimination.

### T3. Axiom · PDF p.666-668 · `medium`

Some of the properties of R that we can formalize in L or include: (i) the axioms for ordered fields, such as the sentence ∀ x ∀ y (x > 0 ∧ y > 0) → x · y > 0; (ii) the intermediate-value property for polynomials, which states that if p(x) is a polynomial and there exist a and b such that a < b and p(a) < 0 < p(b), then there exists a real number c such that a < c < b and p(c) = 0.

### T4. Theorem · PDF p.666-668 · `high`

Tarski’s theorem is the following statement.

### T5. Formula / identity · PDF p.666-668 · `medium`

For any L or -formula φ there is a quantifierfree L or -formula ψ such that φ and ψ are equivalent in every real closed field.

### T6. Theorem · PDF p.666-668 · `high`

To prove this, first use Tarski’s theorem to find a quantifier-free sentence ψ such that φ and ψ are equivalent in any real closed field.

### T7. Theorem · PDF p.666-668 · `high`

By the completeness theorem, φ is true in every real closed field if and only if we can prove φ from the axioms for real closed fields, and φ is false in every real closed field if and only if we can prove ¬ φ from the axioms for real closed fields.

### T8. Corollary · PDF p.666-668 · `medium`

Indeed, if φ is true in R, then by the corollary above, it is true in every real closed field, so it has a proof.

### T9. Formula / identity · PDF p.666-668 · `medium`

A subset X of M is called definable, with respect to some language L that describes M, if there is an L -formula φ with a free variable x such that X = {x ∈ M : φ(x)}.

### T10. Theorem · PDF p.666-668 · `high`

The following theorem is a precise version of this statement.

### T11. Theorem · PDF p.666-668 · `high`

Indeed, a theorem from real analytic geometry, due to Khovanskii, states that every exponential variety has a finite number of connected components.

### T12. Conjecture · PDF p.666-668 · `high`

This question remains open, but the answer is known to follow from the following conjecture of Schanuel in transcendental number theory.

### T13. Conjecture · PDF p.666-668 · `high`

Macintyre and Wilkie have shown that if Schanuel’s conjecture is true, then the theory of R exp is decidable.


## Mathematical concept inventory

- **completely — completely** · PDF p.666
- **axiomatize — axiomatize** · PDF p.666
- **could — could** · PDF p.666
- **real closed — real closed** · PDF p.666
- **definable — definable** · PDF p.666
- **semialgebraic — semialgebraic** · PDF p.666
- **o-minimal — o-minimal** · PDF p.667
- **cells — cells** · PDF p.667
- **exponential variety — exponential variety** · PDF p.667

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
