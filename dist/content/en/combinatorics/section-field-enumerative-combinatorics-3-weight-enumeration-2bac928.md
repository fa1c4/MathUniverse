---
id: section-field-enumerative-combinatorics-3-weight-enumeration-2bac928
lang: en
name: Weight Enumeration
name_other: 权重枚举
name_cn: 权重枚举
name_en: Weight Enumeration
kind: section
kind_label: Source section
branch: combinatorics
branch_name: Combinatorics
summary: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Weight Enumeration.” It is indexed as part of Combinatorics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“权重枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Weight Enumeration.” It is indexed as part of Combinatorics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- formal power series
- weight enumerators
- formal
- weight
- average
- variance
- infinite
- interesting
- attribute
- weight enumerator
- explicitly
- all
- weighted counting
- nonlinear
- binary
- trees
- penta-trees
- solvable by radicals
- Lagrange
- inversion formula
- colored
key_ideas: []
questions:
- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?
section: IV.18 §3
book_page: 552
book_page_end: 554
pdf_page: 575
pdf_page_end: 577
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 权重枚举
- Weight Enumeration
- IV.18 §3
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- formal power series
- weight enumerators
- formal
- weight
- average
- variance
- infinite
- interesting
- attribute
- weight enumerator
- explicitly
- all
- weighted counting
- nonlinear
- binary
- trees
- penta-trees
- solvable by radicals
- Lagrange
- inversion formula
- colored
source_synopsis_en: ''
outline: []
parent: field-enumerative-combinatorics
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1b40853cd647f06fd31d1613d3f1af226ef9ced0b756b250dc92326201e89c29
source_character_count: 6499
content_path: en/combinatorics/section-field-enumerative-combinatorics-3-weight-enumeration-2bac928.md
relations:
- target: field-enumerative-combinatorics
  type: belongs_to
  label: belongs to
  note: Weight Enumeration is a source-section node nested under Enumerative and Algebraic Combinatorics.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-quintic
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Weight Enumeration to The Insolubility of the Quintic (V.21); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 577
  count: 1
  evidence_en:
  - not solvable by radicals (see the insolubility of the quintic [V.21]). However, solvability by radicals is not everything.
    More than 200 years ago, lagrange [VI.22]
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-3-weight-enumeration-2bac928
definition_count: 1
theory_statement_count: 6
formula_count: 42
concept_marker_count: 22
expanded_reference_count: 1
formula_confidence:
  high: 34
  medium: 4
  low: 4
---

# Weight Enumeration

> 中文：**权重枚举**

## Overview

Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Weight Enumeration.” It is indexed as part of Combinatorics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Combinatorics**
- Source location: **IV.18 §3**
- Printed page: **552**
- PDF page: **575**
- Author: **Doron Zeilberger**
- Parent article: **Enumerative and Algebraic Combinatorics** / 枚举与代数组合

## Guiding questions

- How many objects are there?
- What is the largest structure satisfying the constraints?
- What does a typical random structure look like?

## Direct connections

