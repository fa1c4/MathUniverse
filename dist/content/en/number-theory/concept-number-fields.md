---
id: concept-number-fields
lang: en
name: Number Fields
name_other: 数域
name_cn: 数域
name_en: Number Fields
kind: concept
kind_label: Mathematical concept
branch: number-theory
branch_name: Number Theory
summary: Number Fields is presented as a central concept associated with Number Theory. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 有理数域的有限扩张，是代数数论的基本对象。
summary_en: Number Fields is presented as a central concept associated with Number Theory. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- number field
- quadratic fields
- cyclotomic fields
- integer
- monic
- class number
- optimization
- finiteness theorems
- objective function
- line
- plane
- Dirichlet’s unit theorem
- unit
- is
- at least
- gradient
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: III.63
book_page: 254
book_page_end: 255
pdf_page: 277
pdf_page_end: 278
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#facc15'
keywords:
- 数域
- Number Fields
- III.63
- 数论
- Number Theory
- Ben Green
- number field
- quadratic fields
- cyclotomic fields
- integer
- monic
- class number
- optimization
- finiteness theorems
- objective function
- line
- plane
- Dirichlet’s unit theorem
- unit
- is
- at least
- gradient
source_synopsis_en: Number Fields is presented as a central concept associated with Number Theory. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: e6f2b41300108fd8b59d9fdb89d482b2ee7a1299ce2993a347b13d8110dd053e
source_character_count: null
content_path: en/number-theory/concept-number-fields.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: belongs to
  note: Number Fields belongs to Number Theory.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-field-algebraic-numbers-7-class-numbers-and-the-unique-factorization-prope-7135c62
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Number Fields to Class Numbers and the Unique Factorization Property (IV.1 §7);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 278
  count: 1
  evidence_en:
  - factorization fails” in the number field K . (See algebraic numbers [IV.1 §7] for more details.) The fact that it is finite
    is one of the two basic finiteness theorems in
