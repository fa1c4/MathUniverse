---
id: section-field-computational-number-theory-3-factoring-composite-numbers-44cf453
lang: en
name: Factoring Composite Numbers
name_other: 合数分解
name_cn: 合数分解
name_en: Factoring Composite Numbers
kind: section
kind_label: Source section
branch: number-theory
branch_name: Number Theory
summary: Within “Computational Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Factoring Composite Numbers.” It is indexed as part of Number Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“合数分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_en: Within “Computational Number Theory,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Factoring Composite Numbers.” It is indexed as part of Number Theory and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- smooth numbers
- exponent vector
- elliptic curve
- method
- Scientific
- American
- number field sieve
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: IV.3 §3
book_page: 353
book_page_end: 356
pdf_page: 376
pdf_page_end: 379
author: Carl Pomerance
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 合数分解
- Factoring Composite Numbers
- IV.3 §3
- 计算数论
- Computational Number Theory
- smooth numbers
- exponent vector
- elliptic curve
- method
- Scientific
- American
- number field sieve
source_synopsis_en: ''
outline: []
parent: field-computational-number-theory
parent_article: field-computational-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e0375671862a2249a40ac9a0efb9a644dd6963fb32215b24a97b9eb7b51e8b12
source_character_count: 16516
content_path: en/number-theory/section-field-computational-number-theory-3-factoring-composite-numbers-44cf453.md
relations:
- target: field-computational-number-theory
  type: belongs_to
  label: belongs to
  note: Factoring Composite Numbers is a source-section node nested under Computational Number Theory.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-elliptic-curves
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Factoring Composite Numbers to Elliptic Curves (III.21); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
  evidence_en:
  - importance here are theorems of Hasse and Deuring. An elliptic curve [III.21] mod p (for p > 3) can be taken as the set
    of solutions to the congruence y 2 ≡
- target: concept-euclidean-algorithm
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Factoring Composite Numbers to The Euclidean Algorithm and Continued Fractions (III.22);
    1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 376
  count: 1
  evidence_en:
  - Nevertheless, we do have our tricks. Part of the landscape is euclid’s algorithm [III.22] for computing the greatest common
    divisor (GCD) of two numbers. One
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Factoring Composite Numbers to Groups (I.3 §2.1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 378
  count: 1
  evidence_en:
  - What is going on here is that corresponding to the prime p we have the multiplicative group [I.3 §2.1] of the p - 1 nonzero
    residues mod p . Furthermore, when
- target: application-cryptography
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Factoring Composite Numbers to Mathematics and Cryptography (VII.7); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 376
  count: 1
  evidence_en:
  - merce on the Internet. (See mathematics and cryptography [VII.7] for an account of why.) This is a very important application
    of mathematics, but also an odd
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Factoring Composite Numbers to Projective Geometry (I.3 §6.7); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
  evidence_en:
  - (x 1 , y 1 , 1 ) . (This is the mod p version of classical projective geometry [I.3 §6.7].) Say we work mod n and compute
    the point kP = (x k , y k , z k ) . Then the candi-
- target: result-mordell
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Factoring Composite Numbers to Rational Points on Curves and the Mordell Conjecture
    (V.29); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
  evidence_en:
  - as the identity (see rational points on curves and the mordell conjecture [V.29]). Hasse, in a result later generalized
    by weil [VI.93] with his famous proof
- target: result-weil
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Factoring Composite Numbers to The Weil Conjectures (V.35); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
  evidence_en:
  - always lies between p + 1 - 2 √ p and p + 1 + 2 √ p (see the weil conjectures [V.35])). And Deuring proved that every
    number in this range is indeed associated
math_content_version: 0.5.0
source_catalog_id: section-field-computational-number-theory-3-factoring-composite-numbers-44cf453
definition_count: 0
theory_statement_count: 8
formula_count: 49
concept_marker_count: 8
expanded_reference_count: 7
formula_confidence:
  high: 29
  medium: 5
  low: 15
---

# Factoring Composite Numbers

> 中文：**合数分解**

## Overview

