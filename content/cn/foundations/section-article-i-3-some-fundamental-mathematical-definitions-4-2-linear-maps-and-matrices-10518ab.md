---
id: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
lang: cn
name: 线性映射与矩阵
name_other: Linear Maps and Matrices
name_cn: 线性映射与矩阵
name_en: Linear Maps and Matrices
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“线性映射与矩阵”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“线性映射与矩阵”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Linear Maps and Matrices.” It is indexed as part of Foundations, Logic & Set
  Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- lin
- ear 映射
- 矩阵
- relative
- 所有
- 二
- product
- automorphisms
- kernels
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: I.3 §4.2
book_page: 28
book_page_end: 30
pdf_page: 51
pdf_page_end: 53
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 线性映射与矩阵
- Linear Maps and Matrices
- I.3 §4.2
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- lin
- ear 映射
- 矩阵
- relative
- 所有
- 二
- product
- automorphisms
- kernels
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-4-functions-between-algebraic-structures-831788c
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: da815e2db02cc0a4ce52df04b6e0ab49b7e20e591e72dc44278a6efd9890e4cc
source_character_count: 7517
content_path: cn/foundations/section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-functions-between-algebraic-structures-831788c
  type: belongs_to
  label: 归属
  note: “线性映射与矩阵”是“代数结构之间的映射”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-linear-map
  type: explains
  label: 解释
  note: 原文章节“线性映射与矩阵”直接解释或展开知识节点“线性映射”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: core-matrix
  type: explains
  label: 解释
  note: 原文章节“线性映射与矩阵”直接解释或展开知识节点“矩阵”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: section-core-axiom-2-2-functions-2e3888a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性映射与矩阵”显式引用“Functions（I.2 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 52
  count: 1
  evidence_en:
  - cussion of functions in the language and grammar of mathematics [I.2 §2.2].) Another remark that may help to clarify the
    definition is that there is a very close
- target: section-field-representation-theory-5-interlude-the-philosophical-lessons-of-the-chara-c35d4e8
  type: cross_reference
  label: 书内交叉引用
  note: '原书从“线性映射与矩阵”显式引用“Interlude: The Philosophical Lessons of “The Character Table Is Square”（IV.9 §5）”，聚合 1 次。'
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 52
  count: 1
  evidence_en:
  - (and related groups) for certain interesting fields F (see representation theory [IV.9 §§5,6]). While matrices are very
    useful, many interesting
- target: concept-linear-operators
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性映射与矩阵”显式引用“线性算子及其性质（III.50）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 53
  count: 1
  evidence_en:
  - infinite-dimensional spaces, see operator algebras [IV.15] and linear operators [III.50]. 4.3
- target: field-operator-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性映射与矩阵”显式引用“算子代数（IV.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 53
  count: 1
  evidence_en:
  - infinite-dimensional spaces, see operator algebras [IV.15] and linear operators [III.50]. 4.3
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
definition_count: 5
theory_statement_count: 2
formula_count: 27
concept_marker_count: 9
expanded_reference_count: 4
formula_confidence:
  high: 21
  low: 4
  medium: 2
---

# 线性映射与矩阵

> English: **Linear Maps and Matrices**

## 概览

本节围绕“线性映射与矩阵”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**I.3 §4.2**
- 书中页码：**28**
- PDF 页码：**51**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **代数结构之间的映射**：“线性映射与矩阵”是“代数结构之间的映射”之下的原文章节节点。
- **解释** → **线性映射**：原文章节“线性映射与矩阵”直接解释或展开知识节点“线性映射”。
- **解释** → **矩阵**：原文章节“线性映射与矩阵”直接解释或展开知识节点“矩阵”。
- **书内交叉引用** → **函数**：原书在“线性映射与矩阵”中显式指向“函数”（聚合 1 次）。
- **书内交叉引用** → **插曲：“特征标表是方阵”的哲学启示**：原书在“线性映射与矩阵”中显式指向“插曲：“特征标表是方阵”的哲学启示”（聚合 1 次）。
- **书内交叉引用** → **线性算子及其性质**：原书在“线性映射与矩阵”中显式指向“线性算子及其性质”（聚合 1 次）。
- **书内交叉引用** → **算子代数**：原书在“线性映射与矩阵”中显式指向“算子代数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Linear Maps and Matrices：完整数学理论卡

