---
id: section-field-enumerative-combinatorics-4-bijective-methods-a915b53
lang: en
name: Bijective Methods
name_other: 双射方法
name_cn: 双射方法
name_en: Bijective Methods
kind: section
kind_label: Source section
branch: combinatorics
branch_name: Combinatorics
summary: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Bijective Methods.” It is indexed as part of Combinatorics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“双射方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Bijective Methods.” It is indexed as part of Combinatorics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- being in bijection
- equivalence
- bijective
- classes
- proof
- explains why
- automatically
- partition
- manipulations
- real enumerators do not manipulate
- odd
- distinct
- manipulates
- generating
- functions
- nice
- bijection
- aesthetically
- philosophically
- number
- derived
- analysis
- completely elementary
- formal
- power series
- everything is combinatorics
- specific
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: IV.18 §4
book_page: 555
book_page_end: 557
pdf_page: 578
pdf_page_end: 580
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 双射方法
- Bijective Methods
- IV.18 §4
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- being in bijection
- equivalence
- bijective
- classes
- proof
- explains why
- automatically
- partition
- manipulations
- real enumerators do not manipulate
- odd
- distinct
- manipulates
- generating
- functions
- nice
- bijection
- aesthetically
- philosophically
- number
- derived
- analysis
- completely elementary
- formal
- power series
- everything is combinatorics
- specific
- letter
- spirit
- really
- cycles
- nonempty sets
- labeled trees
- really nice
- leaves
- Prüfer bijection
- Prüfer code
source_synopsis_en: ''
outline: []
parent: field-enumerative-combinatorics
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a4addac6f9383b81086c94a8d1f725b0c8107365d627f89ffe320664bf100074
source_character_count: 11427
content_path: en/combinatorics/section-field-enumerative-combinatorics-4-bijective-methods-a915b53.md
relations:
- target: field-enumerative-combinatorics
  type: belongs_to
  label: belongs to
  note: Bijective Methods is a source-section node nested under Enumerative and Algebraic Combinatorics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-core-axiom-2-2-functions-2e3888a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Bijective Methods to Functions (I.2 §2.2); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 578
  count: 1
  evidence_en:
  - ulate , or at least try to avoid it whenever possible. The preferred method of proof is by bijection [I.2 §2.2]. Suppose
    one has to prove that | A n | = | B n | for every
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Bijective Methods to Relations (I.2 §2.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 578
  count: 1
  evidence_en:
  - to frege [VI.56], the cardinal numbers are equivalence classes , where the equivalence relation [I.2 §2.3] is “is in bijective
    correspondence with.” Saharon Shelah
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-4-bijective-methods-a915b53
definition_count: 4
theory_statement_count: 12
formula_count: 56
concept_marker_count: 41
expanded_reference_count: 2
formula_confidence:
  medium: 8
  high: 41
  low: 7
---

# Bijective Methods

> 中文：**双射方法**

## Overview

Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Bijective Methods.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Combinatorics**
- Source location: **IV.18 §4**
- Printed page: **555**
- PDF page: **578**
- Author: **Doron Zeilberger**
- Parent article: **Enumerative and Algebraic Combinatorics** / 枚举与代数组合

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Enumerative and Algebraic Combinatorics**: Bijective Methods is a source-section node nested under Enumerative and Algebraic Combinatorics.
- **book cross-reference** → **Functions**: The source explicitly points from Bijective Methods to Functions (1 aggregated occurrence).
- **book cross-reference** → **Relations**: The source explicitly points from Bijective Methods to Relations (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Bijective Methods: complete mathematical theory card

> 中文: **Bijective Methods**

## Source and coverage

- **Source location:** IV.18 §4
- **Branch:** combinatorics
- **Definition statements:** 4
- **Theory statements:** 12
- **Formulae:** 56
- **Concept markers:** 41
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.578-580; confidence `medium`

The “ugly way” is to get, by some means or other, algebraic or analytic expressions for a n = | A n | and b n = | B n |.

### D2. partition

- **Chinese term:** partition
- **Evidence:** PDF p.578-580; confidence `high`

It is convenient to write the partitions with their numbers in decreasing order, as we have done.) A partition is called odd if all its parts are odd, and it is called distinct if all its parts are distinct.

### D3. leaves

- **Chinese term:** leaves
- **Evidence:** PDF p.578-580; confidence `medium`

Every tree has at least two vertices with only one neighbor (these are called leaves).

### D4. Prüfer code

- **Chinese term:** Prüfer 码
- **Evidence:** PDF p.578-580; confidence `high`

This vector is called its Prüfer code.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.578 · `medium`

$$
{1,..., n}
$$

- **Source transcription:** `{1,..., n}`
- **Context:** The number of involutions of {1,..., n} with exactly
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.578 · `medium`

$$
(2k)
$$

- **Source transcription:** `(2k)`
- **Context:** equinumerous, as opposed to just certifying the formal n correctness of this fact.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. equation-or-identity · PDF p.578 · `high`

$$
(2k -1)(2k -3) \cdot \cdot \cdot 1 =(2k)
$$

- **Source transcription:** `(2k -1)(2k -3) · · · 1 =(2k)`
- **Context:** into (unordered) pairs, which can be done in the males and count the females, and check that the two resulting numbers were indeed the same. But a much k!2k
- **Transcription note:** clean mathematical typography

### F4. definition · PDF p.578 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
w_{n} =
```

- **Source transcription:** `wn =`
- **Context:** the set M of males and the set F of females: the funck!2k. 2k tion w : M →F defined by w(x) = WifeOf(x) is a
- **Transcription note:** expression appears truncated

### F5. definition · PDF p.578 · `high`

$$
w(x) = WifeOf(x)
$$

- **Source transcription:** `w(x) = WifeOf(x)`
- **Context:** wn = 2k k bijection, with inverse h : F →M defined by h(y) =
- **Transcription note:** clean mathematical typography

### F6. definition · PDF p.578 · `high`

$$
w : M \to F
$$

- **Source transcription:** `w : M →F`
- **Context:** wn = 2k k bijection, with inverse h : F →M defined by h(y) =
- **Transcription note:** clean mathematical typography

### F7. definition · PDF p.578 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
h(y) =
```

- **Source transcription:** `h(y) =`
- **Context:** bijection, with inverse h : F →M defined by h(y) =
- **Transcription note:** expression appears truncated

### F8. definition · PDF p.578 · `high`

$$
h : F \to M
$$

- **Source transcription:** `h : F →M`
- **Context:** bijection, with inverse h : F →M defined by h(y) =
- **Transcription note:** clean mathematical typography

### F9. definition · PDF p.578 · `medium`

$$
(y).
$$

- **Source transcription:** `(y).`
- **Context:** bijection, with inverse h : F →M defined by h(y) = Nowadays such sums can be handled completely automatically, and if one inputs this sum to the Maple A classic example of a bijective proof is Glaisher’s
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.578 · `high`

$$
w_{n} = w_{n - 1} + (n -1)w_{n - 2}
$$

- **Source transcription:** `wn = wn-1 + (n -1)wn-2`
- **Context:** package EKHAD (downloadable from my Web site), one proof of euler’s [VI.19] “odd equals distinct” partition theorem. A partition of an integer n is a way of writing as the output, together with a (completely rigorous!)
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.578 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
+ 1 + 1 +
```

- **Source transcription:** `+ 1 + 1 +`
- **Context:** 3111 is shorthand for the sum 3 + 1 + 1 + 1, and so on.
- **Transcription note:** expression appears truncated

### F12. equation-or-identity · PDF p.578 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|A_{n}| = |B_{n}|
```

- **Source transcription:** `|An| = |Bn|`
- **Context:** Suppose one has to prove that |An| = |Bn| for every
- **Transcription note:** clean mathematical typography

### F13. equation-or-identity · PDF p.578 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(6) =
```

- **Source transcription:** `(6) =`
- **Context:** partitions of n, respectively. For example, Odd(6) =
- **Transcription note:** expression appears truncated

### F14. equation-or-identity · PDF p.578 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a_{n} = |A_{n}|
```

- **Source transcription:** `an = |An|`
- **Context:** or analytic expressions for an = |An| and bn = |Bn|.
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.578 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
b_{n} = |B_{n}|.
```

- **Source transcription:** `bn = |Bn|.`
- **Context:** or analytic expressions for an = |An| and bn = |Bn|.
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.578 · `medium`

$$
{51, 33, 3111, 111111}
$$

- **Source transcription:** `{51, 33, 3111, 111111}`
- **Context:** {51, 33, 3111, 111111} and Dis(6) = {6, 51, 42, 321}.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. equation-or-identity · PDF p.578 · `high`

$$
(6) = {6, 51, 42, 321}.
$$

- **Source transcription:** `(6) = {6, 51, 42, 321}.`
- **Context:** {51, 33, 3111, 111111} and Dis(6) = {6, 51, 42, 321}.
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.578 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(n)| = |
```

- **Source transcription:** `(n)| = |`
- **Context:** Euler proved that |Odd(n)| = |Dis(n)| for all n. His
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.578 · `high`

$$
o(n)q^{n}
$$

- **Source transcription:** `o(n)qn`
- **Context:** \sum d(n)qn. and
- **Transcription note:** clean mathematical typography

### F20. equation-or-identity · PDF p.578 · `high`

$$
g(q) = d(n)q^{n}.
$$

- **Source transcription:** `g(q) =d(n)qn.`
- **Context:** \sum o(n)qn f(q) = n=0
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.578 · `high`

$$
f(q) =_{n = 0}
$$

- **Source transcription:** `f(q) =n=0`
- **Context:** and g(q) = n=0 ∞
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.578 · `high`

$$
T_{n} : A_{n} \to B_{n}
$$

- **Source transcription:** `Tn : An →Bn`
- **Context:** tion Tn : An →Bn, which immediately implies, as a
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.578 · `high`

$$
n=0
$$

- **Source transcription:** `n=0`
- **Context:** f(q) = n=0 ∞
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.578 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|A_{n}| = |B_{n}|.
```

- **Source transcription:** `|An| = |Bn|.`
- **Context:** |An| = |Bn| is by constructing a (preferably nice) bijection Tn : An →Bn, which immediately implies, as a With the help of the “multiplication principle” for In addition to being more aesthetically pleasing, a
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.578 · `high`

$$
g(q) = (1 + q^{i}).
$$

- **Source transcription:** `g(q) =(1 + qi).`
- **Context:** f(q) = 1 -q2i+1
- **Transcription note:** clean mathematical typography

### F26. equation-or-identity · PDF p.578 · `high`

$$
f(q) =_{i = 0} 1 -q^{2 i + 1}
$$

- **Source transcription:** `f(q) =i=01 -q2i+1`
- **Context:** and g(q) = i=0
- **Transcription note:** clean mathematical typography

### F27. equation-or-identity · PDF p.578 · `high`

$$
i=0
$$

- **Source transcription:** `i=0`
- **Context:** 1 -q2i+1 i=0
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.579 · `high`

$$
+ y = (1 -y^{2})/(1 -y),
$$

- **Source transcription:** `+ y = (1 -y2)/(1 -y),`
- **Context:** Using the algebraic identity 1 + y = (1 -y2)/(1 -y),
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.579 · `high`

$$
1 -q^{2 i}
$$

- **Source transcription:** `1 -q2i`
- **Context:** (1 + qi) = 1 -qi
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.579 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1 + q^{i}) =
```

- **Source transcription:** `(1 + qi) =`
- **Context:** 1 -q2i 1 -qi i=0
- **Transcription note:** expression appears truncated

### F31. mathematical-expression · PDF p.579 · `high`

$$
1 -q^{i}
$$

- **Source transcription:** `1 -qi`
- **Context:** 1 -q2i (1 + qi) = i=0
- **Transcription note:** clean mathematical typography

### F32. equation-or-identity · PDF p.579 · `high`

$$
(_{i = 0}^{i = 0 i = 0}1 -q^{i}\frac{=}{2}\frac{0}{i})(1 -q^{2 i} )
$$

- **Source transcription:** `i=0i=0i=0(1 -qi=2i0)(1 -q2i)`
- **Context:** (1 + qi) = 1 -qi i=0(1 -q2i+1) ∞
- **Transcription note:** clean mathematical typography

### F33. equation-or-identity · PDF p.579 · `high`

$$
(_{i = 0}1 -q^{2 i + 1} )
$$

- **Source transcription:** `i=0(1 -q2i+1)`
- **Context:** = i=0(1 -q2i) ∞
- **Transcription note:** clean mathematical typography

### F34. equation-or-identity · PDF p.579 · `high`

$$
Hence g(q) = f(q)^{i = 0}1 -q^{2 i + 1}.
$$

- **Source transcription:** `Hence g(q) = f(q)i=01 -q2i+1.`
- **Context:** ∞ follows by extracting the coefficient of qn. For a very long time, these kinds of manipulation
- **Transcription note:** clean mathematical typography

### F35. equation-or-identity · PDF p.579 · `high`

$$
a = b c = d a -c = b -d
$$

- **Source transcription:** `a = bc = da -c = b -d`
- **Context:** gap by producing an ingenious “involution principle” that enables one to translate the implication ⇒ into a bijective argument, in the sense that if C ⊂A and
- **Transcription note:** clean mathematical typography

### F36. equation-or-identity · PDF p.579 · `high`

$$
o(n) = d(n)
$$

- **Source transcription:** `o(n) = d(n)`
- **Context:** ∞ follows by extracting the coefficient of qn. For a very long time, these kinds of manipulation
- **Transcription note:** clean mathematical typography

### F37. mathematical-expression · PDF p.579 · `high`

$$
f : A \to B
$$

- **Source transcription:** `f : A →B`
- **Context:** D ⊂B, and there are natural bijections f : A →B and
- **Transcription note:** clean mathematical typography

### F38. definition · PDF p.579 · `high`

$$
g : C \to D
$$

- **Source transcription:** `g : C →D`
- **Context:** into a bijective argument, in the sense that if C ⊂A and D ⊂B, and there are natural bijections f : A →B and then it is possible to construct an explicit bijection between A\C and B\D. Let us define it in terms of peo-
- **Transcription note:** clean mathematical typography

### F39. definition · PDF p.579 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|A| = |B|, and |C| = |D|,
```

- **Source transcription:** `|A| = |B|, and |C| = |D|,`
- **Context:** into a bijective argument, in the sense that if C ⊂A and D ⊂B, and there are natural bijections f : A →B and then it is possible to construct an explicit bijection between A\C and B\D. Let us define it in terms of peo-
- **Transcription note:** clean mathematical typography

### F40. inequality · PDF p.579 · `high`

$$
|q| <
$$

- **Source transcription:** `|q| <`
- **Context:** of convergence,” usually |q| < 1, and every step had
- **Transcription note:** clean mathematical typography

### F41. equation-or-identity · PDF p.579 · `high`

$$
(_{i = 0}1 + x)
$$

- **Source transcription:** `i=0(1 + x)`
- **Context:** i=0(1 + x), but the notion of convergence in the
- **Transcription note:** clean mathematical typography

### F42. mathematical-expression · PDF p.579 · `high`

$$
2^{r} \cdot s
$$

- **Source transcription:** `2r· s`
- **Context:** 2r· s, where s is odd, and replace it by 2rcopies of s.
- **Transcription note:** clean mathematical typography

### F43. mathematical-expression · PDF p.579 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
3 + 3 + 3 +
```

- **Source transcription:** `3 + 3 + 3 +`
- **Context:** 3 + 3 + 3 + 3.) The output is obviously a partition of the
- **Transcription note:** expression appears truncated