- **belongs to** → **Enumerative and Algebraic Combinatorics**: Weight Enumeration is a source-section node nested under Enumerative and Algebraic Combinatorics.
- **book cross-reference** → **Insolubility of the Quintic**: The source explicitly points from Weight Enumeration to Insolubility of the Quintic (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Weight Enumeration: complete mathematical theory card

> 中文: **Weight Enumeration**

## Source and coverage

- **Source location:** IV.18 §3
- **Branch:** combinatorics
- **Definition statements:** 1
- **Theory statements:** 6
- **Formulae:** 42
- **Concept markers:** 22
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. infinite

- **Chinese term:** 无限
- **Evidence:** PDF p.575-577; confidence `high`

(Usually, but not always, these sets are infinite: for a finite set the corresponding “power series” has only finitely many nonzero terms and is therefore a polynomial.) ∞ n = 0 a n x n is called formal when one A power series sheds its analytical connotation as a Taylor series of a function, and thereby obviates the need to worry about n = 0 n! n! x n is perconvergence.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.575 · `high`

$$
a_{n = 0 n}x^{n}
$$

- **Source transcription:** `n=0anxn`
- **Context:** n=0anxn is called formal when one
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.575 · `high`

$$
n_{n = 0}!^{n !} x^{n}
$$

- **Source transcription:** `n=0n!n!xn`
- **Context:** sheds its analytical connotation as a Taylor series of a function, and thereby obviates the need to worry about convergence. For example, the sum fectly legal as a formal power series even though it
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.575 · `high`

$$
x = 0.
$$

- **Source transcription:** `x = 0.`
- **Context:** converges only when x = 0.
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.576 · `high`

$$
\gamma (a, b) equal \alpha (a)+\beta (b),
$$

- **Source transcription:** `γ(a, b) equal α(a)+β(b),`
- **Context:** IV.18. Enumerative and Algebraic Combinatorics a table of ai (0 ⩽i ⩽120), and finally computing the generating function
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.576 · `medium`

$$
\gamma on A\times B
$$

- **Source transcription:** `γ on A×B`
- **Context:** IV.18. Enumerative and Algebraic Combinatorics a table of ai (0 ⩽i ⩽120), and finally computing the generating function
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. inequality · PDF p.576 · `high`

$$
a_{i} (0 \le i \le 120)
$$

- **Source transcription:** `ai (0 ⩽i ⩽120)`
- **Context:** a table of ai (0 ⩽i ⩽120), and finally computing the
- **Transcription note:** clean mathematical typography

### F7. definition · PDF p.576 · `high`

$$
x^{\gamma (a,b)}
$$

- **Source transcription:** `xγ(a,b)`
- **Context:** cal attributes α and β, respectively, and one defines an \sum |A × B|x = (a,b)∈A×B
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.576 · `high`

$$
|A \times B|^{x} =_{(a,b) a \in A b \in \in A}^{(a,b) (a,b) \in \in A A} x_{B \times \alpha (a)}^{\times \times}x_{B}^{B B}xx_{\alpha (a)}^{\alpha (a) \alpha (a)} \cdot x^{+}\cdot ^{\beta (b)} x_{\beta (b)}^{\beta (b)} \cdot x_{\beta (b)}
$$

- **Source transcription:** `|A × B|x =(a,b)(a,b)(a,b)a∈Ab∈∈∈∈AAAxB×××α(a)xBBBxxα(a)α(a)α(a)· x+·β(b) xβ(b)β(b)·xβ(b)`
- **Context:** \sum xγ(a,b) · =
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.576 · `high`

$$
f(x) =_{i = 0}
$$

- **Source transcription:** `f(x) =i=0`
- **Context:** \sum aixi. But if the size of the population is much less than 120, it is much more efficient, because fewer questions would
- **Transcription note:** clean mathematical typography

### F10. mathematical-expression · PDF p.576 · `high`

$$
x^{age ( person )},
$$

- **Source transcription:** `xage(person),`
- **Context:** That is, \sum f (x) = persons
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.576 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (x) =
```

- **Source transcription:** `f (x) =`
- **Context:** \sum xage(person), persons which is a natural extension of the caveman’s formula
- **Transcription note:** expression appears truncated

### F12. mathematical-expression · PDF p.576 · `high`

$$
a\in A
$$

- **Source transcription:** `a∈A`
- **Context:** · = b∈B = |A|x · |B|x.
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.576 · `high`

$$
b\in B
$$

- **Source transcription:** `b∈B`
- **Context:** = a∈A = |A|x · |B|x. A = {φ} ∪1A ∪2A,
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.576 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= |A|_{x} \cdot |B|_{x}.
```

- **Source transcription:** `= |A|x · |B|x.`
- **Context:** a∈A b∈B A = {φ} ∪1A ∪2A, |A|x = 1 + x|A|x + x2|A|x,
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.576 · `high`

$$
f^{\\text{prime}}(1)/f(1) \text{and} \sigma ^{2} = f^{\\text{prime} \\text{prime} } (1)/f(1)+\mu -\mu ^{2}
$$

- **Source transcription:** `f′(1)/f(1) and σ2= f′′(1)/f(1)+μ-μ2`
- **Context:** average and the variance, which work out to be μ = sider the infinite set A, of all (finite) sequences of 1s and 2s, and let the attribute be “sum of entries.” Then the weight of 1221 is x6, and, in general, the weight of
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.576 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(a_{1} \cdot \cdot \cdot a_{r} ) is x^{a 1 +\cdot \cdot \cdot + a k}
```

- **Source transcription:** `(a1 · · · ar) is xa1+···+ak`
- **Context:** the weight of 1221 is x6, and, in general, the weight of The general scenario is that we have an interesting (finite or infinite) combinatorial set, let us call it A, and a certain numerical attribute, α : A →N, which assigns
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.576 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, \alpha : A \to \mathbb{N}
```

- **Source transcription:** `, α : A →N`
- **Context:** a certain numerical attribute, α : A →N, which assigns
- **Transcription note:** clean mathematical typography

### F18. equation-or-identity · PDF p.576 · `high`

$$
A = {\phi } \cup 1A \cup 2A,
$$

- **Source transcription:** `A = {φ} ∪1A ∪2A,`
- **Context:** b∈B = |A|x · |B|x. |A|x = 1 + x|A|x + x2|A|x, 1 -x -x2.
- **Transcription note:** clean mathematical typography

### F19. equation-or-identity · PDF p.576 · `high`

$$
f(x) =_{a \in A} x^{\alpha (a)}.
$$

- **Source transcription:** `f(x) =a∈Axα(a).`
- **Context:** \sum of all sequences obtained by prefixing a 1 to members We shall also use the notation |A|x for f(x). Obviously, this equals
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.576 · `high`

$$
|A|_{x}
$$

- **Source transcription:** `|A|x`
- **Context:** We shall also use the notation |A|x for f(x). Obviously,
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.576 · `high`

$$
|A|_{x} = 1 + x|A|_{x} + x^{2}|A|_{x},
$$

- **Source transcription:** `|A|x = 1 + x|A|x + x2|A|x,`
- **Context:** = |A|x · |B|x. A = {φ} ∪1A ∪2A, 1 -x -x2. |A|x =
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.576 · `high`

$$
n=0
$$

- **Source transcription:** `n=0`
- **Context:** anxn, yield, once again where an is the number of members of A whose α equals n. Hence if we have some kind of explicit
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.576 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|A|_{x} =
```

- **Source transcription:** `|A|x =`
- **Context:** |A|x = 1 + x|A|x + x2|A|x, 1 -x -x2. L = {φ} ∪([L] × L), |L|x = 1 + x|L|2
- **Transcription note:** expression appears truncated

### F24. mathematical-expression · PDF p.576 · `high`

$$
1 -x -x^{2}.
$$

- **Source transcription:** `1 -x -x2.`
- **Context:** A = {φ} ∪1A ∪2A, |A|x = 1 + x|A|x + x2|A|x, |A|x = L = {φ} ∪([L] × L),
- **Transcription note:** clean mathematical typography

### F25. equation-or-identity · PDF p.576 · `high`

$$
L = [L_{1}]L_{2}
$$

- **Source transcription:** `L = [L1]L2`
- **Context:** noted, it can be written as L = [L1]L2, where L1 and
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.576 · `high`

$$
[L_{1}]L_{2}
$$

- **Source transcription:** `[L1]L2`
- **Context:** L1 and L2 are legal bracketings, so is [L1]L2. Let L be
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.576 · `high`

$$
| \cdot |_{x}.
$$

- **Source transcription:** `| · |x.`
- **Context:** hold for weighted counting: just replace | · | by | · |x.
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.576 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[ [ ] [ [ ] [ ] ] ] is x^{5}
```

- **Source transcription:** `[[] [[] []]] is x5`
- **Context:** number of bracket pairs []. For example, the weight of hold for weighted counting: just replace | · | by | · |x. For example, decomposes naturally as follows:
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.576 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
[ ] is x
```

- **Source transcription:** `[] is x`
- **Context:** number of bracket pairs []. For example, the weight of hold for weighted counting: just replace | · | by | · |x. For example, decomposes naturally as follows:
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F30. equation-or-identity · PDF p.576 · `high`

$$
|A \cup B|_{x} = |A|_{x} + |B|_{x}
$$

- **Source transcription:** `|A ∪B|x = |A|x + |B|x`
- **Context:** For example, decomposes naturally as follows: (if A ∩B = ∅) and where φ denotes the empty word and [L] × L denotes
- **Transcription note:** clean mathematical typography

### F31. equation-or-identity · PDF p.576 · `high`

$$
L = {\phi } \cup ([L] \times L),
$$

- **Source transcription:** `L = {φ} ∪([L] × L),`
- **Context:** 1 -x -x2. |A|x = |L|x = 1 + x|L|2 x,
- **Transcription note:** clean mathematical typography

### F32. equation-or-identity · PDF p.576 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(if A \cap B = \varnothing
```

- **Source transcription:** `(if A ∩B = ∅`
- **Context:** (if A ∩B = ∅) and
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F33. equation-or-identity · PDF p.576 · `high`

$$
A \cap B = \varnothing
$$

- **Source transcription:** `A ∩B = ∅`
- **Context:** decomposes naturally as follows: |A ∪B|x = |A|x + |B|x where φ denotes the empty word and [L] × L denotes |A × B|x = |A|x · |B|x.
- **Transcription note:** clean mathematical typography

### F34. mathematical-expression · PDF p.576 · `medium`

$$
[L] \times L
$$

- **Source transcription:** `[L] × L`
- **Context:** where φ denotes the empty word and [L] × L denotes
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F35. equation-or-identity · PDF p.576 · `high`

$$
|A \times B|_{x} = |A|_{x} \cdot |B|_{x}.
$$

- **Source transcription:** `|A × B|x = |A|x · |B|x.`
- **Context:** (if A ∩B = ∅) and where φ denotes the empty word and [L] × L denotes the set of all words of the form [L1]L2 with L1 and L2 in L. This leads to the nonlinear (in fact, quadratic)
- **Transcription note:** clean mathematical typography

### F36. equation-or-identity · PDF p.576 · `high`

$$
|L|_{x} = 1 + x|L|^{2}
$$

- **Source transcription:** `|L|x = 1 + x|L|2`
- **Context:** |A|x = L = {φ} ∪([L] × L), x,
- **Transcription note:** clean mathematical typography

### F37. equation-or-identity · PDF p.577 · `high`

$$
|L|_{x} =1 - 1 -4x
$$

- **Source transcription:** `|L|x =1 -1 -4x`
- **Context:** expression √. 2x
- **Transcription note:** clean mathematical typography

### F38. mathematical-expression · PDF p.577 · `medium`

$$
[ [ ] [ ] ] [ [ ] ] [ [ ] [ [ ] ] ]
$$

- **Source transcription:** `[[] []] [[]] [[] [[]]]`
- **Context:** vertex has either no children or exactly two children. For instance, when we write the legal bracketing dren are φ and [], while L2’s are [] and [[] [[]]]. This process continues until we have reached φ down every
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F39. equation-or-identity · PDF p.577 · `high`

$$
L_{1} = [ ] [ ] \text{and} L_{2} = [ [ ] ] [ [ ] [ [ ] ] ]. \text{then} L_{1}
$$

- **Source transcription:** `L1 = [] [] and L2 = [[]] [[] [[]]]. Then L1`
- **Context:** vertex has either no children or exactly two children. For instance, when we write the legal bracketing dren are φ and [], while L2’s are [] and [[] [[]]]. This process continues until we have reached φ down every
- **Transcription note:** clean mathematical typography

### F40. equation-or-identity · PDF p.577 · `high`

$$
f = x + f^{5},
$$

- **Source transcription:** `f = x + f5,`
- **Context:** generating function, alias weight-enumerator, satisfies the quintic equation which, according to abel [VI.33] and galois [VI.41], is not solvable by radicals (see the insolubility of the
- **Transcription note:** clean mathematical typography

### F41. mathematical-expression · PDF p.577 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(k-1)m+
```

- **Source transcription:** `(k-1)m+`
- **Context:** number of complete k-ary trees with (k-1)m+1 leaves
- **Transcription note:** expression appears truncated

### F42. mathematical-expression · PDF p.577 · `high`

$$
((k -1(km))m +! 1)!m!.
$$

- **Source transcription:** `((k -1(km))m +! 1)!m!.`
- **Context:** number of complete k-ary trees with (k-1)m+1 leaves is A multivariate generalization of the Lagrange inversion formula, discovered by the great Bayesian proba-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.575-577 · `medium`

That is, ∑ x age (person), f (x) = persons which is a natural extension of the caveman’s formula of naive counting.

### T2. Formula / identity · PDF p.575-577 · `medium`

(Here we allow 0 as a natural number.) Then the weight enumerator of A with respect to α is defined by the formula ∑ x α(a). f(x) = a ∈ A We shall also use the notation | A | x for f(x).

### T3. Formula / identity · PDF p.575-577 · `medium`

Even if one does not, then it is still often possible to get a “nice” formula for a n, or, failing this, to extract the asymptotics.

### T4. Theorem · PDF p.575-577 · `high`

2 x This in turn gives us the answer to example (iii) above, via Newton’s binomial theorem.

### T5. Formula / identity · PDF p.575-577 · `medium`

More than 200 years ago, lagrange [VI.22] devised a beautiful and extremely useful formula for extracting the coefficients of the generating function from the equation it satisfies, now called the Lagrange inversion formula.

### T6. Formula / identity · PDF p.575-577 · `medium`

A multivariate generalization of the Lagrange inversion formula, discovered by the great Bayesian probabilist I.


## Mathematical concept inventory

- **formal power series — 形式化 power series** · PDF p.575
- **weight enumer- — weight enumer** · PDF p.575
- **ators — ators** · PDF p.575
- **formal — 形式化** · PDF p.575
- **weight — weight** · PDF p.576
- **average — average** · PDF p.576
- **variance — variance** · PDF p.576
- **infinite — 无限** · PDF p.576
- **interesting — interesting** · PDF p.576
- **attribute — attribute** · PDF p.576
- **weight enumerator — weight enumerator** · PDF p.576
- **explicitly — explicitly** · PDF p.576
- **all — 所有** · PDF p.576
- **weighted counting — weighted 计数** · PDF p.576
- **nonlinear — 非线性** · PDF p.576
- **binary — 二元** · PDF p.577
- **trees — trees** · PDF p.577
- **penta-trees — penta-trees** · PDF p.577
- **solvable by radicals — solvable radicals** · PDF p.577
- **Lagrange — Lagrange** · PDF p.577
- **inversion formula — inversion 公式** · PDF p.577
- **colored — colored** · PDF p.577

## Expanded source cross-references

### R1. The Insolubility of the Quintic (V.21)

- **Chinese title:** 五次方程不可根式求解
- **Graph node:** `result-quintic`
- **Occurrences:** 1
- **Evidence PDF pages:** 577
> not solvable by radicals (see the insolubility of the quintic [V.21]). However, solvability by radicals is not everything. More than 200 years ago, lagrange [VI.22]


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