- target: result-fermat-last
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Number Fields to Fermat’s Last Theorem (V.10); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 278
  count: 1
  evidence_en:
  - For more about some of the topics discussed in this article, see fermat’s last theorem [V.10].
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Number Fields to Fields (I.3 §2.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 277
  count: 1
  evidence_en:
  - Q , the field of rational numbers. This means that K is a field [I.3 §2.2] that is finite dimensional when one regards
    it as a vector space [I.3 §2.3] over Q . The fol-
- target: section-concept-rings-ideals-modules-2-ideals-df68032
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Number Fields to Ideals (III.81 §2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 278
  count: 1
  evidence_en:
  - by embedding O K into a larger set, which consists of objects called ideals [III.81 §2]. There is a natural equivalence
    relation [I.2 §2.3] that one can place on
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Number Fields to Relations (I.2 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 278
  count: 1
  evidence_en:
  - of objects called ideals [III.81 §2]. There is a natural equivalence relation [I.2 §2.3] that one can place on these ideals,
    and the number of equivalence classes,
- target: section-concept-rings-ideals-modules-1-rings-f9476d9
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Number Fields to Rings (III.81 §1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 277
  count: 1
  evidence_en:
  - and b . The set of integers in K is often denoted by O K , and it forms a ring [III.81 §1]. Unfortunately, factorizations
    such as (1) are not as
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Number Fields to Vector Spaces (I.3 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 277
  count: 1
  evidence_en:
  - a field [I.3 §2.2] that is finite dimensional when one regards it as a vector space [I.3 §2.3] over Q . The following
    alternative description is somewhat more con-
math_content_version: 0.5.0
source_catalog_id: concept-number-fields
definition_count: 5
theory_statement_count: 3
formula_count: 39
concept_marker_count: 18
expanded_reference_count: 7
formula_confidence:
  high: 12
  low: 25
  medium: 2
---

# Number Fields

> 中文：**数域**

## Overview

Number Fields is presented as a central concept associated with Number Theory. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Number Theory**
- Source location: **III.63**
- Printed page: **254**
- PDF page: **277**
- Author: **Ben Green**

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Number Theory**: Number Fields belongs to Number Theory.
- **book cross-reference** → **Class Numbers and the Unique Factorization Property**: The source explicitly points from Number Fields to Class Numbers and the Unique Factorization Property (1 aggregated occurrence).
- **book cross-reference** → **Fermat's Last Theorem**: The source explicitly points from Number Fields to Fermat's Last Theorem (1 aggregated occurrence).
- **book cross-reference** → **Fields**: The source explicitly points from Number Fields to Fields (1 aggregated occurrence).
- **book cross-reference** → **Ideals**: The source explicitly points from Number Fields to Ideals (1 aggregated occurrence).
- **book cross-reference** → **Relations**: The source explicitly points from Number Fields to Relations (1 aggregated occurrence).
- **book cross-reference** → **Rings**: The source explicitly points from Number Fields to Rings (1 aggregated occurrence).
- **book cross-reference** → **Vector Spaces**: The source explicitly points from Number Fields to Vector Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Number Fields: complete mathematical theory card

> 中文: **数域**

## Source and coverage

- **Source location:** III.63
- **Branch:** number-theory
- **Definition statements:** 5
- **Theory statements:** 3
- **Formulae:** 39
- **Concept markers:** 18
- **Explicit references:** 7

## Rigorous definitions and definitional statements

### D1. is

- **Chinese term:** 是
- **Evidence:** PDF p.277-278; confidence `medium`

This means that K is a field [I.3 §2.2] that is finite dimensional when one regards it as a vector space [I.3 §2.3] over Q.

### D2. is

- **Chinese term:** 是
- **Evidence:** PDF p.277-278; confidence `medium`

(In other words, K consists of numbers like α 2 1 α 3 /(α 2 2 + 7).) Then it turns out that K is a num- III.

### D3. integer

- **Chinese term:** 整数
- **Evidence:** PDF p.277-278; confidence `medium`

The set of integers in K is often denoted by O K, and it forms a ring [III.81 §1].

### D4. optimization

- **Chinese term:** 优化
- **Evidence:** PDF p.277-278; confidence `medium`

Optimization and Lagrange Multipliers Amazingly, unique factorization may be restored by embedding O K into a larger set, which consists of objects called ideals [III.81 §2].

### D5. is

- **Chinese term:** 是
- **Evidence:** PDF p.277-278; confidence `medium`

Dirichlet’s theorem states that this group has finite rank, which means that it is generated by finitely many of its elements. √ If d > 0 is squarefree and if K = Q (d), then U K has rank 1.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.277 · `high`

$$
\mathbb{Q}(\alpha _{1},..., \alpha _{k})
$$

- **Source transcription:** `Q(α1,..., αk)`
- **Context:** by Q(α1,..., αk). Conversely, every number field is of
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d : a, b \in \mathbb{Q}}, where d d) = {a +
```

- **Source transcription:** `d : a, b ∈Q}, where dd) = {a +`
- **Context:** √ ratic fields. These are fields of the form Q(important to stress, may be negative) that is squarefree. This last condition tells us that d has no nontriv-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.277 · `high`

$$
\mathbb{Q}(\zeta _{m} ).
$$

- **Source transcription:** `Q(ζm).`
- **Context:** root of unity ζm (which, for concreteness, one could take to be e2πi/m) and “adjoin” it to Q, obtaining the Why consider number fields? Historically, an important reason is that they allow us to factorize certain
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2} = 2^{n} -
```

- **Source transcription:** `x2= 2n-`
- **Context:** Nagell equation x2= 2n-7 may be factorized as
- **Transcription note:** expression appears truncated

### F5. equation-or-identity · PDF p.277 · `high`

$$
(x + -7)(x - -7) = 2^{n}
$$

- **Source transcription:** `(x +-7)(x --7) = 2n`
- **Context:** √ if we allow coefficients in the field Q(
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-7)
```

- **Source transcription:** `-7)`
- **Context:** √ if we allow coefficients in the field Q(Fermat equation xn+ yn= znis equivalent to xn= (z -y)(z -ζny) · · · (z -ζn-1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. equation-or-identity · PDF p.277 · `high`

$$
x^{n} + y^{n} = z^{n}
$$

- **Source transcription:** `xn+ yn= zn`
- **Context:** Fermat equation xn+ yn= znis equivalent to
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{n} = (z -y)(z -\zeta _{n}y) \cdot \cdot \cdot (z -\zeta ^{n - 1}
```

- **Source transcription:** `xn= (z -y)(z -ζny) · · · (z -ζn-1`
- **Context:** -7), while the Fermat equation xn+ yn= znis equivalent to y) (1)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.277 · `high`

