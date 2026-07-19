---
id: section-field-logic-model-theory-4-the-complex-field-20c443d
lang: cn
name: 复数域
name_other: The Complex Field
name_cn: 复数域
name_en: The Complex Field
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“复数域”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“复数域”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Complex Field.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 是
- quantifier elimination
- always
- sentence
- 证明
- every
- 代数 closure
- 所有
- sentences
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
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
- 是
- quantifier elimination
- always
- sentence
- 证明
- every
- 代数 closure
- 所有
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
content_path: cn/foundations/section-field-logic-model-theory-4-the-complex-field-20c443d.md
relations:
- target: field-logic-model-theory
  type: belongs_to
  label: 归属
  note: “复数域”是“逻辑与模型论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“复数域”显式引用“行列式（III.15）”，聚合 1 次。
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
  label: 书内交叉引用
  note: 原书从“复数域”显式引用“环、理想与模（III.81）”，聚合 1 次。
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

# 复数域

> English: **The Complex Field**

## 概览

本节围绕“复数域”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.23 §4**
- 书中页码：**640**
- PDF 页码：**663**
- 作者：**David Marker**
- 所属文章：**逻辑与模型论** / Logic and Model Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **逻辑与模型论**：“复数域”是“逻辑与模型论”之下的原文章节节点。
- **书内交叉引用** → **行列式**：原书在“复数域”中显式指向“行列式”（聚合 1 次）。
- **书内交叉引用** → **环、理想与模**：原书在“复数域”中显式指向“环、理想与模”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Complex Field：完整数学理论卡

> English: **The Complex Field**

## 来源与覆盖

- **原书位置:** IV.23 §4
- **数学分支:** foundations
- **定义陈述:** 9
- **理论陈述:** 24
- **公式:** 37
- **概念标记:** 9
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.663-666; confidence `medium`

**中文结构化表述：** 的充要条件为：b 2 ⩾ 4 ac 。

**原文严谨表述：**

> Logic and Model Theory The usual rule for solving quadratics tells us that, as long as a ̸= 0, this is true in R if and only if b 2 ⩾ 4 ac.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.663-666; confidence `medium`

**中文结构化表述：** 的充要条件为：[(a ̸= 0 ∧ b 2 - 4 ac ⩾ 0) ∨ (a = 0 ∧ (b ̸= 0 ∨ c = 0))]。

**原文严谨表述：**

> Therefore, R 2 φ(a, b, c) if and only if [(a ̸= 0 ∧ b 2 - 4 ac ⩾ 0) ∨ (a = 0 ∧ (b ̸= 0 ∨ c = 0))].

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.663-666; confidence `medium`

**中文结构化表述：** 的充要条件为：a ̸= 0 ∨ b ̸= 0 ∨ c = 0 。

**原文严谨表述：**

> As for the complex numbers, it is easy to see that C 2 φ(a, b, c) if and only if a ̸= 0 ∨ b ̸= 0 ∨ c = 0.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.663-666; confidence `medium`

**中文结构化表述：** 的充要条件为：ad - bc ̸= 0。

**原文严谨表述：**

> However, by the determinant [III.15] test, we know that, for any field F, F 2 φ(a, b, c, d) if and only if ad - bc ̸= 0.

### D5. sentence

- **英文术语:** sentence
- **证据位置:** PDF p.663-666; confidence `medium`

**中文结构化表述：** “sentence”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Therefore, the polynomials p and q have to be constant, which means that a quantifierfree L rng - sentence is a finite Boolean combination of formulas of the form k = l (where this should be regarded as an abbreviation for 1 + 1 + · · · + 1 = 1 + 1 + · · · + 1, with k 1s on the left-hand side and l 1s on the right-hand side).

### D6. sentences

- **英文术语:** sentences
- **证据位置:** PDF p.663-666; confidence `medium`

**中文结构化表述：** “sentences”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> However, the extremely simple nature of the quantifier-free sentences of L rng means that their truth or falsity in any given field depends only on the elements 0, 1, 1 + 1, and so on.

### D7. sentence

- **英文术语:** sentence
- **证据位置:** PDF p.663-666; confidence `medium`

**中文结构化表述：** sentence 的充要条件为：it is true of the algebraic numbers Q alg 。

**原文严谨表述：**

> A consequence of this theorem is that an L rng -sentence φ is true of the complex numbers if and only if it is true of the algebraic numbers Q alg.

### D8. 是

- **英文术语:** are
- **证据位置:** PDF p.663-666; confidence `medium`

