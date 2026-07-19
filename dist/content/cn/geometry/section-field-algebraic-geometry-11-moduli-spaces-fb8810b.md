---
id: section-field-algebraic-geometry-11-moduli-spaces-fb8810b
lang: cn
name: 模空间理论
name_other: Moduli Spaces
name_cn: 模空间理论
name_en: Moduli Spaces
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“模空间理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_cn: 本节围绕“模空间理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_en: Within “Algebraic Geometry,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Moduli Spaces.” It is indexed as part of Geometry and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects: []
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: IV.4 §11
book_page: 371
book_page_end: 371
pdf_page: 394
pdf_page_end: 394
author: János Kollár
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- 模空间理论
- Moduli Spaces
- IV.4 §11
- 代数几何
- Algebraic Geometry
source_synopsis_en: ''
outline: []
parent: field-algebraic-geometry
parent_article: field-algebraic-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 54a940959532fec9960935018a056758eb3f7fc71f72e0c3391af44f86c0456e
source_character_count: 3549
content_path: cn/geometry/section-field-algebraic-geometry-11-moduli-spaces-fb8810b.md
relations:
- target: field-algebraic-geometry
  type: belongs_to
  label: 归属
  note: “模空间理论”是“代数几何”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-moduli-spaces
  type: explains
  label: 解释
  note: 原文章节“模空间理论”直接解释或展开知识节点“模空间”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: field-moduli-spaces-field
  type: explains
  label: 解释
  note: 原文章节“模空间理论”直接解释或展开知识节点“模空间理论”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: field-mirror-symmetry
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“模空间理论”显式引用“镜像对称（IV.16）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 394
  count: 1
  evidence_en:
  - fundamental position in string theory [IV.17 §2] and mirror symmetry [IV.16].
- target: section-field-vertex-operator-algebras-2-where-voas-come-from-d9620a5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“模空间理论”显式引用“Where VOAs Come From（IV.17 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 394
  count: 1
  evidence_en:
  - geometry, especially since the recent discovery of their fundamental position in string theory [IV.17 §2] and mirror symmetry
    [IV.16].
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-geometry-11-moduli-spaces-fb8810b
definition_count: 1
theory_statement_count: 0
formula_count: 21
concept_marker_count: 0
expanded_reference_count: 2
formula_confidence:
  low: 9
  high: 8
  medium: 4
---

# 模空间理论

> English: **Moduli Spaces**

## 概览

本节围绕“模空间理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**IV.4 §11**
- 书中页码：**371**
- PDF 页码：**394**
- 作者：**János Kollár**
- 所属文章：**代数几何** / Algebraic Geometry

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **代数几何**：“模空间理论”是“代数几何”之下的原文章节节点。
- **解释** → **模空间**：原文章节“模空间理论”直接解释或展开知识节点“模空间”。
- **解释** → **模空间理论**：原文章节“模空间理论”直接解释或展开知识节点“模空间理论”。
- **书内交叉引用** → **镜像对称**：原书在“模空间理论”中显式指向“镜像对称”（聚合 1 次）。
- **书内交叉引用** → **顶点算子代数从何而来**：原书在“模空间理论”中显式指向“顶点算子代数从何而来”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 模空间理论：完整数学理论卡

> English: **Moduli Spaces**

## 来源与覆盖

- **原书位置:** IV.4 §11
- **数学分支:** geometry
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 21
- **概念标记:** 0
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.394; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> The moduli orbifold (also called the moduli space) of smooth curves of genus g is denoted by M g.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.394 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= x(x --11)(xy) and + 1 (x, y)) has four symme- \mapsto (x, \pm y).
```

- **原始转写:** `= x(x --11)(xy) and + 1 (x, y)) has four symme- ↦(x, ±y).`
- **英文上下文:** six values are different, but there may be coincidences. For instance, we get only three different values if Effective Nullstellensatz g1f1 + · · · + gmfm = 1.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. mathematical-expression · PDF p.394 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{3} + 2y^{3} +
```

- **原始转写:** `x3+ 2y3+`
- **英文上下文:** x3+ 2y3+ 1 and 3x3+ 6y3+ 3 are different polyno-
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.394 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{3} + 6y^{3} +
```

- **原始转写:** `x3+ 6y3+`
- **英文上下文:** x3+ 2y3+ 1 and 3x3+ 6y3+ 3 are different polyno-
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.394 · `high`

$$
(\mathbb{C} \ {0, 1})/S_{3}
$$

- **原始转写:** `(C \ {0, 1})/S3`
- **英文上下文:** points of the quotient orbifold (C \ {0, 1})/S3. The orb-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.394 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2x^{3} + y^{3} +
```

- **原始转写:** `2x3+ y3+`
- **英文上下文:** 2x3+ y3+ 1, since they are obtained from each other
- **转写说明:** expression appears truncated

