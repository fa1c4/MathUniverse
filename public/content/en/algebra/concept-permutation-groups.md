---
id: concept-permutation-groups
lang: en
name: Permutation Groups
name_other: 置换群
name_cn: 置换群
name_en: Permutation Groups
kind: concept
kind_label: Mathematical concept
branch: algebra
branch_name: Algebra
summary: Permutation Groups is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 由集合上的双射组成的群，是有限群和对称性的具体模型。
summary_en: Permutation Groups is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Martin W. Liebeck
- inverse
- symmetric group
- of degree
- cycle notation
- cycle
- disjoint
- cycle-shape
- powers
- order
- even
- odd
- permutations
- odd permutations
- signature
- every
- alternating
- group of degree
- simple
- can
key_ideas: []
questions:
- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?
section: III.68
book_page: 259
book_page_end: 261
pdf_page: 282
pdf_page_end: 284
author: Martin W. Liebeck
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 置换群
- Permutation Groups
- III.68
- 代数
- Algebra
- Martin W. Liebeck
- inverse
- symmetric group
- of degree
- cycle notation
- cycle
- disjoint
- cycle-shape
- powers
- order
- even
- odd
- permutations
- odd permutations
- signature
- every
- alternating
- group of degree
- simple
- can
source_synopsis_en: Permutation Groups is presented as a central concept associated with Algebra. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: c124f612b26464c543c41cdf81e9428a0b7ced6d3cd18c707443f9fc9ec8fa4a
source_character_count: null
content_path: en/algebra/concept-permutation-groups.md
relations:
- target: branch-algebra
  type: belongs_to
  label: belongs to
  note: Permutation Groups belongs to Algebra.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-core-axiom-2-4-binary-operations-6c87fa7
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Permutation Groups to Binary Operations (I.2 §2.4); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 283
  count: 1
  evidence_en:
  - Thus, the set of all permutations of S , together with the binary operation [I.2 §2.4] of composition, satisfies the axioms
    for a group [I.3 §2.1]. In particular, S n is