**中文结构化表述：** 是 的充要条件为：they are true for another。

**原文严谨表述：**

> Well, the previous results tell us that, in several situations, statements are true for one field if and only if they are true for another.

### D9. 是

- **英文术语:** are
- **证据位置:** PDF p.663-666; confidence `medium`

**中文结构化表述：** 是 的充要条件为：it is true in F 。

**原文严谨表述：**

> Since, as we have already mentioned, quantifier-free formulas are just Boolean combinations of equalities between polynomials, the statement ψ(a 1,..., a n) involves just the elements of K, and is therefore true in K if and only if it is true in F.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.663 · `medium`

$$
\phi (a, b, c)
$$

- **原始转写:** `φ(a, b, c)`
- **英文上下文:** mula that does not have quantifiers. And in some settings, this turns out to be possible. For example, let
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.663 · `high`

$$
\exists x ax^{2} + bx + c = 0.
$$

- **原始转写:** `∃x ax2+ bx + c = 0.`
- **英文上下文:** mula that does not have quantifiers. And in some settings, this turns out to be possible. For example, let
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.664 · `high`

$$
b^{2} \ge 4ac.
$$

- **原始转写:** `b2⩾4ac.`
- **英文上下文:** long as a ̸= 0, this is true in R if and only if b2⩾4ac.
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.664 · `medium`

$$
\mathbb{R} 2 \phi (a, b, c)
$$

- **原始转写:** `R 2 φ(a, b, c)`
- **英文上下文:** Therefore, R 2 φ(a, b, c) if and only if
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. inequality · PDF p.664 · `high`

$$
[(a \ne 0 \land b^{2} -4ac \ge 0) \lor (a = 0 \land (b \ne 0 \lor c = 0))].
$$

- **原始转写:** `[(a ̸= 0 ∧b2-4ac ⩾0) ∨(a = 0 ∧(b ̸= 0 ∨c = 0))].`
- **英文上下文:** fields of the same characteristic. That is, if φ is any Lrng-sentence that is true for some algebraically closed field of characteristic p (where p is allowed to be zero), As for the complex numbers, it is easy to see that C 2
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.664 · `high`

$$
a \ne 0 \lor b \ne 0 \lor c = 0.
$$

- **原始转写:** `a ̸= 0 ∨b ̸= 0 ∨c = 0.`
- **英文上下文:** As for the complex numbers, it is easy to see that C 2 then it is true in every algebraically closed field of To see why this is true, let K and F be two algebraically closed fields of characteristic p, and suppose
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.664 · `high`

$$
\exists x\exists y\exists u\exists v (xa +\land ycua = + 1 vc \land =xb 0 \land + ydub = + 0 vd = 1).
$$

- **原始转写:** `∃x∃y∃u∃v (xa +∧ ycua = + 1 vc ∧ =xb 0 ∧ + ydub = + 0 vd = 1).`
- **英文上下文:** For a second example, let φ(a, b, c, d) be the formula the field with p elements otherwise. Tarski’s theorem is equivalent to φ in all algebraically closed fields of characteristic p. However, the extremely simple nature
- **转写说明:** clean mathematical typography

### F8. matrix · PDF p.664 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{c d}
```

- **原始转写:** `c d)`
- **英文上下文:** of the quantifier-free sentences of Lrng means that their ing that the matrix (a b truth or falsity in any given field depends only on the determinant [III.15] test, we know that, for any field
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. equation-or-identity · PDF p.664 · `low`

$$
ad -bc \ne
$$

- **原始转写:** `ad -bc ̸=`
- **英文上下文:** determinant [III.15] test, we know that, for any field elements 0, 1, 1 + 1, and so on. Therefore, the existence of an inverse can be expressed by the quantifier-free formula ad -bc ̸= 0.
- **转写说明:** expression appears truncated

### F10. mathematical-expression · PDF p.664 · `medium`

$$
F, F 2 \phi (a, b, c, d)
$$

- **原始转写:** `F, F 2 φ(a, b, c, d)`
- **英文上下文:** determinant [III.15] test, we know that, for any field elements 0, 1, 1 + 1, and so on. Therefore, the existence of an inverse can be expressed by the quantifier-free formula ad -bc ̸= 0.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. equation-or-identity · PDF p.664 · `high`

$$
ad -bc \ne 0.
$$

- **原始转写:** `ad -bc ̸= 0.`
- **英文上下文:** quantifier-free formula ad -bc ̸= 0.
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.664 · `high`

$$
p(v_{1},..., v_{n}) = q(v_{1},..., v_{n}), \text{where} p \text{and} q
$$

- **原始转写:** `p(v1,..., vn) = q(v1,..., vn), where p and q`
- **英文上下文:** both finite Boolean combinations of formulas of the a wholly obvious fact.) Thus, rather surprisingly, if we wish to prove something about Qalg, we have the option polynomials in n variables with integer coefficients. It
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.664 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+ 1 + \cdot \cdot \cdot + 1 =
```