$$
\mathbb{Q}(\zeta _{n}).
$$

- **Source transcription:** `Q(ζn).`
- **Context:** if we allow coefficients in the field Q(ζn).
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d \equiv 1 (
```

- **Source transcription:** `d ≡1 (`
- **Context:** for integers a and b, unless d ≡1 (mod 4), in which
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. mathematical-expression · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a + b(^{1}
```

- **Source transcription:** `a + b(1`
- **Context:** bers of the form a + b(1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. mathematical-expression · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(_{2}1 + d))
```

- **Source transcription:** `2(1 +d))`
- **Context:** √ bers of the form a + b(1 and b. The set of integers in K is often denoted by OK, and it forms a ring [III.81 §1].
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. equation-or-identity · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\cdot 3 = (1 +
```

- **Source transcription:** `· 3 = (1 +`
- **Context:** √ -5)(1 - -5) in the field Q(
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-5).
```

- **Source transcription:** `-5).`
- **Context:** -5)(1 - -5) in the field Q(The numbers on both sides are integers in this field, and it is not possible to decompose any of them any
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. mathematical-expression · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-5)(1 - -5)
```

- **Source transcription:** `-5)(1 --5)`
- **Context:** √ ple, 2 · 3 = (1 + -5). The numbers on both sides are integers in this field,
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F16. mathematical-expression · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\alpha _{1 3}/(\alpha ^{2}
```

- **Source transcription:** `1α3/(α2`
- **Context:** the αi. (In other words, K consists of numbers like α2 2+ 7).) Then it turns out that K is a num- III. Mathematical Concepts
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. mathematical-expression · PDF p.277 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+_{2} 7)
```

- **Source transcription:** `2+ 7)`
- **Context:** 2+ 7).) Then it turns out that K is a num-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. equation-or-identity · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
h(K) =
```

- **Source transcription:** `h(K) =`
- **Context:** When h(K) = 1, the integers OK themselves enjoy
- **Transcription note:** expression appears truncated

### F19. mathematical-expression · PDF p.278 · `high`

$$
f(x^{\\text{prime}})
$$

- **Source transcription:** `f(x′)`
- **Context:** we can find some value x′close to x for which f(x′) is
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.278 · `high`

$$
f^{\\text{prime}}(x) = 0.
$$

- **Source transcription:** `f′(x) = 0.`
- **Context:** just at the values of f(x) for which f′(x) = 0.
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-163)) =
```