> English: **Linear Maps and Matrices**

## 来源与覆盖

- **原书位置:** I.3 §4.2
- **数学分支:** foundations
- **定义陈述:** 5
- **理论陈述:** 2
- **公式:** 27
- **概念标记:** 9
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. ear 映射

- **英文术语:** ear maps
- **证据位置:** PDF p.51-53; confidence `medium`

**中文结构化表述：** “ear 映射”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For this reason they are called linear maps, as was mentioned in the previous subsection.

### D2. 矩阵

- **英文术语:** matrix
- **证据位置:** PDF p.51-53; confidence `high`

**中文结构化表述：** 原文将该对象命名为“矩阵”；严格条件见英文陈述。

**原文严谨表述：**

> Some Fundamental Mathematical Definitions These numbers can be written in an array, as follows: ⎞ ⎛ a 11 a 12 a 1 n · · · ⎟⎟⎟⎟⎟⎠ ⎜⎜⎜⎜⎜⎝ a 21 a 22 a 2 n · · ·............. a m 2 a mn a m 1 · · · An array like this is called a matrix.

### D3. product

- **英文术语:** product
- **证据位置:** PDF p.51-53; confidence `high`

**中文结构化表述：** 原文将该对象命名为“product”；严格条件见英文陈述。

**原文严谨表述：**

> This matrix P is called the product of A and B and is written AB.

### D4. 所有

- **英文术语:** all
- **证据位置:** PDF p.51-53; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“所有”： V is n dimensional and the scalars come from the field F, then this group is called GL n (F) 。

**原文严谨表述：**

> If V is n dimensional and the scalars come from the field F, then this group is called GL n (F).

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.51-53; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> At the bottom we have real numbers, denoted by x and y.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.51 · `high`

$$
f(au + bv) = af (u) + bf(v)
$$

- **原始转写:** `f(au + bv) = af (u) + bf(v)`
- **英文上下文:** ture that linear maps preserve is that of linear combinations: a function f from one vector space to another every pair of vectors u, v ∈V and every pair of scalars a and b. From this one can deduce the more general
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.51 · `high`

$$
u, v \in V
$$

- **原始转写:** `u, v ∈V`
- **英文上下文:** every pair of vectors u, v ∈V and every pair of scalars
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.51 · `high`

$$
f(a_{1}v_{1} + \cdot \cdot \cdot + a_{n}v_{n})
$$

- **原始转写:** `f(a1v1 + · · · + anvn)`
- **英文上下文:** assertion that f(a1v1 + · · · + anvn) is always equal to
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.51 · `high`

$$
a_{1}f(v_{1}) + \cdot \cdot \cdot + a_{n}f(v_{n}).
$$

- **原始转写:** `a1f(v1) + · · · + anf(vn).`
- **英文上下文:** a and b. From this one can deduce the more general assertion that f(a1v1 + · · · + anvn) is always equal to Suppose that we wish to define a linear map from V to W. How much information do we need to provide? In
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.51 · `high`

$$
f : V \to W
$$

- **原始转写:** `f : V →W`
- **英文上下文:** W has a basis w1,..., wm, and that f : V →W is the lin-
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.51 · `high`

$$
a_{1}v_{1}+\cdot \cdot \cdot +a_{n}v_{n}
$$

