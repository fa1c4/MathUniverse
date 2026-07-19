---
id: section-field-logic-model-theory-4-the-complex-field-20c443d
lang: en
name: The Complex Field
name_other: 复数域
name_cn: 复数域
name_en: The Complex Field
kind: section
kind_label: Source section
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Complex Field.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“复数域”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Complex Field.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- are
- quantifier elimination
- always
- sentence
- proof
- every
- algebraic closure
- all
- sentences
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: IV.23 §4
book_page: 640
book_page_end: 643
pdf_page: 663
pdf_page_end: 666
author: David Marker
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 复数域
- The Complex Field
- IV.23 §4
- 逻辑与模型论
- Logic and Model Theory
- are
- quantifier elimination
- always
- sentence
- proof
- every
- algebraic closure
- all
- sentences
source_synopsis_en: ''
outline: []
parent: field-logic-model-theory
parent_article: field-logic-model-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 3712413b37f57dffbbb88870ea2a4e02985a96c44853229c0b094f6fc98671bd
source_character_count: 11201
content_path: en/foundations/section-field-logic-model-theory-4-the-complex-field-20c443d.md
relations:
- target: field-logic-model-theory
  type: belongs_to
  label: belongs to
  note: The Complex Field is a source-section node nested under Logic and Model Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Complex Field to Determinants (III.15); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 664
  count: 1
  evidence_en:
  - c d ) is invertible. However, by the determinant [III.15] test, we know that, for any field F , F 2 φ(a, b, c, d) if and
    only if ad - bc ̸= 0. Thus
- target: concept-rings-ideals-modules
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from The Complex Field to Rings, Ideals, and Modules (III.81); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 665
  count: 1
  evidence_en:
  - degree of familiarity with the basics of ring theory [III.81]. We shall also write K[ X ] for the polynomial ring K[X
    1 , . . . , X n ] and ¯ v for the n -tuple (v 1 , . . . , v n ) .)
math_content_version: 0.5.0
source_catalog_id: section-field-logic-model-theory-4-the-complex-field-20c443d
definition_count: 9
theory_statement_count: 24
formula_count: 37
concept_marker_count: 9
expanded_reference_count: 2
formula_confidence:
  medium: 6
  high: 23
  low: 8
---

# The Complex Field

> 中文：**复数域**