### F6. transform · PDF p.394 · `high`

$$
y^{2} = f (x), \text{where} f = ax^{3} + bx^{2} + cx + d.
$$

- **原始转写:** `y2= f (x), where f = ax3+ bx2+ cx + d.`
- **英文上下文:** nomenon. curve can be transformed into one given by an equation Moduli principle. In most cases of interest, the set of all algebraic varieties with fixed discrete invariants is
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.394 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y = \sqrt{}ay_{1}
```

- **原始转写:** `y = √ay1`
- **英文上下文:** coefficient of f to be 1. Indeed, substitute y = √ay1
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.394 · `low`

$$
x^{3} + \cdot \cdot \cdot
$$

- **原始转写:** `x3+ · · ·`
- **英文上下文:** x3+ · · ·. Second, we can make a substitution x =
- **转写说明:** expression appears truncated

### F9. mathematical-expression · PDF p.394 · `high`

$$
ux_{1} + v
$$

- **原始转写:** `ux1 + v`
- **英文上下文:** ux1 + v to get another elliptic curve with equation
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.394 · `high`

$$
y^{2} = f(ux_{1} + v) = f_{1}(x_{1}), \text{where} f_{1}
$$

- **原始转写:** `y2= f(ux1 + v) = f1(x1), where f1`
- **英文上下文:** ux1 + v to get another elliptic curve with equation smooth curves of genus g is denoted by Mg. These are among the most intensely studied orbifolds in algebraic down explicitly. One can see that these are the only
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.394 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y^{2} = (
```

- **原始转写:** `y2= (`
- **英文上下文:** up the form y2= (cubic polynomial).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. equation-or-identity · PDF p.394 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) = (x -
```

- **原始转写:** `f(x) = (x -`
- **英文上下文:** answer, look at the three roots of f, so f(x) = (x -
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.394 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
r_{1})(x-r_{2})(x-r_{3})
```

- **原始转写:** `r1)(x-r2)(x-r3)`
- **英文上下文:** r1)(x-r2)(x-r3). (Again, complex numbers inevitably
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.394 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x \mapsto (r_{2} -r_{1})x +
```

- **原始转写:** `x ↦(r2 -r1)x +`
- **英文上下文:** appear.) If we make the substitution x ↦(r2 -r1)x +
- **转写说明:** expression appears truncated

### F15. mathematical-expression · PDF p.394 · `high`

$$
f_{1}(x)
$$

- **原始转写:** `f1(x)`
- **英文上下文:** r1, we get a new polynomial f1(x), two of whose roots
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.394 · `high`

$$
y^{2} = x(x -1)(x -\lambda )
$$

- **原始转写:** `y2= x(x -1)(x -λ)`
- **英文上下文:** y2= x(x -1)(x -λ). So instead of the four unknown
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.394 · `medium`

$$
x \mapsto 1-x,
$$

- **原始转写:** `x ↦1-x,`
- **英文上下文:** any two roots. For instance, we can substitute x ↦1-x,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.394 · `high`

$$
\lambda \mapsto 1 -\lambda, \text{or} x \mapsto \lambda x, sending \lambda \mapsto \lambda ^{- 1}
$$

- **原始转写:** `λ ↦1 -λ, or x ↦λx, sending λ ↦λ-1`
- **英文上下文:** any two roots. For instance, we can substitute x ↦1-x, no common complex zero if and only if there are polynomials g1,..., gm such that together, the six values
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.394 · `medium`

$$
1 -\lambda, 1 -\lambda
$$

- **原始转写:** `1 -λ, 1 -λ`
- **英文上下文:** nomials g1,..., gm such that together, the six values -λ λ,1
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.394 · `medium`

$$
\lambda, 1 -\lambda,
$$

- **原始转写:** `λ, 1 -λ,`
- **英文上下文:** -λ λ,1 1 -λ,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.394 · `medium`

$$
1 -\lambda,
$$

- **原始转写:** `1 -λ,`
- **英文上下文:** λ,1 λ, 1 -λ, -λ Let us now make a guess that we can find gj with
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

未检测到独立的斜体定义标记。

## 展开的原书交叉引用

### R1. 镜像对称 (IV.16)

- **对应英文:** Mirror Symmetry
- **图谱节点:** `field-mirror-symmetry`
- **出现次数:** 1
- **证据 PDF 页:** 394
> 原文在 PDF 第 394 页显式引用“镜像对称（IV.16）”。

### R2. Where VOAs Come From (IV.17 §2)

- **对应英文:** Where VOAs Come From
- **图谱节点:** `section-field-vertex-operator-algebras-2-where-voas-come-from-d9620a5`
- **出现次数:** 1
- **证据 PDF 页:** 394
> 原文在 PDF 第 394 页显式引用“Where VOAs Come From（IV.17 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