- target: result-finite-simple-groups
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Permutation Groups to The Classification of Finite Simple Groups (V.7); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 284
  count: 1
  evidence_en:
  - are the identity subgroup and A n itself (see the classification of finite simple groups [V.7]). For example, A 5 is a
    simple group of size 60, and in fact is the
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Permutation Groups to Groups (I.3 §2.1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 283
  count: 1
  evidence_en:
  - the binary operation [I.2 §2.4] of composition, satisfies the axioms for a group [I.3 §2.1]. In particular, S n is a finite
    group of size n !, known as the symmetric group
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Permutation Groups to Quotients (I.3 §3.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 284
  count: 1
  evidence_en:
  - because of the fact that, for n ⩾ 5, A n is a simple group—that is, its only normal subgroups [I.3 §3.3] are the identity
    subgroup and A n itself (see the clas-
math_content_version: 0.5.0
source_catalog_id: concept-permutation-groups
definition_count: 3
theory_statement_count: 2
formula_count: 43
concept_marker_count: 21
expanded_reference_count: 4
formula_confidence:
  high: 29
  low: 8
  medium: 6
---

# Permutation Groups

> 中文：**置换群**

## Overview

Permutation Groups is presented as a central concept associated with Algebra. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Algebra**
- Source location: **III.68**
- Printed page: **259**
- PDF page: **282**
- Author: **Martin W. Liebeck**

## Guiding questions

- What structure does an object carry?
- How can symmetries be classified?
- When are two structures isomorphic?

## Direct connections

- **belongs to** → **Algebra**: Permutation Groups belongs to Algebra.
- **book cross-reference** → **Binary Operations**: The source explicitly points from Permutation Groups to Binary Operations (1 aggregated occurrence).
- **book cross-reference** → **Classification of Finite Simple Groups**: The source explicitly points from Permutation Groups to Classification of Finite Simple Groups (1 aggregated occurrence).
- **book cross-reference** → **Groups**: The source explicitly points from Permutation Groups to Groups (1 aggregated occurrence).
- **book cross-reference** → **Quotients**: The source explicitly points from Permutation Groups to Quotients (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Permutation Groups: complete mathematical theory card

> 中文: **置换群**

## Source and coverage

- **Source location:** III.68
- **Branch:** algebra
- **Definition statements:** 3
- **Theory statements:** 2
- **Formulae:** 43
- **Concept markers:** 21
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. cycle notation

- **Chinese term:** cycle notation
- **Evidence:** PDF p.282-284; confidence `medium`

This is the cycle notation for d; notice that the cycles have no symbols in common—they are called disjoint cycles.

### D2. cycle notation

- **Chinese term:** cycle notation
- **Evidence:** PDF p.282-284; confidence `medium`

It is not too hard to see that every permutation in S n can be expressed as a product of disjoint cycles; this is what we mean by the cycle notation for a permutation.

### D3. order

- **Chinese term:** order
- **Evidence:** PDF p.282-284; confidence `high`

The order of a permutation f ∈ S n is defined to be the smallest positive integer r such that f r = ι : that is, the smallest number of times we have to do f to send everything back to where it came from.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.283 · `high`

$$
ff^{- 1} = f^{- 1} f = \iota
$$

- **Source transcription:** `ff-1= f-1f = ι`
- **Context:** from and therefore satisfies ff-1= f-1f = ι. For
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.283 · `high`

$$
a \in S_{3}
$$

- **Source transcription:** `a ∈S3`
- **Context:** example, the inverse of the above permutation a ∈S3
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.283 · `high`

$$
f (gh) = (fg)h
$$

- **Source transcription:** `f (gh) = (fg)h`
- **Context:** is the permutation that sends 1 to 2, 2 to 3, and 3 to 1. Also, for any permutations f, g, h of S, we have Thus, the set of all permutations of S, together with the binary operation [I.2 §2.4] of composition, satis-
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.283 · `high`

$$
f(g(h(s))). s \in S to
$$

- **Source transcription:** `f(g(h(s))). s ∈S to`
- **Context:** is the permutation that sends 1 to 2, 2 to 3, and 3 to 1. Also, for any permutations f, g, h of S, we have Thus, the set of all permutations of S, together with the binary operation [I.2 §2.4] of composition, satis-
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.283 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1) (
```

- **Source transcription:** `(1) (`
- **Context:** tion is (1) (2 5 3) (4 6 7) (8). This has order 3, so the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.283 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
) (8)
```

- **Source transcription:** `) (8)`
- **Context:** tion is (1) (2 5 3) (4 6 7) (8). This has order 3, so the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. mathematical-expression · PDF p.283 · `high`

$$
d \in S_{6}
$$

- **Source transcription:** `d ∈S6`
- **Context:** with an example. Let d ∈S6 be the permutation 1 ↦3,
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.283 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\mapsto 3 \mapsto 6 \mapsto
```

- **Source transcription:** `↦3 ↦6 ↦`
- **Context:** more economically by writing 1 ↦3 ↦6 ↦1, 2 ↦5 ↦
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.283 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
) (4)
```

- **Source transcription:** `) (4)`
- **Context:** tion even further and write d = (1 3 6) (2 5) (4), indi-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. equation-or-identity · PDF p.283 · `high`

$$
\Delta = (x_{1} -x_{2})(x_{1} -x_{3})(x_{2} -x_{3})
$$

- **Source transcription:** `Δ = (x1 -x2)(x1 -x3)(x2 -x3)`
- **Context:** shall take the permutation (1 3 2) to send x1 to x3, x2 to x1, and x3 to x2. Now let Δ be the expression mutations in S3 to Δ in an obvious way: for example, (1 2 3) sends Δ to (x2 -x3)(x2 -x1)(x3 -x1). Notice
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.283 · `high`

$$
(1 2 3) sends \Delta to (x_{2} -x_{3})(x_{2} -x_{1})(x_{3} -x_{1})
$$

- **Source transcription:** `(1 2 3) sends Δ to (x2 -x3)(x2 -x1)(x3 -x1)`
- **Context:** Δ = (x1 -x2)(x1 -x3)(x2 -x3). We can apply permutations in S3 to Δ in an obvious way: for example, that this is just the expression for Δ with two of the brackets, (x1 -x2) and (x1 -x3), reversed. So (1 2 3)
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.283 · `medium`

$$
) (2), (
$$

- **Source transcription:** `) (2), (`
- **Context:** permutations of S3 are ι, (1 2) (3), (1 3) (2), (2 3) (1),
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.283 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
) (1),
```

- **Source transcription:** `) (1),`
- **Context:** permutations of S3 are ι, (1 2) (3), (1 3) (2), (2 3) (1),
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.283 · `medium`

$$
) (3), (
$$

- **Source transcription:** `) (3), (`
- **Context:** permutations of S3 are ι, (1 2) (3), (1 3) (2), (2 3) (1),
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.283 · `high`

$$
(x_{1} -x_{3})
$$

- **Source transcription:** `(x1 -x3)`
- **Context:** brackets, (x1 -x2) and (x1 -x3), reversed. So (1 2 3)
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.283 · `high`

$$
(x_{1} -x_{2})
$$

- **Source transcription:** `(x1 -x2)`
- **Context:** brackets, (x1 -x2) and (x1 -x3), reversed. So (1 2 3)
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.283 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
) (2)
```

- **Source transcription:** `) (2)`
- **Context:** first paragraph are (1 3 2) and (1 3) (2), respectively.)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. mathematical-expression · PDF p.283 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
) (3)
```

- **Source transcription:** `) (3)`
- **Context:** sends Δ to Δ. However, if we apply (1 2) (3) to Δ, we
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. equation-or-identity · PDF p.283 · `high`

$$
(x_{2} -x_{1})(x_{2} -x_{3})(x_{1} -x_{3}) = -\Delta
$$

- **Source transcription:** `(x2 -x1)(x2 -x3)(x1 -x3) = -Δ`
- **Context:** brackets, (x1 -x2) and (x1 -x3), reversed. So (1 2 3) sends Δ to Δ. However, if we apply (1 2) (3) to Δ, we that each permutation in S3 sends Δ to either +Δ or -Δ. Call those permutations that send Δ to +Δ even
- **Transcription note:** clean mathematical typography

### F20. definition · PDF p.283 · `medium`

$$
(1 2) (3), (1 3) (2), \text{and} (2 3) (1)
$$

- **Source transcription:** `(1 2) (3), (1 3) (2), and (2 3) (1)`
- **Context:** permutations and those that send Δ to -Δ odd permutations. Check that ι, (1 2 3), and (1 3 2) are even, while The definition of even and odd permutations for general n is very similar to this example. Let x1,..., xn be
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F21. definition · PDF p.283 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1 6 3) (2 4) (5 8) (7) (9) in S_{9} is (3, 2, 2, 1, 1)
```