## Overview

Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Complex Field.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **IV.23 §4**
- Printed page: **640**
- PDF page: **663**
- Author: **David Marker**
- Parent article: **Logic and Model Theory** / 逻辑与模型论

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **Logic and Model Theory**: The Complex Field is a source-section node nested under Logic and Model Theory.
- **book cross-reference** → **Determinants**: The source explicitly points from The Complex Field to Determinants (1 aggregated occurrence).
- **book cross-reference** → **Rings, Ideals, and Modules**: The source explicitly points from The Complex Field to Rings, Ideals, and Modules (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Complex Field: complete mathematical theory card

> 中文: **The Complex Field**

## Source and coverage

- **Source location:** IV.23 §4
- **Branch:** foundations
- **Definition statements:** 9
- **Theory statements:** 24
- **Formulae:** 37
- **Concept markers:** 9
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.663-666; confidence `medium`

Logic and Model Theory The usual rule for solving quadratics tells us that, as long as a ̸= 0, this is true in R if and only if b 2 ⩾ 4 ac.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.663-666; confidence `medium`

Therefore, R 2 φ(a, b, c) if and only if [(a ̸= 0 ∧ b 2 - 4 ac ⩾ 0) ∨ (a = 0 ∧ (b ̸= 0 ∨ c = 0))].

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.663-666; confidence `medium`

As for the complex numbers, it is easy to see that C 2 φ(a, b, c) if and only if a ̸= 0 ∨ b ̸= 0 ∨ c = 0.

### D4. Definition 4

- **Chinese term:** Definition 4
- **Evidence:** PDF p.663-666; confidence `medium`

However, by the determinant [III.15] test, we know that, for any field F, F 2 φ(a, b, c, d) if and only if ad - bc ̸= 0.

### D5. sentence

- **Chinese term:** sentence
- **Evidence:** PDF p.663-666; confidence `medium`

Therefore, the polynomials p and q have to be constant, which means that a quantifierfree L rng - sentence is a finite Boolean combination of formulas of the form k = l (where this should be regarded as an abbreviation for 1 + 1 + · · · + 1 = 1 + 1 + · · · + 1, with k 1s on the left-hand side and l 1s on the right-hand side).

### D6. sentences

- **Chinese term:** sentences
- **Evidence:** PDF p.663-666; confidence `medium`

However, the extremely simple nature of the quantifier-free sentences of L rng means that their truth or falsity in any given field depends only on the elements 0, 1, 1 + 1, and so on.

### D7. sentence

- **Chinese term:** sentence
- **Evidence:** PDF p.663-666; confidence `medium`

A consequence of this theorem is that an L rng -sentence φ is true of the complex numbers if and only if it is true of the algebraic numbers Q alg.

### D8. are

- **Chinese term:** 是
- **Evidence:** PDF p.663-666; confidence `medium`

Well, the previous results tell us that, in several situations, statements are true for one field if and only if they are true for another.

### D9. are

- **Chinese term:** 是
- **Evidence:** PDF p.663-666; confidence `medium`

Since, as we have already mentioned, quantifier-free formulas are just Boolean combinations of equalities between polynomials, the statement ψ(a 1,..., a n) involves just the elements of K, and is therefore true in K if and only if it is true in F.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.663 · `medium`

$$
\phi (a, b, c)
$$

- **Source transcription:** `φ(a, b, c)`
- **Context:** mula that does not have quantifiers. And in some settings, this turns out to be possible. For example, let
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.663 · `high`

$$
\exists x ax^{2} + bx + c = 0.
$$

- **Source transcription:** `∃x ax2+ bx + c = 0.`
- **Context:** mula that does not have quantifiers. And in some settings, this turns out to be possible. For example, let
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.664 · `high`

$$
b^{2} \ge 4ac.
$$

- **Source transcription:** `b2⩾4ac.`
- **Context:** long as a ̸= 0, this is true in R if and only if b2⩾4ac.
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.664 · `medium`

$$
\mathbb{R} 2 \phi (a, b, c)
$$

- **Source transcription:** `R 2 φ(a, b, c)`
- **Context:** Therefore, R 2 φ(a, b, c) if and only if
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. inequality · PDF p.664 · `high`

$$
[(a \ne 0 \land b^{2} -4ac \ge 0) \lor (a = 0 \land (b \ne 0 \lor c = 0))].
$$

- **Source transcription:** `[(a ̸= 0 ∧b2-4ac ⩾0) ∨(a = 0 ∧(b ̸= 0 ∨c = 0))].`
- **Context:** fields of the same characteristic. That is, if φ is any Lrng-sentence that is true for some algebraically closed field of characteristic p (where p is allowed to be zero), As for the complex numbers, it is easy to see that C 2
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.664 · `high`

$$
a \ne 0 \lor b \ne 0 \lor c = 0.
$$

- **Source transcription:** `a ̸= 0 ∨b ̸= 0 ∨c = 0.`
- **Context:** As for the complex numbers, it is easy to see that C 2 then it is true in every algebraically closed field of To see why this is true, let K and F be two algebraically closed fields of characteristic p, and suppose
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.664 · `high`

$$
\exists x\exists y\exists u\exists v (xa +\land ycua = + 1 vc \land =xb 0 \land + ydub = + 0 vd = 1).
$$

- **Source transcription:** `∃x∃y∃u∃v (xa +∧ ycua = + 1 vc ∧ =xb 0 ∧ + ydub = + 0 vd = 1).`
- **Context:** For a second example, let φ(a, b, c, d) be the formula the field with p elements otherwise. Tarski’s theorem is equivalent to φ in all algebraically closed fields of characteristic p. However, the extremely simple nature
- **Transcription note:** clean mathematical typography

### F8. matrix · PDF p.664 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{c d}
```

- **Source transcription:** `c d)`
- **Context:** of the quantifier-free sentences of Lrng means that their ing that the matrix (a b truth or falsity in any given field depends only on the determinant [III.15] test, we know that, for any field
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. equation-or-identity · PDF p.664 · `low`

$$
ad -bc \ne
$$

- **Source transcription:** `ad -bc ̸=`
- **Context:** determinant [III.15] test, we know that, for any field elements 0, 1, 1 + 1, and so on. Therefore, the existence of an inverse can be expressed by the quantifier-free formula ad -bc ̸= 0.
- **Transcription note:** expression appears truncated

### F10. mathematical-expression · PDF p.664 · `medium`

$$
F, F 2 \phi (a, b, c, d)
$$

- **Source transcription:** `F, F 2 φ(a, b, c, d)`
- **Context:** determinant [III.15] test, we know that, for any field elements 0, 1, 1 + 1, and so on. Therefore, the existence of an inverse can be expressed by the quantifier-free formula ad -bc ̸= 0.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. equation-or-identity · PDF p.664 · `high`

$$
ad -bc \ne 0.
$$

- **Source transcription:** `ad -bc ̸= 0.`
- **Context:** quantifier-free formula ad -bc ̸= 0.
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.664 · `high`

$$
p(v_{1},..., v_{n}) = q(v_{1},..., v_{n}), \text{where} p \text{and} q
$$

- **Source transcription:** `p(v1,..., vn) = q(v1,..., vn), where p and q`
- **Context:** both finite Boolean combinations of formulas of the a wholly obvious fact.) Thus, rather surprisingly, if we wish to prove something about Qalg, we have the option polynomials in n variables with integer coefficients. It
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.664 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+ 1 + \cdot \cdot \cdot + 1 =
```