- **Source transcription:** `-163)) =`
- **Context:** √ The fact that h(Q(of more than one variable, such as, for example, the some remarkable facts. For example, the polynomial
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
h(\mathbb{Q}(
```

- **Source transcription:** `h(Q(`
- **Context:** The fact that h(Q(
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F23. mathematical-expression · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2} + x +
```

- **Source transcription:** `x2+ x +`
- **Context:** x2+ x + 41 takes prime values when x = 0, 1,..., 39
- **Transcription note:** expression appears truncated

### F24. equation-or-identity · PDF p.278 · `high`

$$
x = 0, 1,..., 39
$$

- **Source transcription:** `x = 0, 1,..., 39`
- **Context:** x2+ x + 41 takes prime values when x = 0, 1,..., 39
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\times 41 = 163 +
```

- **Source transcription:** `× 41 = 163 +`
- **Context:** (observe that 4 × 41 = 163 + 1), and the number eπ
- **Transcription note:** expression appears truncated

### F26. inequality · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d), d >
```

- **Source transcription:** `d), d >`
- **Context:** √ not there are infinitely many fields Q((x, y) of the plane, so now it is a surface instead of a class number 1. Gauss and many subsequent authors
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. mathematical-expression · PDF p.278 · `high`

$$
y \in O_{K}
$$

- **Source transcription:** `y ∈OK`
- **Context:** ply some x ∈OK such that there exists y ∈OK with
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.278 · `high`

$$
x \in O_{K}
$$

- **Source transcription:** `x ∈OK`
- **Context:** ply some x ∈OK such that there exists y ∈OK with
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.278 · `high`

$$
h \text{and} k, F(x + h, y + k)
$$

- **Source transcription:** `h and k, F(x + h, y + k)`
- **Context:** √ there can certainly be others: for example, 17 -12
- **Transcription note:** clean mathematical typography

### F30. mathematical-expression · PDF p.278 · `medium`

$$
(x, y)
$$

- **Source transcription:** `(x, y)`
- **Context:** √ there can certainly be others: for example, 17 -12
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F31. mathematical-expression · PDF p.278 · `medium`

$$
2) (\text{since} its reciprocal is 17 + 12
$$

- **Source transcription:** `2) (since its reciprocal is 17 + 12`
- **Context:** √ is a unit in Q(2). be approximately equal to F(x, y) plus a function of
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F32. inequality · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d > 0 is squarefree and if K =\mathbb{Q}(
```

- **Source transcription:** `d > 0 is squarefree and if K = Q(`
- **Context:** √ explained in some fundamental mathematical defd), then UK initions [I.3 §5.3], the derivative of F at (x, y) is this
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F33. mathematical-expression · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d), then U_{K}
```

- **Source transcription:** `d), then UK`
- **Context:** explained in some fundamental mathematical def- If d > 0 is squarefree and if K = Q(initions [I.3 §5.3], the derivative of F at (x, y) is this has rank 1. When d ̸≡1 (mod 4), the fact that it has
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F34. mathematical-expression · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d ̸\equiv 1 (
```

- **Source transcription:** `d ̸≡1 (`
- **Context:** has rank 1. When d ̸≡1 (mod 4), the fact that it has
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F35. equation-or-identity · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2} -dy^{2} =
```

- **Source transcription:** `x2-dy2=`
- **Context:** Pell equation x2-dy2= 1 always has a nontrivial
- **Transcription note:** expression appears truncated

### F36. mathematical-expression · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x -y
```

- **Source transcription:** `(x -y`
- **Context:** 2 in Q(2) is written ∇F(x, y). In vector notation (writing x for corresponds to the solution x = 17, y = 12 of the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F37. equation-or-identity · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
d)(x +y d) = 1. The unit 17-12
```

- **Source transcription:** `d)(x +yd) = 1. The unit 17-12`
- **Context:** √ the gradient of the function F at the point (x, y) and 2 in Q(2)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. equation-or-identity · PDF p.278 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x = 17, y =
```

- **Source transcription:** `x = 17, y =`
- **Context:** corresponds to the solution x = 17, y = 12 of the
- **Transcription note:** expression appears truncated

### F39. equation-or-identity · PDF p.278 · `high`

$$
x^{2} -2y^{2} = 1.
$$

- **Source transcription:** `x2-2y2= 1.`
- **Context:** is written ∇F(x, y). In vector notation (writing x for corresponds to the solution x = 17, y = 12 of the (x, y) and h for (h, k)), the approximation to F near (x, y) is
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.277-278 · `high`

The second basic finiteness result in algebraic number theory is Dirichlet’s unit theorem.

### T2. Theorem · PDF p.277-278 · `high`

Dirichlet’s theorem states that this group has finite rank, which means that it is generated by finitely many of its elements. √ If d > 0 is squarefree and if K = Q (d), then U K has rank 1.

### T3. Theorem · PDF p.277-278 · `high`

For more about some of the topics discussed in this article, see fermat’s last theorem [V.10].


## Mathematical concept inventory

- **Ben Green — Ben Green** · PDF p.277
- **number field — 数域** · PDF p.277
- **quad- — quad** · PDF p.277
- **ratic fields — ratic 域** · PDF p.277
- **cyclotomic fields — cyclotomic 域** · PDF p.277
- **integer — 整数** · PDF p.277
- **monic — monic** · PDF p.277
- **class number — class 数** · PDF p.278
- **optimization — 优化** · PDF p.278
- **finiteness theorems — 有限性定理** · PDF p.278
- **objective function — objective 函数** · PDF p.278
- **line — 直线** · PDF p.278
- **plane — plane** · PDF p.278
- **Dirichlet’s unit theorem — Dirichlet’s unit 定理** · PDF p.278
- **unit — unit** · PDF p.278
- **is — 是** · PDF p.278
- **at least — 在 least** · PDF p.278
- **gradient — gradient** · PDF p.278

## Expanded source cross-references

### R1. Relations (I.2 §2.3)

- **Chinese title:** Relations
- **Graph node:** `section-core-axiom-2-3-relations-a58f68b`
- **Occurrences:** 1
- **Evidence PDF pages:** 278
> of objects called ideals [III.81 §2]. There is a natural equivalence relation [I.2 §2.3] that one can place on these ideals, and the number of equivalence classes,

### R2. Fields (I.3 §2.2)

- **Chinese title:** Fields
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f`
- **Occurrences:** 1
- **Evidence PDF pages:** 277
> Q, the field of rational numbers. This means that K is a field [I.3 §2.2] that is finite dimensional when one regards it as a vector space [I.3 §2.3] over Q. The fol-

### R3. Vector Spaces (I.3 §2.3)

- **Chinese title:** Vector Spaces
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **Occurrences:** 1
- **Evidence PDF pages:** 277
> a field [I.3 §2.2] that is finite dimensional when one regards it as a vector space [I.3 §2.3] over Q. The following alternative description is somewhat more con-

### R4. Rings (III.81 §1)

- **Chinese title:** Rings
- **Graph node:** `section-concept-rings-ideals-modules-1-rings-f9476d9`
- **Occurrences:** 1
- **Evidence PDF pages:** 277
> and b. The set of integers in K is often denoted by O K, and it forms a ring [III.81 §1]. Unfortunately, factorizations such as (1) are not as

### R5. Ideals (III.81 §2)

- **Chinese title:** Ideals
- **Graph node:** `section-concept-rings-ideals-modules-2-ideals-df68032`
- **Occurrences:** 1
- **Evidence PDF pages:** 278
> by embedding O K into a larger set, which consists of objects called ideals [III.81 §2]. There is a natural equivalence relation [I.2 §2.3] that one can place on

### R6. Class Numbers and the Unique Factorization Property (IV.1 §7)

- **Chinese title:** Class Numbers and the Unique Factorization Property
- **Graph node:** `section-field-algebraic-numbers-7-class-numbers-and-the-unique-factorization-prope-7135c62`
- **Occurrences:** 1
- **Evidence PDF pages:** 278
> factorization fails” in the number field K. (See algebraic numbers [IV.1 §7] for more details.) The fact that it is finite is one of the two basic finiteness theorems in

### R7. Fermat’s Last Theorem (V.10)

- **Chinese title:** 费马大定理
- **Graph node:** `result-fermat-last`
- **Occurrences:** 1
- **Evidence PDF pages:** 278
> For more about some of the topics discussed in this article, see fermat’s last theorem [V.10].


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