- **原始转写:** `a1v1+· · ·+anvn`
- **英文上下文:** V can be written in the form a1v1+· · ·+anvn and since
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.51 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{n}f(v_{n}) a_{1}f(v_{1})+\cdot \cdot \cdot +
```

- **原始转写:** `anf(vn) a1f(v1)+· · ·+`
- **英文上下文:** ear map we would like to specify. Since every vector in V can be written in the form a1v1+· · ·+anvn and since have specified f completely. But each vector f (vj) is a linear combination of the basis vectors w1,..., wm:
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.51 · `high`

$$
f(v_{1}),..., f(v_{n})
$$

- **原始转写:** `f(v1),..., f(vn)`
- **英文上下文:** ear map we would like to specify. Since every vector in V can be written in the form a1v1+· · ·+anvn and since have specified f completely. But each vector f (vj) is a linear combination of the basis vectors w1,..., wm:
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.51 · `high`

$$
f (v_{j})
$$

- **原始转写:** `f (vj)`
- **英文上下文:** have specified f completely. But each vector f (vj) is
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.51 · `high`

$$
f(v_{j}) = a_{1 j} w_{1} + \cdot \cdot \cdot + a_{mj} w_{m}.
$$

- **原始转写:** `f(vj) = a1jw1 + · · · + amjwm.`
- **英文上下文:** a linear combination of the basis vectors w1,..., wm: that is, it can be written in the form Thus, to specify an individual f(vj) needs m numbers, the scalars a1j,..., amj. Since there are n different vec-
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.52 · `medium`

$$
\cdot \cdot \cdot \cdot \cdot \cdot
$$

- **原始转写:** `· · ·· · ·`
- **英文上下文:** a12 a1n representation theory [IV.9 §§5,6])..
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. definition · PDF p.52 · `medium`

$$
\cdot \cdot \cdot
$$

- **原始转写:** `· · ·`
- **英文上下文:** am1 linear maps are between infinite-dimensional vector spaces, and we close this section with two examples An array like this is called a matrix. It is important to
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. definition · PDF p.52 · `high`

$$
h(x) = f(x) + g(x)
$$

- **原始转写:** `h(x) = f(x) + g(x)`
- **英文上下文:** are functions, then their sum is the function h defined the linear map from U to W obtained by doing first g, then f. If the matrices of f and g, relative to certain number then af is the function k defined by the for-
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.52 · `high`

$$
k(x) = af (x)
$$

- **原始转写:** `k(x) = af (x)`
- **英文上下文:** mula k(x) = af (x). (So, for example, we could regard
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.52 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + 3x +
```

- **原始转写:** `x2+ 3x +`
- **英文上下文:** the polynomial x2+ 3x + 2 as a linear combination of
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.52 · `high`

$$
b_{1 k} v_{1}+\cdot \cdot \cdot +b_{nk} v_{n}
$$

- **原始转写:** `b1kv1+· · ·+bnkvn`
- **英文上下文:** combination b1kv1+· · ·+bnkvn of the basis vectors of
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.52 · `high`

$$
af^{\\text{prime}} + bg^{\\text{prime}}
$$

- **原始转写:** `af′+ bg′`
- **英文上下文:** derivative (af + bg)′is af′+ bg′. This is clearer if we
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.52 · `high`

$$
(af + bg)^{\\text{prime}}
$$

- **原始转写:** `(af + bg)′`
- **英文上下文:** derivative (af + bg)′is af′+ bg′. This is clearer if we
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.52 · `high`

$$
(af + bg) = a Df + b Dg.
$$

- **原始转写:** `(af + bg) = a Df + b Dg.`
- **英文上下文:** write Df for the derivative of f: then we are saying that of linear combinations of the basis vectors w1,..., wm of W. A second example uses integration. Let V be another
- **转写说明:** clean mathematical typography