- **Source transcription:** `+ 1 + · · · + 1 =`
- **Context:** regarded as an abbreviation for 1 + 1 + · · · + 1 =
- **Transcription note:** expression appears truncated

### F14. mathematical-expression · PDF p.664 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
1 + 1 + \cdot \cdot \cdot +
```

- **Source transcription:** `1 + 1 + · · · +`
- **Context:** 1 + 1 + · · · + 1, with k 1s on the left-hand side and
- **Transcription note:** expression appears truncated

### F15. inequality · PDF p.664 · `high`

$$
m > 0, \phi
$$

- **Source transcription:** `m > 0, φ`
- **Context:** (ii) for some m > 0, φ is true in every algebraically
- **Transcription note:** clean mathematical typography

### F16. inequality · PDF p.664 · `high`

$$
p > m;
$$

- **Source transcription:** `p > m;`
- **Context:** closed field of characteristic p > m;
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.665 · `high`

$$
+ 1 \ne 0,
$$

- **Source transcription:** `+ 1 ̸= 0,`
- **Context:** fields combined with the sentences 1 ̸= 0, 1 + 1 ̸= 0,
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.665 · `low`

$$
1+1+1 \ne
$$

- **Source transcription:** `1+1+1 ̸=`
- **Context:** 1+1+1 ̸= 0, and so on. Since proofs are finite sequences
- **Transcription note:** expression appears truncated

### F19. mathematical-expression · PDF p.665 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{p}^{n} to (\mathbb{F}\frac{alg}{p})^{n}
```