Within “Computational Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Factoring Composite Numbers.” It is indexed as part of Number Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Number Theory**
- Source location: **IV.3 §3**
- Printed page: **353**
- PDF page: **376**
- Author: **Carl Pomerance**
- Parent article: **Computational Number Theory** / 计算数论

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Computational Number Theory**: Factoring Composite Numbers is a source-section node nested under Computational Number Theory.
- **book cross-reference** → **Elliptic Curves**: The source explicitly points from Factoring Composite Numbers to Elliptic Curves (1 aggregated occurrence).
- **book cross-reference** → **Euclidean Algorithm and Continued Fractions**: The source explicitly points from Factoring Composite Numbers to Euclidean Algorithm and Continued Fractions (1 aggregated occurrence).
- **book cross-reference** → **Groups**: The source explicitly points from Factoring Composite Numbers to Groups (1 aggregated occurrence).
- **book cross-reference** → **Mathematics and Cryptography**: The source explicitly points from Factoring Composite Numbers to Mathematics and Cryptography (1 aggregated occurrence).
- **book cross-reference** → **Projective Geometry**: The source explicitly points from Factoring Composite Numbers to Projective Geometry (1 aggregated occurrence).
- **book cross-reference** → **Rational Points on Curves and the Mordell Conjecture**: The source explicitly points from Factoring Composite Numbers to Rational Points on Curves and the Mordell Conjecture (1 aggregated occurrence).
- **book cross-reference** → **Weil Conjectures**: The source explicitly points from Factoring Composite Numbers to Weil Conjectures (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Factoring Composite Numbers: complete mathematical theory card

> 中文: **Factoring Composite Numbers**

## Source and coverage

- **Source location:** IV.3 §3
- **Branch:** number-theory
- **Definition statements:** 0
- **Theory statements:** 8
- **Formulae:** 49
- **Concept markers:** 8
- **Explicit references:** 7

## Rigorous definitions and definitional statements

No explicit definition sentence was detected in this source interval; use the theory statements and formulae below.

## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.376 · `high`

$$
8051 = 90^{2} -7^{2} = (90 -7)(90 + 7)
$$

- **Source transcription:** `8051 = 902-72= (90 -7)(90 + 7)`
- **Context:** 8051 = 902-72= (90 -7)(90 + 7), from which
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.376 · `high`

$$
n = u^{2} -v^{2},
$$

- **Source transcription:** `n = u2 -v2,`
- **Context:** scape is euclid’s algorithm [III.22] for computing the trial division. 2(a + b) and v = 1
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.376 · `high`

$$
u =^{1}
$$

- **Source transcription:** `u =1`
- **Context:** Indeed, if n has the nontrivial factorization ab, then let important application of mathematics, but also an odd one, and not something to brag about, since it depends and a = u + v, b = u -v. This method works very well
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.376 · `high`

$$
(a_{2} + b) \text{and} v = 1
$$

- **Source transcription:** `2(a + b) and v = 1`
- **Context:** trial division. 2(a -b), so that n = u2 -v2,
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.376 · `high`

$$
(a_{2} -b)
$$

- **Source transcription:** `2(a -b)`
- **Context:** scape is euclid’s algorithm [III.22] for computing the trial division. 2(a + b) and v = 1
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.376 · `high`

$$
a = u + v, b = u -v
$$

- **Source transcription:** `a = u + v, b = u -v`
- **Context:** and a = u + v, b = u -v. This method works very well
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.376 · `high`

$$
n^{1 / 2}
$$

- **Source transcription:** `n1/2`
- **Context:** if n has a divisor very close to n1/2, as n = 8051 does,
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.377 · `high`

$$
\cdot \cdot \cdot _{2} p^{a k}
$$

- **Source transcription:** `2· · · pak`
- **Context:** these numbers has product a square. The proof has us associate with each of these numbers, which can be written in the form pa1 1pa2
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.377 · `high`

$$
(a_{1}, a_{2},..., a_{k})
$$

- **Source transcription:** `(a1, a2,..., ak)`
- **Context:** tor (a1, a2,..., ak). Since squares are detected by all
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.377 · `high`

$$
414342\frac{2}{2}_{2}---164916491649 = = = 32 115 200,,,
$$

- **Source transcription:** `414342222---164916491649 = = = 32 115 200,,,`
- **Context:** a square, and so be able to use Fermat’s method. Let’s try it:... Well, no squares yet, which is not surprising, since the
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.377 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 2^{5}3^{0}5^{0}
```

- **Source transcription:** `= 253050`
- **Context:** third numbers, which are 32 = 253050and 200 =
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.377 · `medium`

$$
(5, 0, 0)
$$

- **Source transcription:** `(5, 0, 0)`
- **Context:** 233052, have exponent vectors (5, 0, 0) and (3, 0, 2),
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.377 · `medium`

$$
(3, 0, 2),
$$

- **Source transcription:** `(3, 0, 2),`
- **Context:** 233052, have exponent vectors (5, 0, 0) and (3, 0, 2),
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.377 · `high`

$$
\cdot 200 = 80^{2}
$$

- **Source transcription:** `·200 = 802`
- **Context:** square? Yes they do, 32·200 = 802. So, multiplying the
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.377 · `medium`

$$
(1, 0, 0)
$$

- **Source transcription:** `(1, 0, 0)`
- **Context:** which reduce to (1, 0, 0) and (1, 0, 0), so we see that
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.377 · `medium`

$$
(0, 0, 0)
$$

- **Source transcription:** `(0, 0, 0)`
- **Context:** the sum of them is (0, 0, 0), which indicates that we
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.377 · `high`

$$
(41 \cdot 43)^{2} \equiv 80^{2} (\operatorname{mod} 1649).
$$

- **Source transcription:** `(41 · 43)2≡802(mod 1649).`
- **Context:** first and third lines, and treating them as congruences mod 1649, we have That is, we have a pair u, v with u2≡v2(mod 1649). This is not quite the same as having u2-v2= 1649, but
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.377 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u^{2} \equiv v^{2} (
```

- **Source transcription:** `u2≡v2(`
- **Context:** That is, we have a pair u, v with u2≡v2(mod 1649).
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. equation-or-identity · PDF p.377 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u^{2}-v^{2} =
```

- **Source transcription:** `u2-v2=`
- **Context:** This is not quite the same as having u2-v2= 1649, but
- **Transcription note:** expression appears truncated

### F20. mathematical-expression · PDF p.377 · `high`

$$
j^{2} -n
$$

- **Source transcription:** `j2-n`
- **Context:** numbers in the sequence j2-n, forms the expo-
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.377 · `high`

$$
u^{2}-v^{2} = (u -v)(u + v).
$$

- **Source transcription:** `u2-v2= (u -v)(u + v).`
- **Context:** That is, we have a pair u, v with u2≡v2(mod 1649). This is not quite the same as having u2-v2= 1649, but Now maybe 1649 divides one of these factors, but if it does not, then it is split between them, and so a
- **Transcription note:** clean mathematical typography

### F22. matrix · PDF p.377 · `high`

$$
f (j)_{j \in M}
$$

- **Source transcription:** `j∈Mf (j)`
- **Context:** nent vectors mod 2, and then uses a matrix to find a nonempty subset which adds up to the 0-vector, which then corresponds to a set M for which square.
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.377 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u -v (or u + v
```

- **Source transcription:** `u -v (or u + v`
- **Context:** computation of the GCD of u -v (or u + v) with
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. equation-or-identity · PDF p.377 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u = 41\cdot 43 \equiv 114 (
```

- **Source transcription:** `u = 41·43 ≡114 (`
- **Context:** u = 41·43 ≡114 (mod 1649), and so we see instantly
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F25. equation-or-identity · PDF p.377 · `high`

$$
f(j) = j^{2} -n.
$$

- **Source transcription:** `f(j) = j2-n.`
- **Context:** in with the search for smooth values of f(j) = j2-n.
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.377 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u ̸\equiv \pm v (
```

- **Source transcription:** `u ̸≡±v (`
- **Context:** that u ̸≡±v (mod 1649), so we are in business. The
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. equation-or-identity · PDF p.377 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-80 =
```

- **Source transcription:** `-80 =`
- **Context:** GCD of 114 -80 = 34 with 1649 is 17. Dividing, we see
- **Transcription note:** expression appears truncated

### F28. equation-or-identity · PDF p.377 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 17 \cdot
```

- **Source transcription:** `= 17 ·`
- **Context:** that 1649 = 17 · 97, and we are done.
- **Transcription note:** expression appears truncated

### F29. equation-or-identity · PDF p.377 · `high`

$$
n = 1649
$$

- **Source transcription:** `n = 1649`
- **Context:** Can we generalize this? In trying to factor n = 1649
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.377 · `high`

$$
f(j) = j^{2} -n
$$

- **Source transcription:** `f(j) = j2-n`
- **Context:** nomial f(j) = j2-n for j starting just above√n, and
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.377 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
j^{2} \equiv f(j) (
```

- **Source transcription:** `j2≡f(j) (`
- **Context:** viewed these as congruences j2≡f(j) (mod n). Then
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F32. mathematical-expression · PDF p.377 · `high`

$$
\frac{\in M}{\in M}_{j j}f(j)j equal
$$

- **Source transcription:** `j∈Mj∈Mf(j)j equal`
- **Context:** viewed these as congruences j2≡f(j) (mod n). Then we found a set M of numbers j with split n via the GCD of u -v and n. There is another lesson that we can learn from our
- **Transcription note:** clean mathematical typography

### F33. mathematical-expression · PDF p.377 · `high`

$$
u^{2} \equiv v^{2} (\operatorname{mod} n). \text{since} u \not\equiv \pm v (\operatorname{mod} n)
$$

- **Source transcription:** `u2≡v2(mod n). Since u ̸≡±v (mod n)`
- **Context:** viewed these as congruences j2≡f(j) (mod n). Then we found a set M of numbers j with split n via the GCD of u -v and n. There is another lesson that we can learn from our
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.378 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u^{k} \equiv 1 (
```

- **Source transcription:** `uk≡1 (`
- **Context:** orem there are many numbers u with uk≡1 (mod p)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F35. mathematical-expression · PDF p.378 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u^{k} ̸\equiv 1 (
```

- **Source transcription:** `uk̸≡1 (`
- **Context:** and uk̸≡1 (mod q). Say you have one of these, and let
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. mathematical-expression · PDF p.378 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
n)^{2 / 3} ),
```

- **Source transcription:** `n)2/3),`
- **Context:** conjectured time complexity of the type prime p we have the multiplicative group [I.3 §2.1] of the p -1 nonzero residues mod p. Furthermore, when for a value of c slightly below 2. For composite numbers
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F37. mathematical-expression · PDF p.378 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(c(\log n)^{1 / 3} (
```

- **Source transcription:** `(c(log n)1/3(`
- **Context:** conjectured time complexity of the type prime p we have the multiplicative group [I.3 §2.1] of the p -1 nonzero residues mod p. Furthermore, when for a value of c slightly below 2. For composite numbers
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. mathematical-expression · PDF p.379 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{3} + ax + b (
```

- **Source transcription:** `x3+ ax + b (`
- **Context:** x3+ ax + b (mod p), for given integers a, b with
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. mathematical-expression · PDF p.379 · `high`

$$
x^{3} + ax + b
$$

- **Source transcription:** `x3+ ax + b`
- **Context:** the property that x3+ ax + b does not have repeated
- **Transcription note:** clean mathematical typography

### F40. mathematical-expression · PDF p.379 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p + 1 + 2\sqrt{}p
```

- **Source transcription:** `p + 1 + 2√p`
- **Context:** always lies between p + 1 -2√p and p + 1 + 2√p (see
- **Transcription note:** clean mathematical typography

### F41. mathematical-expression · PDF p.379 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p + 1 -2\sqrt{}p
```

- **Source transcription:** `p + 1 -2√p`
- **Context:** always lies between p + 1 -2√p and p + 1 + 2√p (see
- **Transcription note:** clean mathematical typography

### F42. mathematical-expression · PDF p.379 · `high`

$$
+_{1} ax_{1} + b
$$

- **Source transcription:** `1+ ax1 + b`
- **Context:** choose b so that y2 1is congruent to x3 (mod n). This gives us the curve with coefficients a, b and a point P = (x1, y1) on the curve. One can then
- **Transcription note:** clean mathematical typography

### F43. equation-or-identity · PDF p.379 · `high`

$$
P = (x_{1}, y_{1})
$$

- **Source transcription:** `P = (x1, y1)`
- **Context:** and a point P = (x1, y1) on the curve. One can then
- **Transcription note:** clean mathematical typography

### F44. mathematical-expression · PDF p.379 · `high`

$$
y^{2}z \equiv x^{3} + axz^{2} + bz^{3} (\operatorname{mod} p).
$$

- **Source transcription:** `y2z ≡x3+ axz2+ bz3(mod p).`
- **Context:** To see where m comes from it is convenient to consider the curve projectively: we take solutions (x, y, z) The triple (cx, cy, cz) when c ̸= 0 is considered to be the same as (x, y, z). The mysterious point at infinity
- **Transcription note:** clean mathematical typography

### F45. mathematical-expression · PDF p.379 · `medium`

$$
(0, 1, 0)
$$

- **Source transcription:** `(0, 1, 0)`
- **Context:** is now demystified; it is just (0, 1, 0). And our point P is
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F46. mathematical-expression · PDF p.379 · `high`

$$
(x_{1}, y_{1}, 1)
$$

- **Source transcription:** `(x1, y1, 1)`
- **Context:** (x1, y1, 1). (This is the mod p version of classical pro-
- **Transcription note:** clean mathematical typography

### F47. equation-or-identity · PDF p.379 · `high`

$$
kP = (x_{k}, y_{k}, z_{k})
$$

- **Source transcription:** `kP = (xk, yk, zk)`
- **Context:** compute the point kP = (xk, yk, zk). Then the candi-
- **Transcription note:** clean mathematical typography

### F48. mathematical-expression · PDF p.379 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
z_{k} \equiv 0 (
```

- **Source transcription:** `zk ≡0 (`
- **Context:** point at infinity mod p, then zk ≡0 (mod p), and if it
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F49. mathematical-expression · PDF p.379 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
z_{k} ̸\equiv 0 (
```

- **Source transcription:** `zk ̸≡0 (`
- **Context:** is not the point at infinity mod q, then zk ̸≡0 (mod q).
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.376-379 · `high`

Our experience with certain factoring algorithms is now so overwhelming that a scientist might claim that a physical law is involved.

### T2. Theorem · PDF p.376-379 · `high`

It is an easy theorem that some nonempty subset of these numbers has product a square.

### T3. Theorem · PDF p.376-379 · `high`

Unfortunately, we do not have a theorem that tells us, but we IV.3.

### T4. Theorem · PDF p.376-379 · `high`

First of all, by Fermat’s little theorem there are many numbers u with u k ≡ 1 (mod p) and u k ̸≡ 1 (mod q).

### T5. Formula / identity · PDF p.376-379 · `medium`

We are exploiting the fact that u k is the group identity mod p, but not mod q.

### T6. Conjecture · PDF p.376-379 · `high`

A fairly simple addition law (but not as simple as adding coordinatewise!) makes the elliptic curve into a group, with the point at infinity as the identity (see rational points on curves and the mordell conjecture [V.29]).

### T7. Conjecture · PDF p.376-379 · `high`

We conjecture that the expected time for the elliptic curve method to find the least prime factor p of n is about exp 2 log p log log p arithmetic operations mod n.

### T8. Conjecture · PDF p.376-379 · `high`

What is holding us back from proving this conjecture is not lack of knowledge about elliptic curves, but rather lack of knowledge of the distribution of smooth numbers.


## Mathematical concept inventory

- **smooth numbers — 光滑数** · PDF p.377
- **exponent vec- — exponent vec** · PDF p.377
- **tor — tor** · PDF p.377
- **elliptic curve — 椭圆曲线** · PDF p.378
- **method — 方法** · PDF p.378
- **Scientific — Scientific** · PDF p.378
- **American — American** · PDF p.378
- **number field sieve — 数域 sieve** · PDF p.378

## Expanded source cross-references

### R1. Groups (I.3 §2.1)

- **Chinese title:** Groups
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **Occurrences:** 1
- **Evidence PDF pages:** 378
> What is going on here is that corresponding to the prime p we have the multiplicative group [I.3 §2.1] of the p - 1 nonzero residues mod p. Furthermore, when

### R2. Projective Geometry (I.3 §6.7)

- **Chinese title:** Projective Geometry
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2`
- **Occurrences:** 1
- **Evidence PDF pages:** 379
> (x 1, y 1, 1). (This is the mod p version of classical projective geometry [I.3 §6.7].) Say we work mod n and compute the point kP = (x k, y k, z k). Then the candi-

### R3. Elliptic Curves (III.21)

- **Chinese title:** 椭圆曲线
- **Graph node:** `concept-elliptic-curves`
- **Occurrences:** 1
- **Evidence PDF pages:** 379
> importance here are theorems of Hasse and Deuring. An elliptic curve [III.21] mod p (for p > 3) can be taken as the set of solutions to the congruence y 2 ≡

### R4. The Euclidean Algorithm and Continued Fractions (III.22)

- **Chinese title:** 欧几里得算法与连分数
- **Graph node:** `concept-euclidean-algorithm`
- **Occurrences:** 1
- **Evidence PDF pages:** 376
> Nevertheless, we do have our tricks. Part of the landscape is euclid’s algorithm [III.22] for computing the greatest common divisor (GCD) of two numbers. One

### R5. Rational Points on Curves and the Mordell Conjecture (V.29)

- **Chinese title:** 曲线上的有理点与 Mordell 猜想
- **Graph node:** `result-mordell`
- **Occurrences:** 1
- **Evidence PDF pages:** 379
> as the identity (see rational points on curves and the mordell conjecture [V.29]). Hasse, in a result later generalized by weil [VI.93] with his famous proof

### R6. The Weil Conjectures (V.35)

- **Chinese title:** Weil 猜想
- **Graph node:** `result-weil`
- **Occurrences:** 1
- **Evidence PDF pages:** 379
> always lies between p + 1 - 2 √ p and p + 1 + 2 √ p (see the weil conjectures [V.35])). And Deuring proved that every number in this range is indeed associated

### R7. Mathematics and Cryptography (VII.7)

- **Chinese title:** 数学与密码学
- **Graph node:** `application-cryptography`
- **Occurrences:** 1
- **Evidence PDF pages:** 376
> merce on the Internet. (See mathematics and cryptography [VII.7] for an account of why.) This is a very important application of mathematics, but also an odd


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
