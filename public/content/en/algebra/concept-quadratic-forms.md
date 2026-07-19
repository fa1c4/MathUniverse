---
id: concept-quadratic-forms
lang: en
name: Quadratic Forms
name_other: 二次型
name_cn: 二次型
name_en: Quadratic Forms
kind: concept
kind_label: Mathematical concept
branch: algebra
branch_name: Algebra
summary: Quadratic Forms is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 变量的二次齐次多项式，连接线性代数、数论和几何。
summary_en: Quadratic Forms is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- Euclidean distance
- inner product
- polarization identity
- defines
- signature
- positive definite
- theta series
- all
- classical
- Ramanujan’s ternary form
- -bit
- one
- string
- local
key_ideas: []
questions:
- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?
section: III.73
book_page: 267
book_page_end: 269
pdf_page: 290
pdf_page_end: 292
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 二次型
- Quadratic Forms
- III.73
- 代数
- Algebra
- Ben Green
- Euclidean distance
- inner product
- polarization identity
- defines
- signature
- positive definite
- theta series
- all
- classical
- Ramanujan’s ternary form
- -bit
- one
- string
- local
source_synopsis_en: Quadratic Forms is presented as a central concept associated with Algebra. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 236cee4c3fe1ae203f752ca743afcbed313d84d9bd0ecfbb66c526239722fc1d
source_character_count: null
content_path: en/algebra/concept-quadratic-forms.md
relations:
- target: branch-algebra
  type: belongs_to
  label: belongs to
  note: Quadratic Forms belongs to Algebra.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: result-ergodic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Quadratic Forms to Ergodic Theorems (V.9); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 292
  count: 1
  evidence_en:
  - 3 | < ϵ. The proof uses techniques from ergodic theory [V.9], which in related contexts are proving very influential at
- target: result-quadratic-reciprocity
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Quadratic Forms to From Quadratic Reciprocity to Class Field Theory (V.28); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 291
  count: 1
  evidence_en:
  - and interesting, and leads one to class field theory [V.28]. In 1770 lagrange [VI.22] showed that every number
- target: result-inequalities
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Quadratic Forms to Inequalities (V.19); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 291
  count: 1
  evidence_en:
  - tant inequality in mathematics, the cauchy-schwarz inequality [V.19] |⟨ x , y ⟩| ⩽ | x | | y | .
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-8-lorentz-geometry-6e96ef0
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Quadratic Forms to Lorentz Geometry (I.3 §6.8); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 291
  count: 1
  evidence_en:
  - ple, the form x 2 + y 2 + z 2 - t 2 is used to define minkowski space [I.3 §6.8], which plays a key role in special relativity.
- target: concept-modular-forms
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Quadratic Forms to Modular Forms (III.59); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 291
  count: 1
  evidence_en:
  - This formula can be explained using the theory of modular forms [III.59], one of the most important topics in number theory.
    Indeed, the generating series
math_content_version: 0.5.0
source_catalog_id: concept-quadratic-forms
definition_count: 7
theory_statement_count: 8
formula_count: 36
concept_marker_count: 15
expanded_reference_count: 5
formula_confidence:
  high: 35
  low: 1
---

# Quadratic Forms

> 中文：**二次型**

## Overview

Quadratic Forms is presented as a central concept associated with Algebra. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Algebra**
- Source location: **III.73**
- Printed page: **267**
- PDF page: **290**
- Author: **Ben Green**

## Guiding questions

- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?

## Direct connections