### F44. transform · PDF p.579 · `medium`

$$
(10, 5, 4)
$$

- **Source transcription:** `(10, 5, 4)`
- **Context:** the partition (10, 5, 4) is transformed to the new par-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F45. definition · PDF p.579 · `medium`

$$
(5, 5, 5, 1, 1, 1, 1)
$$

- **Source transcription:** `(5, 5, 5, 1, 1, 1, 1)`
- **Context:** tition (5, 5, 5, 1, 1, 1, 1). To define the inverse transfor-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F46. equation-or-identity · PDF p.579 · `high`

$$
m = 2^{s 1} + \cdot \cdot \cdot + 2^{s k}
$$

- **Source transcription:** `m = 2s1+ · · · + 2sk`
- **Context:** binary notation, m = 2s1+ · · · + 2sk, and replace the m
- **Transcription note:** clean mathematical typography

### F47. equation-or-identity · PDF p.580 · `high`

$$
C = A \times B,
$$

- **Source transcription:** `C = A × B,`
- **Context:** can construct a new set of labeled objects C = A × B,
- **Transcription note:** clean mathematical typography

### F48. mathematical-expression · PDF p.580 · `medium`

$$
{7, 61, 52}
$$

- **Source transcription:** `{7, 61, 52}`
- **Context:** dinalities of {61, 4111, 1111111} and {7, 61, 52} are the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F49. mathematical-expression · PDF p.580 · `medium`