- **原始转写:** `+ 1 + · · · + 1 =`
- **英文上下文:** regarded as an abbreviation for 1 + 1 + · · · + 1 =
- **转写说明:** expression appears truncated

### F14. mathematical-expression · PDF p.664 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
1 + 1 + \cdot \cdot \cdot +
```

- **原始转写:** `1 + 1 + · · · +`
- **英文上下文:** 1 + 1 + · · · + 1, with k 1s on the left-hand side and
- **转写说明:** expression appears truncated

### F15. inequality · PDF p.664 · `high`

$$
m > 0, \phi
$$

- **原始转写:** `m > 0, φ`
- **英文上下文:** (ii) for some m > 0, φ is true in every algebraically
- **转写说明:** clean mathematical typography

### F16. inequality · PDF p.664 · `high`

$$
p > m;
$$

- **原始转写:** `p > m;`
- **英文上下文:** closed field of characteristic p > m;
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.665 · `high`

$$
+ 1 \ne 0,
$$

- **原始转写:** `+ 1 ̸= 0,`
- **英文上下文:** fields combined with the sentences 1 ̸= 0, 1 + 1 ̸= 0,
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.665 · `low`

$$
1+1+1 \ne
$$

- **原始转写:** `1+1+1 ̸=`
- **英文上下文:** 1+1+1 ̸= 0, and so on. Since proofs are finite sequences
- **转写说明:** expression appears truncated

### F19. mathematical-expression · PDF p.665 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{p}^{n} to (\mathbb{F}\frac{alg}{p})^{n}
```