- **Source transcription:** `(1 6 3) (2 4) (5 8) (7) (9) in S9 is (3, 2, 2, 1, 1)`
- **Context:** disjoint cycles in the cycle notation for g, in decreasing order. For example, the cycle-shape of the permutation One can define the powers of a permutation f ∈Sn in a natural way—namely, f1= f, f2= ff, f3= f2f,
- **Transcription note:** clean mathematical typography

### F22. definition · PDF p.283 · `high`

$$
(3, 2^{2}, 1^{2}).
$$

- **Source transcription:** `(3, 22, 12).`
- **Context:** disjoint cycles in the cycle notation for g, in decreasing order. For example, the cycle-shape of the permutation One can define the powers of a permutation f ∈Sn in a natural way—namely, f1= f, f2= ff, f3= f2f,
- **Transcription note:** clean mathematical typography

### F23. definition · PDF p.283 · `high`

$$
f \in S_{n}
$$

- **Source transcription:** `f ∈Sn`
- **Context:** One can define the powers of a permutation f ∈Sn
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.283 · `high`

$$
f^{1} = f, f^{2} = ff, f^{3} = f^{2}f,
$$

- **Source transcription:** `f1= f, f2= ff, f3= f2f,`
- **Context:** in a natural way—namely, f1= f, f2= ff, f3= f2f,
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.283 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
) \in S_{4}
```

- **Source transcription:** `) ∈S4`
- **Context:** and so on. For example, if e = (1 2 3 4) ∈S4, then
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. definition · PDF p.283 · `high`

$$
x_{i} -x_{j}
$$

- **Source transcription:** `xi -xj`
- **Context:** 1, 2,..., n. Define Δ to be the product of all xi -xj
- **Transcription note:** clean mathematical typography

### F27. definition · PDF p.283 · `high`

$$
e^{2} = (1 3) (2 4), e^{3} = (1 4 3 2), \text{and} e^{4} = \iota
$$

- **Source transcription:** `e2= (1 3) (2 4), e3= (1 4 3 2), and e4= ι`
- **Context:** in a natural way—namely, f1= f, f2= ff, f3= f2f, and so on. For example, if e = (1 2 3 4) ∈S4, then of a permutation f ∈Sn is defined to be the smallest positive integer r such that fr= ι: that is, the smallest
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.283 · `high`

$$
g \in S_{n}
$$

- **Source transcription:** `g ∈Sn`
- **Context:** permutation g ∈Sn to Δ, and the result will be either
- **Transcription note:** clean mathematical typography

### F29. equation-or-identity · PDF p.283 · `high`

$$
f^{r} = \iota
$$

- **Source transcription:** `fr= ι`
- **Context:** positive integer r such that fr= ι: that is, the smallest
- **Transcription note:** clean mathematical typography

### F30. definition · PDF p.283 · `high`

$$
g(\Delta ) = sgn(g)\Delta
$$

- **Source transcription:** `g(Δ) = sgn(g)Δ`
- **Context:** permutation g ∈Sn to Δ, and the result will be either +Δ or -Δ. Define the signature of g to be the numdefines the signature function sgn : Sn →{+1, -1}.
- **Transcription note:** clean mathematical typography

### F31. definition · PDF p.283 · `high`

$$
(g) \in {+1, -1}
$$

- **Source transcription:** `(g) ∈{+1, -1}`
- **Context:** permutation g ∈Sn to Δ, and the result will be either +Δ or -Δ. Define the signature of g to be the numdefines the signature function sgn : Sn →{+1, -1}.
- **Transcription note:** clean mathematical typography

### F32. definition · PDF p.283 · `high`

$$
S_{n} \to {+1, -1}.
$$

- **Source transcription:** `Sn →{+1, -1}.`
- **Context:** defines the signature function sgn : Sn →{+1, -1}.
- **Transcription note:** clean mathematical typography

### F33. equation-or-identity · PDF p.284 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(g) = +
```

