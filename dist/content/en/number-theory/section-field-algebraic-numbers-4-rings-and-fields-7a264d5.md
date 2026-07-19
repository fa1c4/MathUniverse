---
id: section-field-algebraic-numbers-4-rings-and-fields-7a264d5
lang: en
name: Rings and Fields
name_other: 环与域
name_cn: 环与域
name_en: Rings and Fields
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Rings and Fields.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
summary_cn: 本节围绕“环与域”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Rings and Fields.” It is indexed as part of Number Theory and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- ring
- field
- rings of algebraic integers
- Gaussian integers
- unit
- irreducible
- unique factorization property
- symmetry
- algebraic conjugate
- norm
- multiplicative
- splits
- remains prime
- ramifies
- rule
- splitting law
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.1 §4
book_page: 317
book_page_end: 319
pdf_page: 340
pdf_page_end: 342
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 环与域
- Rings and Fields
- IV.1 §4
- 代数数论
- Algebraic Numbers
- ring
- field
- rings of algebraic integers
- Gaussian integers
- unit
- irreducible
- unique factorization property
- symmetry
- algebraic conjugate
- norm
- multiplicative
- splits
- remains prime
- ramifies
- rule
- splitting law
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 094b3601eb010709a0a3952b01e25e7008f9861d36b92881ae17fcb21bff2c37
source_character_count: 6217
content_path: en/number-theory/section-field-algebraic-numbers-4-rings-and-fields-7a264d5.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: belongs to
  note: Rings and Fields is a source-section node nested under Algebraic Numbers.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Rings and Fields to Fields (I.3 §2.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 341
  count: 1
  evidence_en:
  - b ̸= 0), then we say that R is a field . (These concepts are discussed further in fields [I.3 §2.2] and rings, ideals,
    and modules [III.81].) The ring Z of ordinary
- target: result-fundamental-arithmetic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Rings and Fields to The Fundamental Theorem of Arithmetic (V.14); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 341
  count: 1
  evidence_en:
  - vided its proof (see the fundamental theorem of arithmetic [V.14]). It is easy to see that there are only four units in
- target: concept-rings-ideals-modules
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Rings and Fields to Rings, Ideals, and Modules (III.81); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 341
  count: 1
  evidence_en:
  - are discussed further in fields [I.3 §2.2] and rings, ideals, and modules [III.81].) The ring Z of ordinary integers,
    { 0 , ± 1 , ± 2 , . . . } is our “founding example” of a
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-4-rings-and-fields-7a264d5
definition_count: 2
theory_statement_count: 2
formula_count: 25
concept_marker_count: 16
expanded_reference_count: 3
formula_confidence:
  low: 5
  medium: 5
  high: 15
---

# Rings and Fields

> 中文：**环与域**