### F20. matrix · PDF p.52 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{i 1} b_{1 j} +
```

- **原始转写:** `ai1b1j +`
- **英文上下文:** row i and column j of the matrix P of fg is ai1b1j +
- **转写说明:** expression appears truncated

### F21. definition · PDF p.52 · `high`

$$
a_{i 2} b_{2 j} +\cdot \cdot \cdot +a_{in} b_{nj}
$$

- **原始转写:** `ai2b2j+· · ·+ainbnj`
- **英文上下文:** row i and column j of the matrix P of fg is ai1b1j + variables. (The functions involved have to have certain properties for the definition to work, but let us ignore of A and B and is written AB. If you have not seen this
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.52 · `high`

$$
(Tf )(x) = u(x, y)f (y) dy.
$$

- **原始转写:** `(Tf)(x) =u(x, y)f (y) dy.`
- **英文上下文:** “general” and “linear”; some of the most important and kernels (which should not be confused with kernels of
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.52 · `high`

$$
f : V \to V
$$

- **原始转写:** `f : V →V`
- **英文上下文:** f : V →V that can be inverted; that is, for which there
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.52 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
fg(v) =
```

- **原始转写:** `fg(v) =`
- **英文上下文:** exists a linear map g : V →V such that fg(v) =
- **转写说明:** expression appears truncated

### F25. mathematical-expression · PDF p.52 · `high`

$$
g : V \to V
$$

- **原始转写:** `g : V →V`
- **英文上下文:** exists a linear map g : V →V such that fg(v) =
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.52 · `high`

$$
gf(v) = v
$$

- **原始转写:** `gf(v) = v`
- **英文上下文:** gf(v) = v for every vector v in V. These we can think
- **转写说明:** clean mathematical typography

### F27. definition · PDF p.52 · `high`

$$
(_{n}\mathbb{F})
$$

- **原始转写:** `n(F)`
- **英文上下文:** group is called GLn(F). The letters “G” and “L” stand for
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.51-53 · `medium`

**中文导读：** 这是“Linear Maps and Matrices”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> These can be made into vector spaces in a simple way: if f and g are functions, then their sum is the function h defined by the formula h(x) = f(x) + g(x), and if a is a real number then af is the function k defined by the formula k(x) = af (x).

### T2. 公式性陈述 · PDF p.51-53 · `medium`

**中文导读：** 这是“Linear Maps and Matrices”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The functions involved have to have certain properties for the definition to work, but let us ignore the technicalities.) Then we can define a linear map T on the space V by the formula (Tf)(x) = u(x, y)f (y) d y.


## 数学概念清单

- **lin — lin-** · PDF p.51
- **ear 映射 — ear maps** · PDF p.51
- **矩阵 — matrix** · PDF p.52
- **relative — relative to** · PDF p.52
- **所有 — all** · PDF p.52
- **二 — two** · PDF p.52
- **product — product** · PDF p.52
- **automorphisms — automorphisms** · PDF p.52
- **kernels — kernels** · PDF p.52

## 展开的原书交叉引用

### R1. Functions (I.2 §2.2)

- **对应英文:** Functions
- **图谱节点:** `section-core-axiom-2-2-functions-2e3888a`
- **出现次数:** 1
- **证据 PDF 页:** 52
> 原文在 PDF 第 52 页显式引用“Functions（I.2 §2.2）”。

### R2. 线性算子及其性质 (III.50)

- **对应英文:** Linear Operators and Their Properties
- **图谱节点:** `concept-linear-operators`
- **出现次数:** 1
- **证据 PDF 页:** 53
> 原文在 PDF 第 53 页显式引用“线性算子及其性质（III.50）”。

### R3. 算子代数 (IV.15)

- **对应英文:** Operator Algebras
- **图谱节点:** `field-operator-algebras`
- **出现次数:** 1
- **证据 PDF 页:** 53
> 原文在 PDF 第 53 页显式引用“算子代数（IV.15）”。

### R4. Interlude: The Philosophical Lessons of “The Character Table Is Square” (IV.9 §5)

- **对应英文:** Interlude: The Philosophical Lessons of “The Character Table Is Square”
- **图谱节点:** `section-field-representation-theory-5-interlude-the-philosophical-lessons-of-the-chara-c35d4e8`
- **出现次数:** 1
- **证据 PDF 页:** 52
> 原文在 PDF 第 52 页显式引用“Interlude: The Philosophical Lessons of “The Character Table Is Square”（IV.9 §5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
