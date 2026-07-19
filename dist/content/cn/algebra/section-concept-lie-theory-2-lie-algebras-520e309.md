---
id: section-concept-lie-theory-2-lie-algebras-520e309
lang: cn
name: 李代数
name_other: Lie Algebras
name_cn: 李代数
name_en: Lie Algebras
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“李代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“李理论”以及代数知识体系中的位置。
summary_cn: 本节围绕“李代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“李理论”以及代数知识体系中的位置。
summary_en: Within “Lie Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Lie Algebras.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- Lie 代数
- just
- commutator
- Lie bracket
- Jacobi identity
- 是
- Baker-Campbell-Hausdorff
- 公式
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: III.48 §2
book_page: 231
book_page_end: 232
pdf_page: 254
pdf_page_end: 255
author: Mark Ronan
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 李代数
- Lie Algebras
- III.48 §2
- 李理论
- Lie Theory
- Lie 代数
- just
- commutator
- Lie bracket
- Jacobi identity
- 是
- Baker-Campbell-Hausdorff
- 公式
source_synopsis_en: ''
outline: []
parent: concept-lie-theory
parent_article: concept-lie-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 517c14ed2cde1e220ca2aafa2317c235b78ca6938520541fd999f2106c77df85
source_character_count: 7662
content_path: cn/algebra/section-concept-lie-theory-2-lie-algebras-520e309.md
relations:
- target: concept-lie-theory
  type: belongs_to
  label: 归属
  note: “李代数”是“李理论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“李代数”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 255
  count: 1
  evidence_en:
  - More precisely, every element A of the Lie group can be written as an exponential [III.25] exp (X) of an element X of
    the Lie algebra. For example, if the Lie group
math_content_version: 0.5.0
source_catalog_id: section-concept-lie-theory-2-lie-algebras-520e309
definition_count: 2
theory_statement_count: 9
formula_count: 22
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  high: 18
  medium: 1
  low: 3
---

# 李代数

> English: **Lie Algebras**

## 概览

本节围绕“李代数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“李理论”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**III.48 §2**
- 书中页码：**231**
- PDF 页码：**254**
- 作者：**Mark Ronan**
- 所属文章：**李理论** / Lie Theory

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **李理论**：“李代数”是“李理论”之下的原文章节节点。
- **书内交叉引用** → **指数函数与对数函数**：原书在“李代数”中显式指向“指数函数与对数函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Lie Algebras：完整数学理论卡

> English: **Lie Algebras**

## 来源与覆盖

- **原书位置:** III.48 §2
- **数学分支:** algebra
- **定义陈述:** 2
- **理论陈述:** 9
- **公式:** 22
- **概念标记:** 8
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Lie bracket

- **英文术语:** Lie bracket
- **证据位置:** PDF p.254-255; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Lie bracket”；严格条件见英文陈述。

**原文严谨表述：**

> This quantity [X, Y] is called the Lie bracket of X and Y.

### D2. Lie bracket

- **英文术语:** Lie bracket
- **证据位置:** PDF p.254-255; confidence `medium`

**中文结构化表述：** “Lie bracket”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Mathematical Concepts where the missing terms consist of a moderately complicated infinite series involving the Lie bracket.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.254 · `high`

$$
(_{n}\mathbb{C})
$$

- **原始转写:** `n(C)`
- **英文上下文:** general linear group GLn(C) is the space of all n × n
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.254 · `high`

$$
(I + ϵX) = 1 + ϵ
$$

- **原始转写:** `(I + ϵX) = 1 + ϵ`
- **英文上下文:** trace zero. This is because det(I + ϵX) = 1 + ϵ tr X, up
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.254 · `high`

$$
ϵ \mapsto I + ϵX
$$

- **原始转写:** `ϵ ↦I + ϵX`
- **英文上下文:** to errors of size ϵ2, so if ϵ ↦I + ϵX is a path in the
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.254 · `high`

$$
A \approx I +ϵX
$$

- **原始转写:** `A ≈I +ϵX`
- **英文上下文:** very close to the identity. Then we can write A ≈I +ϵX
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.254 · `high`

$$
B = I + ϵY
$$