- **原始转写:** `p)n to (Falgp)n`
- **英文上下文:** that some φd fails for Falg p. Then there must be an injective polynomial map f from (Falg surjective. Since every finite subset of Falg
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.665 · `high`

$$
f : k^{n} \to k^{n}
$$

- **原始转写:** `f : kn→kn`
- **英文上下文:** a finite field: this function f : kn→knis an injection
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.665 · `high`

$$
\psi (v_{1},..., v_{n})
$$

- **原始转写:** `ψ(v1,..., vn)`
- **英文上下文:** Let F be a field, let K be a subfield of F, let ψ(v1,..., vn)
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.665 · `high`

$$
\psi (a_{1},..., a_{n})
$$

- **原始转写:** `ψ(a1,..., an)`
- **英文上下文:** ψ(a1,..., an) involves just the elements of K, and is
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.665 · `medium`

$$
K[X]
$$

- **原始转写:** `K[X]`
- **英文上下文:** [III.81]. We shall also write K[X] for the polynomial ring
- **转写说明:** fragment, residual prose, or long multi-line expression

### F24. mathematical-expression · PDF p.665 · `high`

$$
K[X_{1},..., X_{n}] \text{and} ¯v
$$

- **原始转写:** `K[X1,..., Xn] and ¯v`
- **英文上下文:** degree of familiarity with the basics of ring theory [III.81]. We shall also write K[X] for the polynomial ring Proposition. Suppose that K is an algebraically closed field, P is a prime ideal in K[X], and g is a polynomial
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.665 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n-tuple (v_{1}, . . . , v_{n}).)
```

- **原始转写:** `n-tuple (v1,..., vn).)`
- **英文上下文:** degree of familiarity with the basics of ring theory [III.81]. We shall also write K[X] for the polynomial ring Proposition. Suppose that K is an algebraically closed field, P is a prime ideal in K[X], and g is a polynomial
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. equation-or-identity · PDF p.665 · `high`

$$
a = (a_{1},..., a_{n}) in K^{n}
$$

- **原始转写:** `a = (a1,..., an) in Kn`
- **英文上下文:** field, P is a prime ideal in K[X], and g is a polynomial in K[X] that does not belong to P. Then there is some that belongs to P, and such that g(a) ̸= 0. Proof. Let F be the algebraic closure of the fraction field
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.665 · `high`

$$
f (a) = 0
$$

- **原始转写:** `f (a) = 0`
- **英文上下文:** field, P is a prime ideal in K[X], and g is a polynomial in K[X] that does not belong to P. Then there is some that belongs to P, and such that g(a) ̸= 0. Proof. Let F be the algebraic closure of the fraction field
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.665 · `high`

$$
g(a) \ne 0.
$$

- **原始转写:** `g(a) ̸= 0.`
- **英文上下文:** that belongs to P, and such that g(a) ̸= 0.
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.665 · `medium`

$$
K[X]/P
$$

- **原始转写:** `K[X]/P`
- **英文上下文:** of the integral domain K[X]/P. We can view F as an
- **转写说明:** fragment, residual prose, or long multi-line expression

### F30. mathematical-expression · PDF p.665 · `high`

$$
b \in F^{n}
$$

- **原始转写:** `b ∈Fn`
- **英文上下文:** of the integral domain K[X]/P. We can view F as an extension field of K with a natural homomorphism η : We would like to find such an element in K. Since ideals in polynomial rings are finitely generated, we can find
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.665 · `high`

$$
K[X] \to F. Let b_{i} = \eta (X_{i})
$$

- **原始转写:** `K[X] →F. Let bi = η(Xi)`
- **英文上下文:** of the integral domain K[X]/P. We can view F as an extension field of K with a natural homomorphism η : We would like to find such an element in K. Since ideals in polynomial rings are finitely generated, we can find
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.665 · `medium`

$$
(b_{1},..., b_{n}). \text{then} f(b) = 0 \text{for} all f \in P \text{and} g(b) \ne 0.
$$

- **原始转写:** `(b1,..., bn). Then f(b) = 0 for all f ∈P and g(b) ̸= 0.`
- **英文上下文:** of the integral domain K[X]/P. We can view F as an extension field of K with a natural homomorphism η : We would like to find such an element in K. Since ideals in polynomial rings are finitely generated, we can find
- **转写说明:** fragment, residual prose, or long multi-line expression

### F33. equation-or-identity · PDF p.665 · `high`

$$
F =\mathbb{C}.
$$

- **原始转写:** `F = C.`
- **英文上下文:** polynomials all of degree at most d, is surjective. We would like to prove that all the sentences φd are true The equivalences in the previous theorem imply that it is enough to prove that the sentences φd are true
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.665 · `high`

$$
\exists v_{1} \cdot \cdot \cdot \exists v_{n}(f_{1}(v)¯ = \cdot \cdot \cdot = f_{m} (v)¯ = 0 \land g(v)¯ \ne 0)
$$

- **原始转写:** `∃v1 · · · ∃vn(f1(v)¯ = · · · = fm(v)¯ = 0 ∧g(v)¯ ̸= 0)`
- **英文上下文:** in polynomial rings are finitely generated, we can find polynomials f1,..., fm that generate P. The sentence is true in F. Thus it is also true in K and we can find a ∈ Knsuch that each f ∈P vanishes at a but g(a) ̸= 0.
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.666 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p(v_{1}, . . . , v_{n}) =
```

- **原始转写:** `p(v1,..., vn) =`
- **英文上下文:** combinations of formulas of the form p(v1,..., vn) =
- **转写说明:** expression appears truncated

### F36. mathematical-expression · PDF p.666 · `high`

$$
q(v_{1},..., v_{n})
$$

- **原始转写:** `q(v1,..., vn)`
- **英文上下文:** combinations of formulas of the form p(v1,..., vn) = idea was to come up with a different field, in this case F, where the result was easy to prove, and use logiq(v1,..., vn), where, as in the case of Lrng, p and q are
- **转写说明:** clean mathematical typography

### F37. inequality · PDF p.666 · `high`

$$
p(v_{1},..., v_{n}) <
$$

- **原始转写:** `p(v1,..., vn) <`
- **英文上下文:** combinations of formulas of the form p(v1,..., vn) = idea was to come up with a different field, in this case F, where the result was easy to prove, and use logiq(v1,..., vn), where, as in the case of Lrng, p and q are
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.663-666 · `high`

**中文导读：** 这是“The Complex Field”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A surprising counterpoint to Gödel’s incompleteness theorem is a result of tarski [VI.87], which states that the theories of the fields of real and complex numbers are decidable.

### T2. 公式性陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we have a formula without quantifiers that concerns the natural numbers, then it is easy to decide whether it is true or false.

### T3. 理论陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The negative solution to Hilbert’s tenth problem shows that as soon as we start adding existential quantifiers (as we do if, for example, we assert that a polynomial has a zero), then we leave the realm of decidability.