- **Source transcription:** `(g) = +`
- **Context:** Then a permutation g ∈Sn is even if sgn(g) = +1, and
- **Transcription note:** expression appears truncated

### F34. definition · PDF p.284 · `high`

$$
(g) = -1.
$$

- **Source transcription:** `(g) = -1.`
- **Context:** π Then a permutation g ∈Sn is even if sgn(g) = +1, and III.70 It follows easily from the definition that
- **Transcription note:** clean mathematical typography

### F35. definition · PDF p.284 · `high`

$$
(gh) = sgn(g) sgn(h)
$$

- **Source transcription:** `(gh) = sgn(g) sgn(h)`
- **Context:** It follows easily from the definition that What makes one number more fundamental and important, mathematically speaking, than another? Why, for for any g, h ∈Sn, and also that the signature of any
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.284 · `high`

$$
g, h \in S_{n}
$$

- **Source transcription:** `g, h ∈Sn`
- **Context:** for any g, h ∈Sn, and also that the signature of any
- **Transcription note:** clean mathematical typography

### F37. mathematical-expression · PDF p.284 · `high`

$$
(a_{1} a_{2} \cdot \cdot \cdot a_{r} )
$$

- **Source transcription:** `(a1 a2 · · · ar)`
- **Context:** 2-cycle is -1. Since an r-cycle (a1 a2 · · · ar) can be
- **Transcription note:** clean mathematical typography

### F38. mathematical-expression · PDF p.284 · `high`

$$
(a_{1} a_{r} )(a_{1} a_{r - 1} ) \cdot \cdot \cdot (a_{1} a_{2})
$$

- **Source transcription:** `(a1 ar)(a1 ar-1) · · · (a1 a2)`
- **Context:** 2-cycle is -1. Since an r-cycle (a1 a2 · · · ar) can be important than43 really matters about a number is its properties, and in 2-cycles, the signature of the r-cycle is (-1)r-1. Hence,
- **Transcription note:** clean mathematical typography

### F39. mathematical-expression · PDF p.284 · `high`

$$
(-1)^{r - 1}
$$

- **Source transcription:** `(-1)r-1`
- **Context:** 2-cycles, the signature of the r-cycle is (-1)r-1. Hence,
- **Transcription note:** clean mathematical typography

### F40. equation-or-identity · PDF p.284 · `medium`

$$
g \in Ssgn^{n} has cycle-shape(g) = (-1)^{r 1 - 1} (r(-^{1}1, r)^{r}\frac{2}{2}^{-},..., r^{1}\cdot \cdot \cdot ^{k} ()-, then1)^{r k - 1}.
$$