- **Source transcription:** `p)n to (Falgp)n`
- **Context:** that some φd fails for Falg p. Then there must be an injective polynomial map f from (Falg surjective. Since every finite subset of Falg
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.665 · `high`

$$
f : k^{n} \to k^{n}
$$

- **Source transcription:** `f : kn→kn`
- **Context:** a finite field: this function f : kn→knis an injection
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.665 · `high`

$$
\psi (v_{1},..., v_{n})
$$

- **Source transcription:** `ψ(v1,..., vn)`
- **Context:** Let F be a field, let K be a subfield of F, let ψ(v1,..., vn)
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.665 · `high`

$$
\psi (a_{1},..., a_{n})
$$

- **Source transcription:** `ψ(a1,..., an)`
- **Context:** ψ(a1,..., an) involves just the elements of K, and is
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.665 · `medium`

$$
K[X]
$$

- **Source transcription:** `K[X]`
- **Context:** [III.81]. We shall also write K[X] for the polynomial ring
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F24. mathematical-expression · PDF p.665 · `high`

$$
K[X_{1},..., X_{n}] \text{and} ¯v
$$

- **Source transcription:** `K[X1,..., Xn] and ¯v`
- **Context:** degree of familiarity with the basics of ring theory [III.81]. We shall also write K[X] for the polynomial ring Proposition. Suppose that K is an algebraically closed field, P is a prime ideal in K[X], and g is a polynomial
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.665 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n-tuple (v_{1}, . . . , v_{n}).)
```

- **Source transcription:** `n-tuple (v1,..., vn).)`
- **Context:** degree of familiarity with the basics of ring theory [III.81]. We shall also write K[X] for the polynomial ring Proposition. Suppose that K is an algebraically closed field, P is a prime ideal in K[X], and g is a polynomial
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. equation-or-identity · PDF p.665 · `high`

$$
a = (a_{1},..., a_{n}) in K^{n}
$$

- **Source transcription:** `a = (a1,..., an) in Kn`
- **Context:** field, P is a prime ideal in K[X], and g is a polynomial in K[X] that does not belong to P. Then there is some that belongs to P, and such that g(a) ̸= 0. Proof. Let F be the algebraic closure of the fraction field
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.665 · `high`

$$
f (a) = 0
$$

- **Source transcription:** `f (a) = 0`
- **Context:** field, P is a prime ideal in K[X], and g is a polynomial in K[X] that does not belong to P. Then there is some that belongs to P, and such that g(a) ̸= 0. Proof. Let F be the algebraic closure of the fraction field
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.665 · `high`

$$
g(a) \ne 0.
$$

- **Source transcription:** `g(a) ̸= 0.`
- **Context:** that belongs to P, and such that g(a) ̸= 0.
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.665 · `medium`

$$
K[X]/P
$$

- **Source transcription:** `K[X]/P`
- **Context:** of the integral domain K[X]/P. We can view F as an
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F30. mathematical-expression · PDF p.665 · `high`

$$
b \in F^{n}
$$

- **Source transcription:** `b ∈Fn`
- **Context:** of the integral domain K[X]/P. We can view F as an extension field of K with a natural homomorphism η : We would like to find such an element in K. Since ideals in polynomial rings are finitely generated, we can find
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.665 · `high`

$$
K[X] \to F. Let b_{i} = \eta (X_{i})
$$

- **Source transcription:** `K[X] →F. Let bi = η(Xi)`
- **Context:** of the integral domain K[X]/P. We can view F as an extension field of K with a natural homomorphism η : We would like to find such an element in K. Since ideals in polynomial rings are finitely generated, we can find
- **Transcription note:** clean mathematical typography

### F32. equation-or-identity · PDF p.665 · `medium`

$$
(b_{1},..., b_{n}). \text{then} f(b) = 0 \text{for} all f \in P \text{and} g(b) \ne 0.
$$

- **Source transcription:** `(b1,..., bn). Then f(b) = 0 for all f ∈P and g(b) ̸= 0.`
- **Context:** of the integral domain K[X]/P. We can view F as an extension field of K with a natural homomorphism η : We would like to find such an element in K. Since ideals in polynomial rings are finitely generated, we can find
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F33. equation-or-identity · PDF p.665 · `high`

$$
F =\mathbb{C}.
$$

- **Source transcription:** `F = C.`
- **Context:** polynomials all of degree at most d, is surjective. We would like to prove that all the sentences φd are true The equivalences in the previous theorem imply that it is enough to prove that the sentences φd are true
- **Transcription note:** clean mathematical typography

### F34. equation-or-identity · PDF p.665 · `high`

$$
\exists v_{1} \cdot \cdot \cdot \exists v_{n}(f_{1}(v)¯ = \cdot \cdot \cdot = f_{m} (v)¯ = 0 \land g(v)¯ \ne 0)
$$

- **Source transcription:** `∃v1 · · · ∃vn(f1(v)¯ = · · · = fm(v)¯ = 0 ∧g(v)¯ ̸= 0)`
- **Context:** in polynomial rings are finitely generated, we can find polynomials f1,..., fm that generate P. The sentence is true in F. Thus it is also true in K and we can find a ∈ Knsuch that each f ∈P vanishes at a but g(a) ̸= 0.
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.666 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p(v_{1}, . . . , v_{n}) =
```

