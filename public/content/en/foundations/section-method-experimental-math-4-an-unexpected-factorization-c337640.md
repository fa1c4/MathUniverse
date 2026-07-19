---
id: section-method-experimental-math-4-an-unexpected-factorization-c337640
lang: en
name: An Unexpected Factorization
name_other: 一个意外的因子分解
name_cn: 一个意外的因子分解
name_en: An Unexpected Factorization
kind: section
kind_label: Source section
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: 'Within “Mathematics: An Experimental Science,” this section develops the topic''s definitions, questions, examples,
  and conceptual relationships for “An Unexpected Factorization.” It is indexed as part of Foundations, Logic & Set Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.'
summary_cn: 本节围绕“一个意外的因子分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及基础、逻辑与集合知识体系中的位置。
summary_en: 'Within “Mathematics: An Experimental Science,” this section develops the topic''s definitions, questions, examples,
  and conceptual relationships for “An Unexpected Factorization.” It is indexed as part of Foundations, Logic & Set Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- Toeplitz
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: VIII.5 §4
book_page: 995
book_page_end: 997
pdf_page: 1018
pdf_page_end: 1020
author: Herbert S. Wilf
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 一个意外的因子分解
- An Unexpected Factorization
- VIII.5 §4
- 实验数学
- 'Mathematics: An Experimental Science'
- Toeplitz
source_synopsis_en: ''
outline: []
parent: method-experimental-math
parent_article: method-experimental-math
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 3710cb9fec3ffaeb3d29af0c7f5ed72ed57291bc0a7b7bd7d5c898dbf041560b
source_character_count: 5575
content_path: en/foundations/section-method-experimental-math-4-an-unexpected-factorization-c337640.md
relations:
- target: method-experimental-math
  type: belongs_to
  label: belongs to
  note: An Unexpected Factorization is a source-section node nested under Mathematics as an Experimental Science.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-method-experimental-math-4-an-unexpected-factorization-c337640
definition_count: 2
theory_statement_count: 3
formula_count: 26
concept_marker_count: 1
expanded_reference_count: 0
formula_confidence:
  high: 22
  medium: 1
  low: 3
---

# An Unexpected Factorization

> 中文：**一个意外的因子分解**

## Overview

Within “Mathematics: An Experimental Science,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “An Unexpected Factorization.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **VIII.5 §4**
- Printed page: **995**
- PDF page: **1018**
- Author: **Herbert S. Wilf**
- Parent article: **Mathematics as an Experimental Science** / 实验数学

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **Mathematics as an Experimental Science**: An Unexpected Factorization is a source-section node nested under Mathematics as an Experimental Science.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# An Unexpected Factorization: complete mathematical theory card

> 中文: **An Unexpected Factorization**

## Source and coverage

- **Source location:** VIII.5 §4
- **Branch:** foundations
- **Definition statements:** 2
- **Theory statements:** 3
- **Formulae:** 26
- **Concept markers:** 1
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.1018-1020; confidence `medium`

Can we say anything in general about what the factors mean?

### D2. Toeplitz

- **Chinese term:** Toeplitz
- **Evidence:** PDF p.1018-1020; confidence `high`

The key point, as it turns out, is that in Gessel’s determinant (5), the matrix entries depend only on | i - j | (such a matrix is called a Toeplitz matrix).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.1019 · `high`

$$
-^{0}-3I2^{2}I+\frac{1}{2} 4_{2}+I_{0}- II\frac{4}{1}_{1}2I+I_{2}^{2} 4I_{3 2}I -^{0}+I^{2}2 II\frac{4}{2}_{1}I-_{2}2I^{3}
$$

- **Source transcription:** `0--3I22I+21 42+I0- II1412I+I22 4I32I -0+I22 II241I-22I3`
- **Context:** you I4 2I3 -I2 0I2
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.1019 · `high`

$$
I_{2 3} -I_{3}^{2} + I^{2}
$$

- **Source transcription:** `2I3 -I23+ I2`
- **Context:** 1I3 + 4I0I1I2I3 -2I1I2 1I2 3,
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.1019 · `high`

$$
I_{\nu}(2x)
$$

- **Source transcription:** `Iν(2x)`
- **Context:** where now we have abbreviated Iν(2x) simply by Iν.
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.1019 · `high`

$$
(I\frac{2}{0}-I_{0}I_{1} -I\frac{2}{1}+ 2I_{1}I_{2} -I\frac{2}{2}-I_{0}I_{3} + I_{1}I_{3})
$$

- **Source transcription:** `(I02-I0I1 -I12+ 2I1I2 -I22-I0I3 + I1I3)`
- **Context:** If we ask our CAS to factor this last expression, it (surprisingly) replies with × (I2 0+ I0I1 -I2
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.1019 · `high`

$$
\times (I\frac{2}{0}+ I_{0}I_{1} -I\frac{2}{1}-2I_{1}I_{2} -I\frac{2}{2}+ I_{0}I_{3} + I_{1}I_{3}),
$$

- **Source transcription:** `× (I02+ I0I1 -I12-2I1I2 -I22+ I0I3 + I1I3),`
- **Context:** 1+ 2I1I2 -I2 2-I0I3 + I1I3) which is actually of the form (A + B)(A -B), as a quick inspection will reveal.
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.1019 · `high`

$$
(A + B)(A -B)
$$

- **Source transcription:** `(A + B)(A -B)`
- **Context:** which is actually of the form (A + B)(A -B), as a quick
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.1019 · `high`

$$
u_{k}(n)
$$

- **Source transcription:** `uk(n)`
- **Context:** Now suppose that uk(n) is the number of permuta-
- **Transcription note:** clean mathematical typography