- **belongs to** → **Algebra**: Quadratic Forms belongs to Algebra.
- **book cross-reference** → **Ergodic Theorems**: The source explicitly points from Quadratic Forms to Ergodic Theorems (1 aggregated occurrence).
- **book cross-reference** → **From Quadratic Reciprocity to Class Field Theory**: The source explicitly points from Quadratic Forms to From Quadratic Reciprocity to Class Field Theory (1 aggregated occurrence).
- **book cross-reference** → **Inequalities**: The source explicitly points from Quadratic Forms to Inequalities (1 aggregated occurrence).
- **book cross-reference** → **Lorentz Geometry**: The source explicitly points from Quadratic Forms to Lorentz Geometry (1 aggregated occurrence).
- **book cross-reference** → **Modular Forms**: The source explicitly points from Quadratic Forms to Modular Forms (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Quadratic Forms: complete mathematical theory card

> 中文: **二次型**

## Source and coverage

- **Source location:** III.73
- **Branch:** algebra
- **Definition statements:** 7
- **Theory statements:** 8
- **Formulae:** 36
- **Concept markers:** 15
- **Explicit references:** 5

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.290-292; confidence `medium`

An odd prime p can be written as the sum of two squares if and only if it leaves remainder 1 on division by 4.

### D2. inner product

- **Chinese term:** inner product
- **Evidence:** PDF p.290-292; confidence `medium`

The inner product satisfies the relations (i) ⟨ x, x ⟩ ⩾ 0 for all x ∈ R d, with equality if and only if x = 0.

### D3. inner product

- **Chinese term:** inner product
- **Evidence:** PDF p.290-292; confidence `high`

More generally, any function φ(x, y) that satisfies these relations is called an inner product.

### D4. signature

- **Chinese term:** signature
- **Evidence:** PDF p.290-292; confidence `high`

The quantity s - t is called the signature of the form.

### D5. Euclidean distance

- **Chinese term:** Euclidean distance
- **Evidence:** PDF p.290-292; confidence `medium`

When s = d (as is the case for the form defining the Euclidean distance) the form is said to be positive definite.

### D6. Definition 6

- **Chinese term:** Definition 6
- **Evidence:** PDF p.290-292; confidence `medium`

Quadratic forms in three variables are more difficult to treat. gauss [VI.26] proved that n = x 2 1 + x 2 2 + x 2 if and only if n does not have the form 4 t (8 k + 7) for integers t and k.

### D7. Ramanujan’s ternary form

- **Chinese term:** Ramanujan’s ternary form
- **Evidence:** PDF p.290-292; confidence `medium`

It is still not known exactly which integers can be written as x 2 1 + x 2 2 + 10 x 2 3 (this is known as Ramanujan’s ternary form).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.290 · `high`

$$
-_{1}3x_{1}x_{2} + 4x^{2}
$$

- **Source transcription:** `1-3x1x2 + 4x2`
- **Context:** Quadratic Forms Ben Green 3. Here,
- **Transcription note:** clean mathematical typography

### F2. inequality · PDF p.291 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|x -z| \le |x -y| + |y -z|.
```

- **Source transcription:** `|x -z| ⩽|x -y| + |y -z|.`
- **Context:** then the distances between them satisfy the triangle inequality Theorem 2. An odd prime p can be written as the sum of two squares if and only if it leaves remainder 1 on
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.291 · `high`

$$
-_{s}x\frac{2}{s}_{+ 1} -\cdot \cdot \cdot -x^{2}
$$

- **Source transcription:** `s-xs2+1-· · · -x2`
- **Context:** we may always choose a basis in such a way that q(x) = x2 1+ · · · + x2 t
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.291 · `high`

$$
q(x) = x^{2}
$$

- **Source transcription:** `q(x) = x2`
- **Context:** ratic form can be made to look particularly pleasant: we may always choose a basis in such a way that s-x2 s+1-· · · -x2
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.291 · `high`

$$
+ \cdot \cdot \cdot +_{1} x^{2}
$$

- **Source transcription:** `1+ · · · + x2`
- **Context:** s-x2 s+1-· · · -x2 t for some s and t satisfying 0 ⩽s ⩽t ⩽d. Here
- **Transcription note:** clean mathematical typography

### F6. inequality · PDF p.291 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le s \le t \le d
```

- **Source transcription:** `⩽s ⩽t ⩽d`
- **Context:** for some s and t satisfying 0 ⩽s ⩽t ⩽d. Here
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.291 · `high`

$$
|x| =_{1} + \cdot \cdot \cdot + x^{2}
$$

- **Source transcription:** `|x| =1+ · · · + x2`
- **Context:** x2 d is a quadratic form over the real numbers R (here, the
- **Transcription note:** clean mathematical typography

### F8. definition · PDF p.291 · `high`

$$
x^{2} + y^{2} + z^{2} -t^{2}
$$

- **Source transcription:** `x2+ y2+ z2-t2`
- **Context:** ple, the form x2+ y2+ z2-t2is used to define
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.291 · `high`

$$
\langle x, y\rangle = x_{1}y_{1} + \cdot \cdot \cdot + x_{d}y_{d}
$$

- **Source transcription:** `⟨x, y⟩= x1y1 + · · · + xdyd`
- **Context:** xi are the coordinates of x). This form is derived from the inner product by taking |x|2to be ⟨x, x⟩. The inner product satisfies the relations
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.291 · `high`

$$
|x|^{2}
$$

- **Source transcription:** `|x|2`
- **Context:** by taking |x|2to be ⟨x, x⟩. The inner product satisfies
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.291 · `high`

$$
x \in \mathbb{R}^{d}
$$

- **Source transcription:** `x ∈Rd`
- **Context:** (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only
- **Transcription note:** clean mathematical typography

### F12. inequality · PDF p.291 · `high`

$$
(i) \langle x, x\rangle \ge
$$

- **Source transcription:** `(i) ⟨x, x⟩⩾`
- **Context:** (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only
- **Transcription note:** clean mathematical typography

### F13. definition · PDF p.291 · `high`

$$
(ii) \langle x x, y = + 0. z\rangle = \langle x, y\rangle + \langle x, z\rangle
$$

- **Source transcription:** `(ii) ⟨x x, y = + 0. z⟩= ⟨x, y⟩+ ⟨x, z⟩`
- **Context:** the relations (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only More generally, any function φ(x, y) that satisfies these relations is called an inner product. The triangle
- **Transcription note:** clean mathematical typography

### F14. definition · PDF p.291 · `high`

$$
(iii) \langle \lambda x, y\rangle = \langle x, \lambda y\rangle = \lambda \langle x, y\rangle x, y, z \in \mathbb{R}^{d}.
$$

- **Source transcription:** `(iii) ⟨λx, y⟩= ⟨x, λy⟩= λ⟨x, y⟩ x, y, z ∈Rd.`
- **Context:** the relations (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only More generally, any function φ(x, y) that satisfies these relations is called an inner product. The triangle
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.291 · `high`

$$
x^{2} + 2y^{2}
$$

- **Source transcription:** `x2+ 2y2`
- **Context:** for other binary quadratic forms such as x2+ 2y2and
- **Transcription note:** clean mathematical typography

### F16. definition · PDF p.291 · `high`

$$
(iv) \langle xx, y, y \in \rangle = \langle \mathbb{R}^{d}.y, x\rangle \lambda \in \mathbb{R} \text{and}
$$

- **Source transcription:** `(iv) ⟨xx, y, y ∈⟩= ⟨Rd.y, x⟩ λ ∈R and`
- **Context:** the relations (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only More generally, any function φ(x, y) that satisfies these relations is called an inner product. The triangle
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.291 · `high`

$$
x^{2} + 3y^{2}
$$

- **Source transcription:** `x2+ 3y2`
- **Context:** x2+ 3y2. In general, however, the question of which
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.291 · `high`

$$
x^{2}+ny^{2}
$$

- **Source transcription:** `x2+ny2`
- **Context:** primes are represented by x2+ny2is extremely subtle
- **Transcription note:** clean mathematical typography

### F19. definition · PDF p.291 · `high`

$$
x, y \in \mathbb{R}^{d}.
$$

- **Source transcription:** `x, y ∈Rd.`
- **Context:** the relations (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only More generally, any function φ(x, y) that satisfies these relations is called an inner product. The triangle
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.291 · `high`

$$
n, r_{4}(n)
$$

- **Source transcription:** `n, r4(n)`
- **Context:** number of such representations of n, r4(n), is given by
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.291 · `high`

$$
r_{4}(n) =_{d | n}
$$

- **Source transcription:** `r4(n) =d|n`
- **Context:** the formula \sum 4∤d This formula can be explained using the theory of mod-
- **Transcription note:** clean mathematical typography

### F22. inequality · PDF p.291 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|⟨x, y⟩| \le |x| |y|.
```

- **Source transcription:** `|⟨x, y⟩| ⩽|x| |y|.`
- **Context:** tant inequality in mathematics, the cauchy-schwarz inequality [V.19] Not all quadratic forms on Rdcome from inner products, but they do all come from symmetric bilinear
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.291 · `high`

$$
g :\mathbb{R}^{d} \times \mathbb{R}^{d} \to \mathbb{R}
$$

- **Source transcription:** `g : Rd× Rd→R`
- **Context:** forms g : Rd× Rd→R. These are functions of two
- **Transcription note:** clean mathematical typography

### F24. transform · PDF p.291 · `high`

$$
f(z) =_{n = 0} r_{4}(n)e^{2 \pi i nz}
$$

- **Source transcription:** `f(z) =n=0r4(n)e2πinz`
- **Context:** ∞ \sum is a theta series, as a result of which it satisfies certain transformations that identify it as a modular form.
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.291 · `high`

$$
q(x) = g(x, x)
$$

- **Source transcription:** `q(x) = g(x, x)`
- **Context:** a quadratic form q(x) = g(x, x), one may recover g
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.291 · `high`

$$
g(x, y) =\frac{1}{2}(q(x + y) -q(x) -q(y)).
$$

- **Source transcription:** `g(x, y) =12(q(x + y) -q(x) -q(y)).`
- **Context:** a quadratic form q(x) = g(x, x), one may recover g using the polarization identity This correspondence between quadratic forms and symmetric bilinear forms works just as well when R
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.291 · `high`

$$
+_{1} a_{2}x\frac{2}{2}+ a_{3}x^{2}
$$

- **Source transcription:** `1+ a2x22+ a3x2`
- **Context:** A remarkable theorem of Conway and Schneeberger states that if a quadratic form a1x2 3+ a4x2
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.291 · `high`

$$
a_{1},..., a_{4} \in \mathbb{N}
$$

- **Source transcription:** `a1,..., a4 ∈N`
- **Context:** 4with a1,..., a4 ∈N represents all the positive
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.292 · `high`

$$
+_{1} 2x\frac{2}{2}+ 4x\frac{2}{3}+ 13x^{2}
$$

- **Source transcription:** `1+ 2x22+ 4x32+ 13x2`
- **Context:** the complete list. For example, every positive integer can be written as x2 ics at all. (Similarly, and for similar reasons, one could 4.
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.292 · `high`

$$
n = x^{2}
$$

- **Source transcription:** `n = x2`
- **Context:** to treat. gauss [VI.26] proved that n = x2
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.292 · `high`

$$
+_{1} x\frac{2}{2}+ x^{2}
$$

- **Source transcription:** `1+ x22+ x2`
- **Context:** Quadratic forms in three variables are more difficult to treat. gauss [VI.26] proved that n = x2 puter science without having the slightest idea what a transistor is or how it works.)
- **Transcription note:** clean mathematical typography

### F32. mathematical-expression · PDF p.292 · `high`

$$
(^{t}8k + 7)
$$

- **Source transcription:** `t(8k + 7)`
- **Context:** if and only if n does not have the form 4t(8k + 7) for
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.292 · `high`

$$
+_{1} x\frac{2}{2}+ 10x^{2}
$$

- **Source transcription:** `1+ x22+ 10x2`
- **Context:** integers t and k. It is still not known exactly which integers can be written as x2 look at two other models of computation. The notion of 3(this is known as
- **Transcription note:** clean mathematical typography

### F34. equation-or-identity · PDF p.292 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\sigma _{i} = \sigma _{j} =
```

- **Source transcription:** `σi = σj =`
- **Context:** bit σk of the current state σ to 1 if σi = σj = 1 and
- **Transcription note:** expression appears truncated

### F35. inequality · PDF p.292 · `high`

$$
0 < |x\frac{2}{1}+ x^{2} 2 -x^{2} 3| < ϵ.
$$

- **Source transcription:** `0 < |x12+ x22 -x23| < ϵ.`
- **Context:** √ bits of σ (in this case it depends on two bits and affects one). The “state space” of a classical computer, in this
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.292 · `high`

$$
{0, 1}^{n}
$$

- **Source transcription:** `{0, 1}n`
- **Context:** model, is the set {0, 1}nof all possible n-bit strings,
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.290-292 · `high`

It is not at first sight clear why theorem 1 has anything to do with quadratic forms.

### T2. Axiom · PDF p.290-292 · `medium`

These are functions of two variables that satisfy all the axioms of an inner product except possibly (i), the positivity criterion.

### T3. Formula / identity · PDF p.290-292 · `medium`

Given a quadratic form q(x) = g(x, x), one may recover g using the polarization identity g(x, y) = 1 2 (q(x + y) - q(x) - q(y)).

### T4. Formula / identity · PDF p.290-292 · `medium`

This correspondence between quadratic forms and symmetric bilinear forms works just as well when R is replaced by any field k, except that there are some serious technical issues when k has characteristic two 2 in the above (due to the presence of the fraction formula).

### T5. Theorem · PDF p.290-292 · `high`

The first is theorem 2, mentioned at the start of the article.

### T6. Formula / identity · PDF p.290-292 · `medium`

In fact, the number of such representations of n, r 4 (n), is given by the formula ∑ r 4 (n) = d. d | n 4 ∤ d This formula can be explained using the theory of modular forms [III.59], one of the most important topics in number theory.

### T7. Theorem · PDF p.290-292 · `high`

A remarkable theorem of Conway and Schneeberger states that if a quadratic form a 1 x 2 1 + a 2 x 2 2 + a 3 x 2 3 + a 4 x 2 4 with a 1,..., a 4 ∈ N represents all the positive integers less than or equal to 15, then it represents all positive integers. ramanujan [VI.82] listed fifty-five such forms; actually, one of his forms did not represent 15, but the remaining fifty-four forms constitute III.74.

### T8. Conjecture · PDF p.290-292 · `high`

In particular, let us mention a beautiful result of Margulis, which confirmed a conjecture of Oppenheim.


## Mathematical concept inventory

- **Ben Green — Ben Green** · PDF p.290
- **Euclidean distance — Euclidean distance** · PDF p.291
- **inner product — inner product** · PDF p.291
- **polarization identity — polarization identity** · PDF p.291
- **defines — defines** · PDF p.291
- **signature — signature** · PDF p.291
- **positive definite — positive definite** · PDF p.291
- **theta series — theta series** · PDF p.291
- **all — 所有** · PDF p.291
- **classical — 经典** · PDF p.292
- **Ramanujan’s ternary form — Ramanujan’s ternary form** · PDF p.292
- **-bit — bit** · PDF p.292
- **one — 一** · PDF p.292
- **string — string** · PDF p.292
- **local — 局部** · PDF p.292

## Expanded source cross-references

### R1. Lorentz Geometry (I.3 §6.8)

- **Chinese title:** Lorentz Geometry
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-8-lorentz-geometry-6e96ef0`
- **Occurrences:** 1
- **Evidence PDF pages:** 291
> ple, the form x 2 + y 2 + z 2 - t 2 is used to define minkowski space [I.3 §6.8], which plays a key role in special relativity.

### R2. Modular Forms (III.59)

- **Chinese title:** 模形式
- **Graph node:** `concept-modular-forms`
- **Occurrences:** 1
- **Evidence PDF pages:** 291
> This formula can be explained using the theory of modular forms [III.59], one of the most important topics in number theory. Indeed, the generating series

### R3. Inequalities (V.19)

- **Chinese title:** 不等式
- **Graph node:** `result-inequalities`
- **Occurrences:** 1
- **Evidence PDF pages:** 291
> tant inequality in mathematics, the cauchy-schwarz inequality [V.19] |⟨ x, y ⟩| ⩽ | x | | y |.

### R4. From Quadratic Reciprocity to Class Field Theory (V.28)

- **Chinese title:** 从二次互反律到类域论
- **Graph node:** `result-quadratic-reciprocity`
- **Occurrences:** 1
- **Evidence PDF pages:** 291
> and interesting, and leads one to class field theory [V.28]. In 1770 lagrange [VI.22] showed that every number

### R5. Ergodic Theorems (V.9)

- **Chinese title:** 遍历定理
- **Graph node:** `result-ergodic`
- **Occurrences:** 1
- **Evidence PDF pages:** 292
> 3 | < ϵ. The proof uses techniques from ergodic theory [V.9], which in related contexts are proving very influential at


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
