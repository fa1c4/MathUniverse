---
id: section-field-algebraic-numbers-17-fields-of-algebraic-numbers-and-rings-of-algebra-3980ba9
lang: cn
name: 代数数域与代数整数环
name_other: Fields of Algebraic Numbers and Rings of Algebraic Integers
name_cn: 代数数域与代数整数环
name_en: Fields of Algebraic Numbers and Rings of Algebraic Integers
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“代数数域与代数整数环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“代数数域与代数整数环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Fields of Algebraic Numbers and Rings of Algebraic Integers.” It is indexed as part of Number Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- norm
- trace
- 所有
- basis
- discriminant
- splitting
- ramification
- K的维数
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.1 §17
book_page: 329
book_page_end: 330
pdf_page: 352
pdf_page_end: 353
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 代数数域与代数整数环
- Fields of Algebraic Numbers and Rings of Algebraic Integers
- IV.1 §17
- 代数数论
- Algebraic Numbers
- norm
- trace
- 所有
- basis
- discriminant
- splitting
- ramification
- K的维数
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b81a6f0d0a7e0722ccfa3d4ce71de71ea8ca42ddf3b2aab29141d5b24746cebd
source_character_count: 6076
content_path: cn/number-theory/section-field-algebraic-numbers-17-fields-of-algebraic-numbers-and-rings-of-algebra-3980ba9.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: 归属
  note: “代数数域与代数整数环”是“代数数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“代数数域与代数整数环”显式引用“行列式（III.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 353
  count: 1
  evidence_en:
  - The discriminant of K , denoted D(K) , is defined to be the determinant [III.15] of the matrix whose ij -entry is ⟨ Θ
    i , Θ j ⟩ , for { Θ 1 , Θ 2 , . . . , Θ n } a basis of the lattice
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-17-fields-of-algebraic-numbers-and-rings-of-algebra-3980ba9
definition_count: 3
theory_statement_count: 5
formula_count: 14
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  high: 12
  medium: 2
---

# 代数数域与代数整数环

> English: **Fields of Algebraic Numbers and Rings of Algebraic Integers**

## 概览

本节围绕“代数数域与代数整数环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.1 §17**
- 书中页码：**329**
- PDF 页码：**352**
- 作者：**Barry Mazur**
- 所属文章：**代数数论** / Algebraic Numbers

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **代数数论**：“代数数域与代数整数环”是“代数数论”之下的原文章节节点。
- **书内交叉引用** → **行列式**：原书在“代数数域与代数整数环”中显式指向“行列式”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Fields of Algebraic Numbers and Rings of Algebraic Integers：完整数学理论卡

> English: **Fields of Algebraic Numbers and Rings of Algebraic Integers**

## 来源与覆盖

- **原书位置:** IV.1 §17
- **数学分支:** number-theory
- **定义陈述:** 3
- **理论陈述:** 5
- **公式:** 14
- **概念标记:** 8
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. K的维数

- **英文术语:** the dimension of K
- **证据位置:** PDF p.352-353; confidence `high`

**中文结构化表述：** “K的维数”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The degree of this algebraic number equals the degree of K, which is defined to be the dimension of K when K is viewed as a vector space over the field Q of rational numbers.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.352-353; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (This means that ι sends 1 to 1 and respects the addition and multiplication laws within K.

### D3. discriminant

- **英文术语:** discriminant
- **证据位置:** PDF p.352-353; confidence `high`

**中文结构化表述：** “discriminant”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The discriminant of K, denoted D(K), is defined to be the determinant [III.15] of the matrix whose ij -entry is ⟨ Θ i, Θ j ⟩, for {Θ 1, Θ 2,..., Θ n} a basis of the lattice IV.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.353 · `high`

$$
\iota : K \to \mathbb{C}
$$

- **原始转写:** `ι : K →C`
- **英文上下文:** dings”) ι : K →C from K into the field of complex
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.353 · `high`

$$
\iota (x + y) = \iota (x) + \iota (y) \text{and} \iota (x \cdot y) = \iota (x) \cdot \iota (y)
$$