### F8. matrix · PDF p.1019 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|i -j|
```

- **Source transcription:** `|i -j|`
- **Context:** minant (5), the matrix entries depend only on |i -j|
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F9. equation-or-identity · PDF p.1019 · `high`

$$
a_{- i} = a_{i},
$$

- **Source transcription:** `a-i = ai,`
- **Context:** follows. If a0, a1,... is some sequence, and a-i = ai,
- **Transcription note:** clean mathematical typography

### F10. inequality · PDF p.1019 · `high`

$$
u_{n \ge 0}^{k}(n)x^{2 n} = \det(I_{| i - j |} (2x))_{i,j = 1,...,k},
$$

- **Source transcription:** `n⩾0uk(n)x2n= det(I|i-j|(2x))i,j=1,...,k,`
- **Context:** Gessel (1990) states that \sum in which Iν(t) is (the modified Bessel function) (1
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.1019 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
=(a \det^{i - j})(a\frac{2}{i,j}_{i}^{m}\frac{=}{-}\frac{1}{j} + a_{i + j - 1} )^{m}
```

- **Source transcription:** `=(a deti-j)(a2i,jmi=-1j + ai+j-1)m`
- **Context:** (5) then we have i,j=1det(ai-j -ai+j-1)m i,j=1.
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.1019 · `high`

$$
I_{\nu}(t)
$$

- **Source transcription:** `Iν(t)`
- **Context:** in which Iν(t) is (the modified Bessel function)
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.1019 · `high`

$$
\det_{i,j = 1}(a_{i - j} -a_{i + j - 1} )\frac{m}{i,j}_{= 1}.
$$

- **Source transcription:** `i,j=1det(ai-j -ai+j-1)mi,j=1.`
- **Context:** i,j=1 = det(ai-j + ai+j-1)m When we apply this fact to the present situation it correctly reproduces the above factorizations for k = 2, 4,
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.1019 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
j!^{2}(jt) +^{2 j} \nu )^{+ \nu}!.
```

- **Source transcription:** `j!2(jt) +2j ν)+ν!.`
- **Context:** (1 ∞ Iν(t) = j=0
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.1019 · `high`

$$
I_{\nu}(t) =_{j = 0}
$$

- **Source transcription:** `Iν(t) =j=0`
- **Context:** \sum j!(j + ν)!. At any rate, it seems fairly “spectacular” to me that when you place various infinite series such as the above
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.1019 · `high`

$$
k = 2, 4,
$$

- **Source transcription:** `k = 2, 4,`
- **Context:** rectly reproduces the above factorizations for k = 2, 4,
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.1019 · `high`

$$
y_{k}(n)
$$

- **Source transcription:** `yk(n)`
- **Context:** Let yk(n) be the number of Young tableaux of n cells
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.1019 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
U_{k}(x) =
```

- **Source transcription:** `Uk(x) =`
- **Context:** x2n xn. and Yk(x) =
- **Transcription note:** expression appears truncated

### F19. equation-or-identity · PDF p.1019 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
Y_{k}(x) =
```

- **Source transcription:** `Yk(x) =`
- **Context:** Uk(x) = and n!2 n!
- **Transcription note:** expression appears truncated

### F20. inequality · PDF p.1019 · `high`

$$
n\ge 0
$$

- **Source transcription:** `n⩾0`
- **Context:** n!2 n! n⩾0 In terms of these two generating functions, the general
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.1019 · `high`

$$
U_{k}(x) = Y_{k}(x)Y_{k}(-x)
$$

- **Source transcription:** `Uk(x) = Yk(x)Yk(-x)`
- **Context:** In terms of these two generating functions, the general factorization theorem states that (k = 2, 4, 6,...). Why is it useful to have such factorizations? For one
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.1019 · `high`

$$
(k = 2, 4, 6,... ).
$$

- **Source transcription:** `(k = 2, 4, 6,...).`
- **Context:** factorization theorem states that Uk(x) = Yk(x)Yk(-x) Why is it useful to have such factorizations? For one thing we can equate the coefficients of like powers of x
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.1019 · `high`

$$
-_{0}I^{2}
$$

- **Source transcription:** `0-I2`
- **Context:** with k = 2. We find that det(I|i-j|(2x))i,j=1,2 = I2 1, which of course factors as (I0 + I1)(I0 -I1). The argu-
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.1019 · `high`

$$
(I_{| i - j |} (2x))_{i,j = 1, 2} = I^{2}
$$

- **Source transcription:** `(I|i-j|(2x))i,j=1,2 = I2`
- **Context:** Let’s evaluate one of these determinants, say the one with k = 2. We find that 0-I2 1,
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.1019 · `high`

$$
(I_{0} + I_{1})(I_{0} -I_{1})
$$

- **Source transcription:** `(I0 + I1)(I0 -I1)`
- **Context:** which of course factors as (I0 + I1)(I0 -I1). The argu-
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.1020 · `high`

$$
\lambda _{i}(A) = 1.
$$

- **Source transcription:** `λi(A) = 1.`
- **Context:** eigenvalues are all equal, and in fact all λi(A) = 1.
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.1018-1020 · `high`

A spectacular theorem of Gessel (1990) states that ∑ u k (n) x 2 n = det (I | i - j | (2 x)) i,j = 1,...,k, n!

### T2. Theorem · PDF p.1018-1020 · `high`

2 n! n ⩾ 0 n ⩾ 0 In terms of these two generating functions, the general factorization theorem states that U k (x) = Y k (x)Y k (- x) (k = 2, 4, 6,...).

### T3. Formula / identity · PDF p.1018-1020 · `medium`

We then find an interesting explicit formula that relates the number of Young tableaux of n cells whose first row is of length VIII.5.


## Mathematical concept inventory

- **Toeplitz — Toeplitz** · PDF p.1019

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
