---
id: section-field-algebraic-geometry-7-varieties-schemes-orbifolds-and-stacks-004e613
lang: cn
name: 簇、概形、轨形与栈
name_other: Varieties, Schemes, Orbifolds, and Stacks
name_cn: 簇、概形、轨形与栈
name_en: Varieties, Schemes, Orbifolds, and Stacks
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“簇、概形、轨形与栈”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_cn: 本节围绕“簇、概形、轨形与栈”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_en: Within “Algebraic Geometry,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Varieties, Schemes, Orbifolds, and Stacks.” It is indexed as part of Geometry and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- irreducible
- 代数簇
- com
- plex
- scheme
- 维数
- 代数
- 曲线
- surface
- threefold
- orbifold
- stack
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: IV.4 §7
book_page: 366
book_page_end: 367
pdf_page: 389
pdf_page_end: 390
author: János Kollár
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- 簇、概形、轨形与栈
- Varieties, Schemes, Orbifolds, and Stacks
- IV.4 §7
- 代数几何
- Algebraic Geometry
- irreducible
- 代数簇
- com
- plex
- scheme
- 维数
- 代数
- 曲线
- surface
- threefold
- orbifold
- stack
source_synopsis_en: ''
outline: []
parent: field-algebraic-geometry
parent_article: field-algebraic-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: d7a03ceb5c27f782b10466a11dd102c306a5473b12a8ad36ae82a6df5edd6b23
source_character_count: 4343
content_path: cn/geometry/section-field-algebraic-geometry-7-varieties-schemes-orbifolds-and-stacks-004e613.md
relations:
- target: field-algebraic-geometry
  type: belongs_to
  label: 归属
  note: “簇、概形、轨形与栈”是“代数几何”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-geometry-7-varieties-schemes-orbifolds-and-stacks-004e613
definition_count: 4
theory_statement_count: 1
formula_count: 15
concept_marker_count: 12
expanded_reference_count: 0
formula_confidence:
  high: 7
  low: 7
  medium: 1
---

# 簇、概形、轨形与栈

> English: **Varieties, Schemes, Orbifolds, and Stacks**

## 概览

本节围绕“簇、概形、轨形与栈”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**IV.4 §7**
- 书中页码：**366**
- PDF 页码：**389**
- 作者：**János Kollár**
- 所属文章：**代数几何** / Algebraic Geometry

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **代数几何**：“簇、概形、轨形与栈”是“代数几何”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Varieties, Schemes, Orbifolds, and Stacks：完整数学理论卡

> English: **Varieties, Schemes, Orbifolds, and Stacks**

## 来源与覆盖

- **原书位置:** IV.4 §7
- **数学分支:** geometry
- **定义陈述:** 4
- **理论陈述:** 1
- **公式:** 15
- **概念标记:** 12
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.389-390; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It consists of two pieces, the z = 0 plane and the x = y = 0 line.

### D2. 代数簇

- **英文术语:** algebraic varieties
- **证据位置:** PDF p.389-390; confidence `medium`

**中文结构化表述：** “代数簇”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These basic building blocks are called irreducible algebraic sets or algebraic varieties.

### D3. irreducible

- **英文术语:** irreducible
- **证据位置:** PDF p.389-390; confidence `medium`

**中文结构化表述：** irreducible 的充要条件为：f is irreducible as a polynomial (or if it is the power of an irreducible polynomial)。

**原文严谨表述：**

> In general, the zero set f = 0 is irreducible as an algebraic set if and only if f is irreducible as a polynomial (or if it is the power of an irreducible polynomial).

### D4. orbifold

- **英文术语:** orbifold
- **证据位置:** PDF p.389-390; confidence `high`

**中文结构化表述：** 原文将该对象命名为“orbifold”；严格条件见英文陈述。

**原文严谨表述：**

> A variety made up of pieces like these is called an orbifold.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.389 · `high`

$$
y^{2} = x^{3} -x.
$$

- **原始转写:** `y2= x3-x.`
- **英文上下文:** y x Sometimes this is not exactly what one would naively expect. For instance, the curve in figure 2 has two con-
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.389 · `high`

$$
f = gh,
$$

- **原始转写:** `f = gh,`
- **英文上下文:** implication in one direction is easy to see: if f = gh,
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.389 · `high`

$$
f = x^{2}(x -1)(x -2)^{3}
$$

- **原始转写:** `f = x2(x -1)(x -2)3`
- **英文上下文:** f = x2(x -1)(x -2)3. It has degree 6 and three roots
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.389 · `high`

$$
x = 0, 1,
$$

- **原始转写:** `x = 0, 1,`
- **英文上下文:** at x = 0, 1, 2. These roots behave differently, however,
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.389 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) + ϵ =
```

- **原始转写:** `f(x) + ϵ =`
- **英文上下文:** f(x) + ϵ = 0 has two (complex) solutions near 0, one
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.389 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
xz = yz =
```

- **原始转写:** `xz = yz =`
- **英文上下文:** Consider the system xz = yz = 0 in 3-space. It consists
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.389 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2}y =
```

- **原始转写:** `x2y =`
- **英文上下文:** Similarly, it is natural to say that while x2y = 0 and
- **转写说明:** expression appears truncated

### F8. equation-or-identity · PDF p.389 · `high`

$$
x = y = 0
$$

- **原始转写:** `x = y = 0`
- **英文上下文:** of two pieces, the z = 0 plane and the x = y = 0
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.389 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
xy^{3} =
```

- **原始转写:** `xy3=`
- **英文上下文:** xy3= 0 define the same algebraic set (consisting of the
- **转写说明:** expression appears truncated

### F10. equation-or-identity · PDF p.389 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x = y^{2} =
```

- **原始转写:** `x = y2=`
- **英文上下文:** equations. Consider the systems x = y2= 0 and
- **转写说明:** expression appears truncated

### F11. definition · PDF p.389 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{3} = y =
```

- **原始转写:** `x3= y =`
- **英文上下文:** x3= y = 0 in 3-space. Both define the z-axis and it is
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.390 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x -cy = y^{3} =
```

- **原始转写:** `x -cy = y3=`
- **英文上下文:** other systems, like x -cy = y3= 0, if we want to see
- **转写说明:** expression appears truncated

### F13. mathematical-expression · PDF p.390 · `medium`

$$
(-x, -y)
$$

- **原始转写:** `(-x, -y)`
- **英文上下文:** to (-x, -y). Let us try to glue each point (x, y) to its
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.390 · `high`

$$
X \cap (f = 0)
$$

- **原始转写:** `X ∩(f = 0)`
- **英文上下文:** section X ∩(f = 0) has dimension one less than dim X
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.390 · `high`

$$
z^{2} = x^{2} + y^{2}.
$$

- **原始转写:** `z2= x2+ y2.`
- **英文上下文:** Algebraically, it is one half of the cone z2= x2+ y2.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.389-390 · `medium`

**中文导读：** 这是“Varieties, Schemes, Orbifolds, and Stacks”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There it is more complicated, but the above construction shows that it can be obtained from a plane by a reflection across a point.


## 数学概念清单

- **irreducible — irreducible** · PDF p.389
- **代数簇 — algebraic varieties** · PDF p.389
- **com — com-** · PDF p.389
- **plex — plex** · PDF p.389
- **scheme — scheme** · PDF p.390
- **维数 — dimension** · PDF p.390
- **代数 — algebraic** · PDF p.390
- **曲线 — curve** · PDF p.390
- **surface — surface** · PDF p.390
- **threefold — threefold** · PDF p.390
- **orbifold — orbifold** · PDF p.390
- **stack — stack** · PDF p.390

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