- **Source transcription:** `p(v1,..., vn) =`
- **Context:** combinations of formulas of the form p(v1,..., vn) =
- **Transcription note:** expression appears truncated

### F36. mathematical-expression · PDF p.666 · `high`

$$
q(v_{1},..., v_{n})
$$

- **Source transcription:** `q(v1,..., vn)`
- **Context:** combinations of formulas of the form p(v1,..., vn) = idea was to come up with a different field, in this case F, where the result was easy to prove, and use logiq(v1,..., vn), where, as in the case of Lrng, p and q are
- **Transcription note:** clean mathematical typography

### F37. inequality · PDF p.666 · `high`

$$
p(v_{1},..., v_{n}) <
$$

- **Source transcription:** `p(v1,..., vn) <`
- **Context:** combinations of formulas of the form p(v1,..., vn) = idea was to come up with a different field, in this case F, where the result was easy to prove, and use logiq(v1,..., vn), where, as in the case of Lrng, p and q are
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.663-666 · `high`

A surprising counterpoint to Gödel’s incompleteness theorem is a result of tarski [VI.87], which states that the theories of the fields of real and complex numbers are decidable.

### T2. Formula / identity · PDF p.663-666 · `medium`

If we have a formula without quantifiers that concerns the natural numbers, then it is easy to decide whether it is true or false.

### T3. Theory statement · PDF p.663-666 · `medium`

The negative solution to Hilbert’s tenth problem shows that as soon as we start adding existential quantifiers (as we do if, for example, we assert that a polynomial has a zero), then we leave the realm of decidability.

### T4. Formula / identity · PDF p.663-666 · `medium`

Thus, if we want to show that a formula is decidable, it will be very useful if we can find an equivalent formula that does not have quantifiers.

### T5. Formula / identity · PDF p.663-666 · `medium`

For example, let φ(a, b, c) be the formula ∃ x ax 2 + bx + c = 0.

### T6. Formula / identity · PDF p.663-666 · `medium`

In either case, φ is equivalent to a formula with no quantifiers.

### T7. Formula / identity · PDF p.663-666 · `medium`

For a second example, let φ(a, b, c, d) be the formula ∃ x ∃ y ∃ u ∃ v (xa + yc = 1 ∧ xb + yd = 0 ∧ ua + vc = 0 ∧ ub + vd = 1).

### T8. Formula / identity · PDF p.663-666 · `medium`

The formula φ(a, b, c, d) is the obvious way of asserting that the matrix (a b c d) is invertible.

### T9. Formula / identity · PDF p.663-666 · `medium`

Thus the existence of an inverse can be expressed by the quantifier-free formula ad - bc ̸= 0.

### T10. Formula / identity · PDF p.663-666 · `medium`