- **原始转写:** `B = I + ϵY`
- **英文上下文:** I + ϵX and B = I + ϵY for some very small positive ϵ
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.254 · `high`

$$
I + ϵX
$$

- **原始转写:** `I + ϵX`
- **英文上下文:** I + ϵX and B = I + ϵY for some very small positive ϵ
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.254 · `high`

$$
B \approx I + ϵY
$$

- **原始转写:** `B ≈I + ϵY`
- **英文上下文:** and B ≈I + ϵY for some very small ϵ and some ele-
- **转写说明:** clean mathematical typography

### F8. matrix · PDF p.254 · `high`

$$
AB = I + ϵ(X + Y) + ϵ^{2}XY
$$

- **原始转写:** `AB = I + ϵ(X + Y) + ϵ2XY`
- **英文上下文:** and two fixed matrices X and Y, then ments X and Y of the Lie algebra g. A little matrix algebra shows that the commutator ABA-1B-1of A and B, which is the element of G that measures the extent to
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.254 · `high`

$$
ABA^{- 1} B^{- 1}
$$

- **原始转写:** `ABA-1B-1`
- **英文上下文:** bra shows that the commutator ABA-1B-1of A and B,
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.254 · `high`

$$
BA = I + ϵ(X + Y) + ϵ^{2}YX.
$$

- **原始转写:** `BA = I + ϵ(X + Y) + ϵ2YX.`
- **英文上下文:** and which A and B fail to commute, can be approximated by I + ϵ2[X, Y], where [X, Y] = XY -YX. This quantity Thus, if we ignore the terms containing ϵ2, we see
- **转写说明:** clean mathematical typography

### F11. definition · PDF p.254 · `high`

$$
I + ϵ^{2}[X, Y], \text{where} [X, Y] = XY -YX
$$

- **原始转写:** `I + ϵ2[X, Y], where [X, Y] = XY -YX`
- **英文上下文:** which A and B fail to commute, can be approximated BA = I + ϵ(X + Y) + ϵ2YX. Thus, if we ignore the terms containing ϵ2, we see [X, Y] is called the Lie bracket of X and Y. Informally, it
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.254 · `high`

$$
[X, Y] = -[Y, X]
$$

- **原始转写:** `[X, Y] = -[Y, X]`
- **英文上下文:** such as the antisymmetric identity [X, Y] = -[Y, X]
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.254 · `high`

$$
[[X, Y], Z] + [[Y, Z], X] + [[Z, X], Y] = 0.
$$

- **原始转写:** `[[X, Y], Z] + [[Y, Z], X] + [[Z, X], Y] = 0.`
- **英文上下文:** to the example of the airplane pilot, an element of the axioms, but we shall not focus on the abstract approach
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.254 · `high`

$$
ϵ \mapsto R_{ϵ}
$$

- **原始转写:** `ϵ ↦Rϵ`
- **英文上下文:** curves ϵ ↦Rϵ in G that pass through the identity ele-
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.255 · `medium`

$$
[\cdot, \cdot ]
$$

- **原始转写:** `[·, ·]`
- **英文上下文:** erates the bracket operation [·, ·] on its Lie algebra
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. mathematical-expression · PDF p.255 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\theta +2\pi )).
```

- **原始转写:** `(θ+2π)).`
- **英文上下文:** sentation is not unique, since exp(iθ) = exp(i(θ+2π)).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. mathematical-expression · PDF p.255 · `high`

$$
I +1
$$

- **原始转写:** `I +1`
- **英文上下文:** be described by the familiar formula n nX.
- **转写说明:** clean mathematical typography

### F18. limit · PDF p.255 · `high`

$$
(X) = \lim_{n \to \infty}
$$

- **原始转写:** `(X) = limn→∞`
- **英文上下文:** nX. For more abstract Lie groups, the exponential is best described in the language of ordinary differential equa-
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.255 · `high`

$$
te^{tX} = Xe^{tX}
$$

- **原始转写:** `tetX = XetX`
- **英文上下文:** tions,1using a suitable generalization of the identity d from single-variable calculus. However, owing to the noncommutativity of the Lie group, it is not quite
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.255 · `high`

$$
(X + Y)
$$

- **原始转写:** `(X + Y)`
- **英文上下文:** true that exp(X + Y) equals exp(X) exp(Y); instead,
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.255 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(X) \exp(Y) = \exp(X + Y +^{1}
```