## Overview

Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Rings and Fields.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.1 §4**
- Printed page: **317**
- PDF page: **340**
- Author: **Barry Mazur**
- Parent article: **Algebraic Numbers** / 代数数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Algebraic Numbers**: Rings and Fields is a source-section node nested under Algebraic Numbers.
- **book cross-reference** → **Fields**: The source explicitly points from Rings and Fields to Fields (1 aggregated occurrence).
- **book cross-reference** → **Fundamental Theorem of Arithmetic**: The source explicitly points from Rings and Fields to Fundamental Theorem of Arithmetic (1 aggregated occurrence).
- **book cross-reference** → **Rings, Ideals, and Modules**: The source explicitly points from Rings and Fields to Rings, Ideals, and Modules (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Rings and Fields: complete mathematical theory card

> 中文: **Rings and Fields**

## Source and coverage

- **Source location:** IV.1 §4
- **Branch:** number-theory
- **Definition statements:** 2
- **Theory statements:** 2
- **Formulae:** 25
- **Concept markers:** 16
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. field

- **Chinese term:** 域
- **Evidence:** PDF p.340-342; confidence `medium`

If such a ring R has the further property that it is closed under division by nonzero elements (i.e., if a/b is again in R whenever a and b are, and b ̸= 0), then we say that R is a field.

### D2. Gaussian integers

- **Chinese term:** Gaussian 整数
- **Evidence:** PDF p.340-342; confidence `medium`

For example, when d = - 1 the corresponding ring R - 1, usually referred to as the ring of Gaussian integers, consists of the set of complex numbers whose real and imaginary parts are ordinary integers.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.341 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-2 + i -1 +
```

- **Source transcription:** `-2 + i-1 +`
- **Context:** IV. Branches of Mathematics + i 1 + i
- **Transcription note:** expression appears truncated

### F2. mathematical-expression · PDF p.341 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
1 + i 2 +
```

- **Source transcription:** `1 + i2 +`
- **Context:** -1 + i + i -2 -1
- **Transcription note:** expression appears truncated

### F3. mathematical-expression · PDF p.341 · `medium`

$$
-2 -1
$$

- **Source transcription:** `-2-1`
- **Context:** 1 + i 2 + i -2 - i -1 - i
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.341 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-2 - i -1 -
```

- **Source transcription:** `-2 - i-1 -`
- **Context:** -2 -1 - i 1 - i
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.341 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
1 - i 2 -
```

- **Source transcription:** `1 - i2 -`
- **Context:** -1 - i - i Figure 2 The Gaussian integers are the vertices of this lattice of squares tiling the complex plane.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.341 · `medium`

$$
{0, \pm 1, \pm 2,... }
$$

- **Source transcription:** `{0, ±1, ±2,...}`
- **Context:** integers, {0, ±1, ±2,...} is our “founding example” of a
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.341 · `high`

$$
a + b\tau _{d}
$$

- **Source transcription:** `a + bτd`
- **Context:** set of all numbers of the form a + bτd where a and b
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.341 · `high`

$$
-1 + -3
$$

- **Source transcription:** `-1 + -3`
- **Context:** this lattice of squares tiling the complex plane. τ -3
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.341 · `medium`

$$
- -3 1 - -3
$$

- **Source transcription:** `--31 - -3`
- **Context:** -1 +1 τ
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.342 · `high`

$$
\alpha = u+v
$$

- **Source transcription:** `α = u+v`
- **Context:** ally, for rational numbers u and v, it sends α = u+v
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.342 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\alpha ^{′} = u -
```

- **Source transcription:** `α′= u -`
- **Context:** to what we may call its algebraic conjugate α′= u -
- **Transcription note:** expression appears truncated

### F12. mathematical-expression · PDF p.342 · `high`

$$
(_{2}1 + -3)
$$

- **Source transcription:** `2(1 +-3)`
- **Context:** to what we may call its algebraic conjugate α′= u - only six units in the ring R-3, namely ±1, ±1 √
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.342 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(_{2}1 -
```

- **Source transcription:** `2(1 -`
- **Context:** √ and ±1 -3); multiplication by any of these units v
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. equation-or-identity · PDF p.342 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\tau _{d} =
```

- **Source transcription:** `τd =`
- **Context:** quadratic irrationalities τd: if d is not congruent to 1 factorize as products of irreducible elements in Rd? We if d is congruent to 1 modulo 4, then τd =1 will see shortly that if a prime number does factorize
- **Transcription note:** expression appears truncated

### F15. equation-or-identity · PDF p.342 · `high`

$$
\tau _{d} =^{1}
$$

- **Source transcription:** `τd =1`
- **Context:** if d is congruent to 1 modulo 4, then τd =1
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.342 · `high`

$$
\alpha \beta + 2\gamma ^{2}
$$

- **Source transcription:** `αβ + 2γ2`
- **Context:** like αβ + 2γ2, where α, β, and γ are numbers in Rd,
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.342 · `high`

$$
13172952 = = = = = ( ( ( ( (11221 + + + + + i 2i 3i 4i 5i)()()()()(1 -1212 - - - -i),2i3i4i5i),),),),
$$

- **Source transcription:** `13172952 = = = = = (((((11221 + + + + + i 2i 3i 4i 5i)()()()()(1 -1212 - - - -i),2i3i4i5i),),),),`
- **Context:** out the algebraic conjugate of a polynomial expression like αβ + 2γ2, where α, β, and γ are numbers in Rd,... τd =
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.342 · `high`

$$
\alpha ^{\\text{prime}}\beta ^{\\text{prime}}+ 2\gamma ^{\\text{prime} 2}.
$$

- **Source transcription:** `α′β′+ 2γ′2.`
- **Context:** conjugate, obtaining the expression α′β′+ 2γ′2.
- **Transcription note:** clean mathematical typography

### F19. definition · PDF p.342 · `high`

$$
\alpha = x+y\tau _{d}
$$

- **Source transcription:** `α = x+yτd`
- **Context:** ber α = x+yτd in Rd is its norm N(α), which is defined
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.342 · `high`

$$
x^{2} -dy^{2}
$$

- **Source transcription:** `x2-dy2`
- **Context:** to be the product αα′. This equals x2-dy2when
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.342 · `high`

$$
N(\alpha \beta ) = N(\alpha )N(\beta )
$$

- **Source transcription:** `N(αβ) = N(α)N(β)`
- **Context:** N(αβ) = N(α)N(β), as you can directly check by mul-
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.342 · `high`

$$
\alpha \in R_{d}
$$

- **Source transcription:** `α ∈Rd`
- **Context:** Rd. In fact, an element α ∈Rd is a unit if and only if
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.342 · `high`

$$
N(\alpha ) = \alpha \alpha ^{\\text{prime}} = \pm
$$

- **Source transcription:** `N(α) = αα′= ±`
- **Context:** N(α) = αα′= ±1; in other words, the units are given
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.342 · `high`

$$
\beta = 1/\alpha,
$$

- **Source transcription:** `β = 1/α,`
- **Context:** α = x+yτd is a unit in Rd, then its reciprocal, β = 1/α,
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.342 · `high`

$$
\alpha \beta = 1.
$$

- **Source transcription:** `αβ = 1.`
- **Context:** must also be in Rd, and, of course, we have αβ = 1.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.340-342 · `high`

That this unique factorization property for integers actually required proof was itself a hard-won realization of Gauss, who also provided its proof (see the fundamental theorem of arithmetic [V.14]).

### T2. Theory statement · PDF p.340-342 · `high`

In general, an elementary computable rule that says which primes split and which do not in a ring of algebraic integers such as R d is referred to as a splitting law for the ring of algebraic integers in question.


## Mathematical concept inventory

- **ring — 环** · PDF p.341
- **field — 域** · PDF p.341
- **rings of algebraic integers — 代数整数的环** · PDF p.341
- **Gaussian integers — Gaussian 整数** · PDF p.341
- **unit — unit** · PDF p.341
- **irreducible — irreducible** · PDF p.341
- **unique factorization property — 唯一因子分解性质** · PDF p.341
- **symmetry — 对称性** · PDF p.342
- **algebraic conjugate — 代数 conjugate** · PDF p.342
- **norm — norm** · PDF p.342
- **multiplicative — multiplicative** · PDF p.342
- **splits — splits** · PDF p.342
- **remains prime — remains prime** · PDF p.342
- **ramifies — ramifies** · PDF p.342
- **rule — rule** · PDF p.342
- **splitting law — splitting law** · PDF p.342

## Expanded source cross-references

### R1. Fields (I.3 §2.2)

- **Chinese title:** Fields
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f`
- **Occurrences:** 1
- **Evidence PDF pages:** 341
> b ̸= 0), then we say that R is a field. (These concepts are discussed further in fields [I.3 §2.2] and rings, ideals, and modules [III.81].) The ring Z of ordinary

### R2. Rings, Ideals, and Modules (III.81)

- **Chinese title:** 环、理想与模
- **Graph node:** `concept-rings-ideals-modules`
- **Occurrences:** 1
- **Evidence PDF pages:** 341
> are discussed further in fields [I.3 §2.2] and rings, ideals, and modules [III.81].) The ring Z of ordinary integers, {0, ± 1, ± 2,...} is our “founding example” of a

### R3. The Fundamental Theorem of Arithmetic (V.14)

- **Chinese title:** 算术基本定理
- **Graph node:** `result-fundamental-arithmetic`
- **Occurrences:** 1
- **Evidence PDF pages:** 341
> vided its proof (see the fundamental theorem of arithmetic [V.14]). It is easy to see that there are only four units in


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