$$
{61, 4111, 1111111}
$$

- **Source transcription:** `{61, 4111, 1111111}`
- **Context:** dinalities of {61, 4111, 1111111} and {7, 61, 52} are the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F50. mathematical-expression · PDF p.580 · `high`

$$
n^{n - 2}
$$

- **Source transcription:** `nn-2`
- **Context:** there are nn-2labeled trees on n vertices (example (v)
- **Transcription note:** clean mathematical typography

### F51. definition · PDF p.580 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(a_{1}, . . . , a_{n - 2} ), with 1 \le a_{i} \le n
```

- **Source transcription:** `(a1,..., an-2), with 1 ⩽ai ⩽n`
- **Context:** (iii) pick the objects for each component from the A associates with every labeled tree T a vector of integers tor is called its Prüfer code. Since there are nn-2such vectors, Cayley’s formula follows once we have defined
- **Transcription note:** clean mathematical typography

### F52. mathematical-expression · PDF p.580 · `high`

$$
x^{n}/n
$$

- **Source transcription:** `xn/n`
- **Context:** Multiplying both sides by xn/n! and summing from
- **Transcription note:** clean mathematical typography

### F53. equation-or-identity · PDF p.580 · `high`

$$
n = 0 to n = \infty
$$

- **Source transcription:** `n = 0 to n = ∞`
- **Context:** Multiplying both sides by xn/n! and summing from the mapping f : Trees →Codes and proved that it is indeed a bijection. This really needs four steps: defining ∞
- **Transcription note:** clean mathematical typography

### F54. equation-or-identity · PDF p.580 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(C) =
```

- **Source transcription:** `(C) =`
- **Context:** Hence EGF(C) = EGF(A) EGF(B). Iterating, we get
- **Transcription note:** expression appears truncated

### F55. mathematical-expression · PDF p.580 · `high`

$$
(a_{2},..., a_{n - 2} )
$$

- **Source transcription:** `(a2,..., an-2)`
- **Context:** the smallest leaf and let (a2,..., an-2) be the code of
- **Transcription note:** clean mathematical typography

### F56. equation-or-identity · PDF p.580 · `high`

$$
(A_{1} \times A_{2} \times \cdot \cdot \cdot \times A_{k}) = EGF(A_{1}) \cdot \cdot \cdot EGF(A_{k}).
$$

- **Source transcription:** `(A1 × A2 × · · · × Ak) = EGF(A1) · · · EGF(Ak).`
- **Context:** sequence. Otherwise, let a1 be the (sole) neighbor of the smallest leaf and let (a2,..., an-2) be the code of the smaller tree obtained by deleting that leaf. In particular, if all the Ai are the same, we have that
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Corollary · PDF p.578-580 · `medium`

On the other hand, the nice way of proving that | A n | = | B n | is by constructing a (preferably nice) bijection T n : A n → B n, which immediately implies, as a corollary, that | A n | = | B n |.

### T2. Theorem · PDF p.578-580 · `high`

A classic example of a bijective proof is Glaisher’s proof of euler ’s [VI.19] “odd equals distinct” partition theorem.

### T3. Formula / identity · PDF p.578-580 · `medium`

Let o(n) and d(n) be the number of odd and distinct partitions of n, respectively, and let us define the generating functions ∞ ∞ ∑ ∑ o(n)q n d(n)q n. and g(q) = f(q) = n = 0 n = 0 With the help of the “multiplication principle” for weighted counting, Euler showed that ∞ ∞ (1 + q i). and g(q) = f(q) = 1 - q 2 i + 1 i = 0 i = 0 Using the algebraic identity 1 + y = (1 - y 2)/(1 - y), we have ∞ ∞ 1 - q 2 i (1 + q i) = 1 - q i i = 0 i = 0 ∞ i = 0 (1 - q 2 i) ∞ ∞ = i = 0 (1 - q 2 i) i = 0 (1 - q 2 i + 1) ∞ 1 - q 2 i + 1. = i = 0 Hence g(q) = f(q), and the identity o(n) = d(n) follows by extracting the coefficient of q n.

### T4. Theorem · PDF p.578-580 · `high`

For a very long time, these kinds of manipulation were considered to belong to the realm of analysis, and in order to justify the manipulations of the infinite series and products, one talked about the “region of convergence,” usually | q | < 1, and every step had to be justified by the appropriate analytical theorem.

### T5. Theory statement · PDF p.578-580 · `medium`

In 1982, Garsia and Steven Milne filled this gap by producing an ingenious “involution principle” that enables one to translate the implication a = b and c = d a - c = b - d ⇒ into a bijective argument, in the sense that if C ⊂ A and D ⊂ B, and there are natural bijections f : A → B and g : C → D establishing that | A | = | B |, and | C | = | D |, then it is possible to construct an explicit bijection between A \ C and B \ D.

### T6. Theory statement · PDF p.578-580 · `medium`

The reaction of the combinatorial enumeration community to the involution principle was mixed.

### T7. Theory statement · PDF p.578-580 · `medium`

On the one hand it had the universal appeal of a general principle, one that should be useful in many attempts to find bijective proofs of combinatorial identities.

### T8. Theory statement · PDF p.578-580 · `medium`

On the other hand, its universality is also a major drawback, since involution-principle proofs usually do not give any insight into the specific structures involved, and one feels a bit cheated.

### T9. Formula / identity · PDF p.578-580 · `medium`

Enumerative and Algebraic Combinatorics “involution-principle-free proof.” This is the case, for instance, with the celebrated Rogers-Ramanujan identity, which states that the number of partitions of an integer into parts that leave remainder 1 or 4 when divided by 5 equals the number of partitions of that integer with the property that the difference between any two parts is at least 2.

### T10. Theory statement · PDF p.578-580 · `medium`

Garsia and Milne invented their notorious principle in order to give a Rogers-Ramanujan bijection, thereby winning a $50 prize from George Andrews.

### T11. Formula / identity · PDF p.578-580 · `medium`

Since there are n n - 2 such vectors, Cayley’s formula follows once we have defined the mapping f : Trees → Codes and proved that it is indeed a bijection.

### T12. Formula / identity · PDF p.578-580 · `medium`

This really needs four steps: defining f, defining its alleged inverse map g, and proving that g ◦ f and f ◦ g are the identity maps on their respective domains.


## Mathematical concept inventory

- **being in bijection — bijection中的being** · PDF p.578
- **equivalence — 等价性** · PDF p.578
- **bijective — bijective** · PDF p.578
- **classes — classes** · PDF p.578
- **proof — 证明** · PDF p.578
- **explains why — explains 为什么** · PDF p.578
- **auto- — auto** · PDF p.578
- **matically — matically** · PDF p.578
- **partition — partition** · PDF p.578
- **manipulations — manipulations** · PDF p.578
- **real enumerators do not manip- — real enumerators 做非 manip** · PDF p.578
- **ulate — ulate** · PDF p.578
- **odd — odd** · PDF p.578
- **distinct — distinct** · PDF p.578
- **manipulates — manipulates** · PDF p.578
- **generating — generating** · PDF p.578
- **functions — 函数** · PDF p.578
- **nice — nice** · PDF p.578
- **bijec- — bijec** · PDF p.578
- **tion — tion** · PDF p.578
- **aesthetically — aesthetically** · PDF p.578
- **philosophically — philosophically** · PDF p.578
- **number — 数** · PDF p.578
- **derived — derived** · PDF p.578
- **analysis — 分析** · PDF p.579
- **completely elementary — completely 初等** · PDF p.579
- **formal — 形式化** · PDF p.579
- **power series — power series** · PDF p.579
- **everything is combinatorics — everything 是组合数学** · PDF p.579
- **specific — specific** · PDF p.579
- **let- — let** · PDF p.579
- **ter — ter** · PDF p.579
- **spirit — spirit** · PDF p.579
- **really — really** · PDF p.579
- **cycles — cycles** · PDF p.580
- **nonempty sets — nonempty 集合** · PDF p.580
- **labeled trees — labeled trees** · PDF p.580
- **really nice — really nice** · PDF p.580
- **leaves — leaves** · PDF p.580
- **Prüfer bijection — Prüfer bijection** · PDF p.580
- **Prüfer code — Prüfer 码** · PDF p.580

## Expanded source cross-references

### R1. Functions (I.2 §2.2)

- **Chinese title:** Functions
- **Graph node:** `section-core-axiom-2-2-functions-2e3888a`
- **Occurrences:** 1
- **Evidence PDF pages:** 578
> ulate, or at least try to avoid it whenever possible. The preferred method of proof is by bijection [I.2 §2.2]. Suppose one has to prove that | A n | = | B n | for every

### R2. Relations (I.2 §2.3)

- **Chinese title:** Relations
- **Graph node:** `section-core-axiom-2-3-relations-a58f68b`
- **Occurrences:** 1
- **Evidence PDF pages:** 578
> to frege [VI.56], the cardinal numbers are equivalence classes, where the equivalence relation [I.2 §2.3] is “is in bijective correspondence with.” Saharon Shelah


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