### T4. 公式性陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, if we want to show that a formula is decidable, it will be very useful if we can find an equivalent formula that does not have quantifiers.

### T5. 公式性陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, let φ(a, b, c) be the formula ∃ x ax 2 + bx + c = 0.

### T6. 公式性陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In either case, φ is equivalent to a formula with no quantifiers.

### T7. 公式性陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For a second example, let φ(a, b, c, d) be the formula ∃ x ∃ y ∃ u ∃ v (xa + yc = 1 ∧ xb + yd = 0 ∧ ua + vc = 0 ∧ ub + vd = 1).

### T8. 公式性陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The formula φ(a, b, c, d) is the obvious way of asserting that the matrix (a b c d) is invertible.

### T9. 公式性陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus the existence of an inverse can be expressed by the quantifier-free formula ad - bc ̸= 0.

### T10. 公式性陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For any L rng -formula φ there is a quantifierfree formula ψ such that φ is equivalent to ψ in every algebraically closed field.

### T11. 公式性陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is not hard to see that this is true of any quantifierfree L rng -formula.

### T12. 定理 · PDF p.663-666 · `high`

**中文导读：** 这是“The Complex Field”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In the remainder of this section, we shall discuss a number of other consequences of Tarski’s theorem.

### T13. 定理 · PDF p.663-666 · `high`

**中文导读：** 这是“The Complex Field”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Tarski’s theorem tells us that there is a quantifier-free sentence ψ that is equivalent to φ in all algebraically closed fields of characteristic p.

### T14. 定理 · PDF p.663-666 · `high`

**中文导读：** 这是“The Complex Field”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A consequence of this theorem is that an L rng -sentence φ is true of the complex numbers if and only if it is true of the algebraic numbers Q alg.

### T15. 定理 · PDF p.663-666 · `high`

**中文导读：** 这是“The Complex Field”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Combining these ideas with the completeness theorem gives another useful tool.

### T16. 定理 · PDF p.663-666 · `high`

**中文导读：** 这是“The Complex Field”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The completeness theorem then implies that there is a proof of φ from the axioms for algebraically closed fields combined with the sentences 1 ̸= 0, 1 + 1 ̸= 0, 1 + 1 + 1 ̸= 0, and so on.

### T17. 理论陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If p is some prime bigger than m, then this proof shows that φ holds in algebraically closed fields of characteristic p, since all the sentences we used are true in such fields.

### T18. 理论陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Then, by the principle we proved earlier, ¬ φ is true in every algebraically closed field of characteristic zero.

### T19. 定理 · PDF p.663-666 · `high`

**中文导读：** 这是“The Complex Field”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An interesting application of this theorem was found by Ax.

### T20. 理论陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first step is a routine exercise: one shows that for each positive integer d there is a sentence φ d in L rng that expresses the fact that every injective polynomial map from F n to F n, with the n polynomials all of degree at most d, is surjective.

### T21. 定理 · PDF p.663-666 · `high`

**中文导读：** 这是“The Complex Field”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The equivalences in the previous theorem imply that it is enough to prove that the sentences φ d are true when F is the field F alg p, the algebraic closure of the IV.

### T22. 理论陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (It can be shown that any field F is contained in an algebraically closed field.

### T23. 公式性陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Let F be a field, let K be a subfield of F, let ψ(v 1,..., v n) be a quantifier-free formula, and let a 1,..., a n be elements of K.

### T24. 理论陈述 · PDF p.663-666 · `medium`

**中文导读：** 这是“The Complex Field”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We shall also write K[X] for the polynomial ring K[X 1,..., X n] and ¯ v for the n -tuple (v 1,..., v n).) Proposition.


## 数学概念清单

- **是 — are** · PDF p.663
- **quantifier elimination — quantifier elimination** · PDF p.663
- **always — always** · PDF p.664
- **sentence — sentence** · PDF p.664
- **证明 — proof** · PDF p.664
- **every — every** · PDF p.665
- **代数 closure — algebraic closure** · PDF p.665
- **所有 — all** · PDF p.665
- **sentences — sentences** · PDF p.666

## 展开的原书交叉引用

### R1. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 664
> 原文在 PDF 第 664 页显式引用“行列式（III.15）”。

### R2. 环、理想与模 (III.81)

- **对应英文:** Rings, Ideals, and Modules
- **图谱节点:** `concept-rings-ideals-modules`
- **出现次数:** 1
- **证据 PDF 页:** 665
> 原文在 PDF 第 665 页显式引用“环、理想与模（III.81）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