- **原始转写:** `ι(x + y) = ι(x) + ι(y) and ι(x · y) = ι(x) · ι(y)`
- **英文上下文:** numbers. (This means that ι sends 1 to 1 and respects the addition and multiplication laws within K. That is, these embeddings, we can construct some very useful rational-valued functions on K. For any element x in K,
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.353 · `high`

$$
a_{j}(x) = A_{j}(x_{1}, x_{2},..., x_{n}),
$$

- **原始转写:** `aj(x) = Aj(x1, x2,..., xn),`
- **英文上下文:** the images of x under the n different embeddings of K into C. We then let where Aj(X1, X2,..., Xn) is the jth symmetric polynomial of section 14 above. (Because the polynomials Aj
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.353 · `high`

$$
A_{j}(X_{1}, X_{2},..., X_{n})
$$

- **原始转写:** `Aj(X1, X2,..., Xn)`
- **英文上下文:** where Aj(X1, X2,..., Xn) is the jth symmetric polyno-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.353 · `high`

$$
a_{j}(Θ)
$$

- **原始转写:** `aj(Θ)`
- **英文上下文:** field), then the rational numbers aj(Θ) are the coef-
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.353 · `high`

$$
a_{n}(x) = x_{1} \cdot x_{2} \cdot \cdot \cdot \cdot \cdot x_{n}
$$

- **原始转写:** `an(x) = x1 · x2 · · · · · xn`
- **英文上下文:** the coefficients of a power of its minimal polynomial. The most prominent of these functions are the multinorm function, usually denoted x ↦NK/Q(x), and the additive function a1(x) = x1 +x2 +· · ·+xn, called the
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.353 · `high`

$$
x \mapsto N_{K/ \mathbb{Q}} (x)
$$

- **原始转写:** `x ↦NK/Q(x)`
- **英文上下文:** norm function, usually denoted x ↦NK/Q(x), and the
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.353 · `high`

$$
a_{1}(x) = x_{1} +x_{2} +\cdot \cdot \cdot +x_{n}
$$

- **原始转写:** `a1(x) = x1 +x2 +· · ·+xn`
- **英文上下文:** plicative function an(x) = x1 · x2 · · · · · xn, called the norm function, usually denoted x ↦NK/Q(x), and the trace function, usually denoted x ↦traceK/Q(x). The trace function can be used to define a fundamen-
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.353 · `high`

$$
(x)_{K/ \mathbb{Q}}.
$$

- **原始转写:** `K/Q(x).`
- **英文上下文:** trace function, usually denoted x ↦traceK/Q(x).
- **转写说明:** clean mathematical typography

### F10. definition · PDF p.353 · `high`

$$
\langle x, y\rangle = trace_{K/ \mathbb{Q}} (x \cdot y),
$$

- **原始转写:** `⟨x, y⟩= traceK/Q(x · y),`
- **英文上下文:** The trace function can be used to define a fundamental symmetric bilinear form on the Q-vector space K, which turns out to be nondegenerate. This nondegeneracy, together with the fact that if x, y are both algebraic
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.353 · `high`

$$
{Θ_{1}, Θ_{2},..., Θ_{n}}
$$

- **原始转写:** `{Θ1, Θ2,..., Θn}`
- **英文上下文:** a finite set {Θ1, Θ2,..., Θn}, such that any other alge-
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.353 · `medium`

$$
(x, y) \mapsto \langle x, y\rangle
$$

- **原始转写:** `(x, y) ↦⟨x, y⟩`
- **英文上下文:** metric form (x, y) ↦⟨x, y⟩, and also with a lattice
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.353 · `medium`

$$
O(K) \subset K
$$

- **原始转写:** `O(K) ⊂K`
- **英文上下文:** O(K) ⊂K. Moreover, the restriction of the bilinear form
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. definition · PDF p.353 · `high`

$$
\langle Θ_{i}, Θ_{j}\rangle, \text{for} {Θ_{1}, Θ_{2},..., Θ_{n}}
$$

- **原始转写:** `⟨Θi, Θj⟩, for {Θ1, Θ2,..., Θn}`
- **英文上下文:** The discriminant of K, denoted D(K), is defined to be the determinant [III.15] of the matrix whose ij-entry IV. Branches of Mathematics
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.352-353 · `medium`

**中文导读：** 这是“Fields of Algebraic Numbers and Rings of Algebraic Integers”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This states that any matrix with integer coefficients (and therefore also any linear transformation of a finite-dimensional vector space that preserves an integer lattice) satisfies a monic polynomial identity with integer coefficients.

### T2. 定理 · PDF p.352-353 · `high`

**中文导读：** 这是“Fields of Algebraic Numbers and Rings of Algebraic Integers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Cayley-Hamilton theorem says that P(T) = 0, and this translates into the statement √ √ that 2 + 3 is a root of P.

### T3. 定理 · PDF p.352-353 · `high`

**中文导读：** 这是“Fields of Algebraic Numbers and Rings of Algebraic Integers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Because the polynomials A j are symmetric, we do not have to worry about the order of the images x 1, x 2,..., x n in the above expression.) It is not immediately obvious that the values of a j are rational numbers, but there is a theorem that tells us this.

### T4. 定理 · PDF p.352-353 · `high`

**中文导读：** 这是“Fields of Algebraic Numbers and Rings of Algebraic Integers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By a theorem of minkowski [VI.64], the absolute value of the discriminant D(K) of a number field K of degree n is always greater than π n n n. · n!

### T5. 定理 · PDF p.352-353 · `high`

**中文导读：** 这是“Fields of Algebraic Numbers and Rings of Algebraic Integers”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This integer D(K) really is quite a discriminating “tag” for our number field K, for, by a theorem of hermite [VI.47], given any integer D there are only finitely many different number fields with discriminant equal to D.


## 数学概念清单

- **norm — norm** · PDF p.353
- **trace — trace** · PDF p.353
- **所有 — all** · PDF p.353
- **basis — basis** · PDF p.353
- **discriminant — discriminant** · PDF p.353
- **splitting — splitting** · PDF p.353
- **ramification — ramification** · PDF p.353
- **K的维数 — the dimension of K** · PDF p.352

## 展开的原书交叉引用

### R1. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 353
> 原文在 PDF 第 353 页显式引用“行列式（III.15）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