For any L rng -formula φ there is a quantifierfree formula ψ such that φ is equivalent to ψ in every algebraically closed field.

### T11. Formula / identity · PDF p.663-666 · `medium`

It is not hard to see that this is true of any quantifierfree L rng -formula.

### T12. Theorem · PDF p.663-666 · `high`

In the remainder of this section, we shall discuss a number of other consequences of Tarski’s theorem.

### T13. Theorem · PDF p.663-666 · `high`

Tarski’s theorem tells us that there is a quantifier-free sentence ψ that is equivalent to φ in all algebraically closed fields of characteristic p.

### T14. Theorem · PDF p.663-666 · `high`

A consequence of this theorem is that an L rng -sentence φ is true of the complex numbers if and only if it is true of the algebraic numbers Q alg.

### T15. Theorem · PDF p.663-666 · `high`

Combining these ideas with the completeness theorem gives another useful tool.

### T16. Theorem · PDF p.663-666 · `high`

The completeness theorem then implies that there is a proof of φ from the axioms for algebraically closed fields combined with the sentences 1 ̸= 0, 1 + 1 ̸= 0, 1 + 1 + 1 ̸= 0, and so on.

### T17. Theory statement · PDF p.663-666 · `medium`

If p is some prime bigger than m, then this proof shows that φ holds in algebraically closed fields of characteristic p, since all the sentences we used are true in such fields.

### T18. Theory statement · PDF p.663-666 · `medium`

Then, by the principle we proved earlier, ¬ φ is true in every algebraically closed field of characteristic zero.

### T19. Theorem · PDF p.663-666 · `high`

An interesting application of this theorem was found by Ax.

### T20. Theory statement · PDF p.663-666 · `medium`

The first step is a routine exercise: one shows that for each positive integer d there is a sentence φ d in L rng that expresses the fact that every injective polynomial map from F n to F n, with the n polynomials all of degree at most d, is surjective.

### T21. Theorem · PDF p.663-666 · `high`

The equivalences in the previous theorem imply that it is enough to prove that the sentences φ d are true when F is the field F alg p, the algebraic closure of the IV.

### T22. Theory statement · PDF p.663-666 · `medium`

(It can be shown that any field F is contained in an algebraically closed field.

### T23. Formula / identity · PDF p.663-666 · `medium`

Let F be a field, let K be a subfield of F, let ψ(v 1,..., v n) be a quantifier-free formula, and let a 1,..., a n be elements of K.

### T24. Theory statement · PDF p.663-666 · `medium`

We shall also write K[X] for the polynomial ring K[X 1,..., X n] and ¯ v for the n -tuple (v 1,..., v n).) Proposition.


## Mathematical concept inventory

- **are — 是** · PDF p.663
- **quantifier elimination — quantifier elimination** · PDF p.663
- **always — always** · PDF p.664
- **sentence — sentence** · PDF p.664
- **proof — 证明** · PDF p.664
- **every — every** · PDF p.665
- **algebraic closure — 代数 closure** · PDF p.665
- **all — 所有** · PDF p.665
- **sentences — sentences** · PDF p.666

## Expanded source cross-references

### R1. Determinants (III.15)

- **Chinese title:** 行列式
- **Graph node:** `concept-determinants`
- **Occurrences:** 1
- **Evidence PDF pages:** 664
> c d) is invertible. However, by the determinant [III.15] test, we know that, for any field F, F 2 φ(a, b, c, d) if and only if ad - bc ̸= 0. Thus

### R2. Rings, Ideals, and Modules (III.81)

- **Chinese title:** 环、理想与模
- **Graph node:** `concept-rings-ideals-modules`
- **Occurrences:** 1
- **Evidence PDF pages:** 665
> degree of familiarity with the basics of ring theory [III.81]. We shall also write K[X] for the polynomial ring K[X 1,..., X n] and ¯ v for the n -tuple (v 1,..., v n).)


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