- **原始转写:** `(X) exp(Y) = exp(X + Y +1`
- **英文上下文:** the correct identity is the Baker-Campbell-Hausdorff formula 2[X, Y] + · · ·), 1. Indeed, Lie groups and Lie algebras are an excellent tool for
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.255 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[X, Y]_{2} + \cdot \cdot \cdot ),
```

- **原始转写:** `2[X, Y] + · · ·),`
- **英文上下文:** formula exp(X) exp(Y) = exp(X + Y +1 1. Indeed, Lie groups and Lie algebras are an excellent tool for describing the algebraic aspects of ordinary and partial differential
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.254-255 · `medium`

**中文导读：** 这是“Lie Algebras”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Lie algebra uses the tangent space to the Lie group at the identity element, and one can view it as a “logarithm” of the Lie group.

### T2. 公式性陈述 · PDF p.254-255 · `medium`

**中文导读：** 这是“Lie Algebras”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In general, two matrices A and B do not commute (that is, AB does not have to equal BA), but the situation becomes simpler if one looks at matrices that are very close to the identity matrix I.

### T3. 公式性陈述 · PDF p.254-255 · `medium`

**中文导读：** 这是“Lie Algebras”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One can view the Lie algebra as describing all possible instantaneous directions and speeds within the group G, and a more precise definition is the collection of all derivatives R ′ 0 of smooth curves ϵ ↦ R ϵ in G that pass through the identity element R 0.

### T4. 公式性陈述 · PDF p.254-255 · `medium`

**中文导读：** 这是“Lie Algebras”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, let A and B be two elements of the Lie group G that are very close to the identity.

### T5. 理论陈述 · PDF p.254-255 · `medium`

**中文导读：** 这是“Lie Algebras”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A little matrix algebra shows that the commutator ABA - 1 B - 1 of A and B, which is the element of G that measures the extent to which A and B fail to commute, can be approximated by I + ϵ 2 [X, Y], where [X, Y] = XY - YX.

### T6. 公式性陈述 · PDF p.254-255 · `medium`

**中文导读：** 这是“Lie Algebras”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Lie bracket obeys a number of nice identities, such as the antisymmetric identity [X, Y] = - [Y, X] and the Jacobi identity [[X, Y], Z] + [[Y, Z], X] + [[Z, X], Y] = 0.

### T7. 理论陈述 · PDF p.254-255 · `high`

**中文导读：** 这是“Lie Algebras”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Notice that the Lie bracket does not satisfy the associative law (unless it is trivial).

### T8. 公式性陈述 · PDF p.254-255 · `medium`

**中文导读：** 这是“Lie Algebras”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In the case of linear Lie groups, the exponential can be described by the familiar formula n I + 1 n X. exp (X) = lim n →∞ For more abstract Lie groups, the exponential is best described in the language of ordinary differential equations, 1 using a suitable generalization of the identity d d t e tX = X e tX from single-variable calculus.

### T9. 公式性陈述 · PDF p.254-255 · `medium`

**中文导读：** 这是“Lie Algebras”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, owing to the noncommutativity of the Lie group, it is not quite true that exp (X + Y) equals exp (X) exp (Y); instead, the correct identity is the Baker-Campbell-Hausdorff formula exp (X) exp (Y) = exp (X + Y + 1 2 [X, Y] + · · ·), 1.


## 数学概念清单

- **Lie 代数 — Lie algebra** · PDF p.254
- **just — just** · PDF p.254
- **commutator — commutator** · PDF p.254
- **Lie bracket — Lie bracket** · PDF p.254
- **Jacobi identity — Jacobi identity** · PDF p.254
- **是 — is** · PDF p.255
- **Baker-Campbell-Hausdorff — Baker-Campbell-Hausdorff** · PDF p.255
- **公式 — formula** · PDF p.255

## 展开的原书交叉引用

### R1. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 255
> 原文在 PDF 第 255 页显式引用“指数函数与对数函数（III.25）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