- **Source transcription:** `g ∈Ssgnn has cycle-shape(g) = (-1)r1-1 (r(-11, r)r22-,..., r1· · ·k ()-, then1)rk-1.`
- **Context:** 2-cycles, the signature of the r-cycle is (-1)r-1. Hence, particular any interesting properties it might have that now have to decide what counts as an interesting property: for example, why do we not regard it as interesting
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F41. mathematical-expression · PDF p.284 · `high`

$$
(1^{5}), (2^{2}, 1), (3, 1^{2})
$$

- **Source transcription:** `(15), (22, 1), (3, 12)`
- **Context:** those that have cycle-shape (15), (22, 1), (3, 12), or (5).
- **Transcription note:** clean mathematical typography

### F42. mathematical-expression · PDF p.284 · `medium`

$$
(5).
$$

- **Source transcription:** `(5).`
- **Context:** those that have cycle-shape (15), (22, 1), (3, 12), or (5).
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F43. inequality · PDF p.284 · `high`

$$
n \ge 5, A_{n}
$$

- **Source transcription:** `n ⩾5, An`
- **Context:** because of the fact that, for n ⩾5, An is a simple
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.282-284 · `medium`

For any set S, the identity function ι : S → S, defined by ι(s) = s for all s ∈ S, is a permutation of S; and if f is a permutation of S, then there is an inverse permutation f - 1 that sends everything back to where it came from and therefore satisfies ff - 1 = f - 1 f = ι.

### T2. Formula / identity · PDF p.282-284 · `medium`

The alternating groups are very important examples of finite groups, because of the fact that, for n ⩾ 5, A n is a simple group—that is, its only normal subgroups [I.3 §3.3] are the identity subgroup and A n itself (see the classification of finite simple groups [V.7]).


## Mathematical concept inventory

- **Martin W. Liebeck — Martin W. Liebeck** · PDF p.282
- **inverse — inverse** · PDF p.283
- **symmetric group — symmetric 群** · PDF p.283
- **of degree — degree** · PDF p.283
- **cycle notation — cycle notation** · PDF p.283
- **cycle — cycle** · PDF p.283
- **disjoint — disjoint** · PDF p.283
- **cycle-shape — cycle-shape** · PDF p.283
- **powers — powers** · PDF p.283
- **order — order** · PDF p.283
- **even — even** · PDF p.283
- **odd — odd** · PDF p.283
- **permutations — permutations** · PDF p.283
- **odd permu- — odd permu** · PDF p.283
- **tations — tations** · PDF p.283
- **signature — signature** · PDF p.283
- **every — every** · PDF p.284
- **alternating — alternating** · PDF p.284
- **group of degree — degree的群** · PDF p.284
- **simple — simple** · PDF p.284
- **can — 能够** · PDF p.284

## Expanded source cross-references

### R1. Binary Operations (I.2 §2.4)

- **Chinese title:** Binary Operations
- **Graph node:** `section-core-axiom-2-4-binary-operations-6c87fa7`
- **Occurrences:** 1
- **Evidence PDF pages:** 283
> Thus, the set of all permutations of S, together with the binary operation [I.2 §2.4] of composition, satisfies the axioms for a group [I.3 §2.1]. In particular, S n is

### R2. Groups (I.3 §2.1)

- **Chinese title:** Groups
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **Occurrences:** 1
- **Evidence PDF pages:** 283
> the binary operation [I.2 §2.4] of composition, satisfies the axioms for a group [I.3 §2.1]. In particular, S n is a finite group of size n!, known as the symmetric group

### R3. Quotients (I.3 §3.3)

- **Chinese title:** Quotients
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b`
- **Occurrences:** 1
- **Evidence PDF pages:** 284
> because of the fact that, for n ⩾ 5, A n is a simple group—that is, its only normal subgroups [I.3 §3.3] are the identity subgroup and A n itself (see the clas-

### R4. The Classification of Finite Simple Groups (V.7)

- **Chinese title:** 有限单群分类
- **Graph node:** `result-finite-simple-groups`
- **Occurrences:** 1
- **Evidence PDF pages:** 284
> are the identity subgroup and A n itself (see the classification of finite simple groups [V.7]). For example, A 5 is a simple group of size 60, and in fact is the


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
