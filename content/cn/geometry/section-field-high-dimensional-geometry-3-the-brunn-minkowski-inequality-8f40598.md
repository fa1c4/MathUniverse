---
id: section-field-high-dimensional-geometry-3-the-brunn-minkowski-inequality-8f40598
lang: cn
name: Brunn–Minkowski 不等式
name_other: The Brunn-Minkowski Inequality
name_cn: Brunn–Minkowski 不等式
name_en: The Brunn-Minkowski Inequality
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“Brunn–Minkowski 不等式”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“高维几何及其概率类比”以及几何知识体系中的位置。
summary_cn: 本节围绕“Brunn–Minkowski 不等式”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“高维几何及其概率类比”以及几何知识体系中的位置。
summary_en: Within “High-Dimensional Geometry and Its Probabilistic Analogues,” this section develops the topic's definitions,
  questions, examples, and conceptual relationships for “The Brunn-Minkowski Inequality.” It is indexed as part of Geometry
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 集合
- equality
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: IV.26 §3
book_page: 672
book_page_end: 673
pdf_page: 695
pdf_page_end: 696
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- Brunn–Minkowski 不等式
- The Brunn-Minkowski Inequality
- IV.26 §3
- 高维几何及其概率类比
- High-Dimensional Geometry and Its Probabilistic Analogues
- 集合
- equality
source_synopsis_en: ''
outline: []
parent: field-high-dimensional-geometry
parent_article: field-high-dimensional-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e61a2106a345b42494915eded374f11ae110b2245956db8115dffe0ed7213a5e
source_character_count: 5273
content_path: cn/geometry/section-field-high-dimensional-geometry-3-the-brunn-minkowski-inequality-8f40598.md
relations:
- target: field-high-dimensional-geometry
  type: belongs_to
  label: 归属
  note: “Brunn–Minkowski 不等式”是“高维几何及其概率类比”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-compactness
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Brunn–Minkowski 不等式”显式引用“紧致性与紧化（III.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 695
  count: 1
  evidence_en:
  - approach to the isoperimetric principle. Let us see why. Let C be a compact set [III.9] in R n whose volume is equal to
    that of the unit ball B . We want to show that
math_content_version: 0.5.0
source_catalog_id: section-field-high-dimensional-geometry-3-the-brunn-minkowski-inequality-8f40598
definition_count: 2
theory_statement_count: 6
formula_count: 22
concept_marker_count: 2
expanded_reference_count: 1
formula_confidence:
  high: 17
  low: 4
  medium: 1
---

# Brunn–Minkowski 不等式

> English: **The Brunn-Minkowski Inequality**

## 概览

本节围绕“Brunn–Minkowski 不等式”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“高维几何及其概率类比”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**IV.26 §3**
- 书中页码：**672**
- PDF 页码：**695**
- 作者：**Keith Ball**
- 所属文章：**高维几何及其概率类比** / High-Dimensional Geometry and Its Probabilistic Analogues

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **高维几何及其概率类比**：“Brunn–Minkowski 不等式”是“高维几何及其概率类比”之下的原文章节节点。
- **书内交叉引用** → **紧致性与紧化**：原书在“Brunn–Minkowski 不等式”中显式指向“紧致性与紧化”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Brunn-Minkowski Inequality：完整数学理论卡

> English: **The Brunn-Minkowski Inequality**

## 来源与覆盖

- **原书位置:** IV.26 §3
- **数学分支:** geometry
- **定义陈述:** 2
- **理论陈述:** 6
- **公式:** 22
- **概念标记:** 2
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 集合

- **英文术语:** sets
- **证据位置:** PDF p.695-696; confidence `medium`

**中文结构化表述：** “集合”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If C and D are sets, then the sum C + D consists of all points which can be obtained by adding a point of C to a point of D.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.695-696; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We place a copy of the square at each point of the triangle (some of these are illustrated) and the set C + D consists of all points that are included in all these squares.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.695 · `high`

$$
(C)^{1 /n}
$$

- **原始转写:** `(C)1/n`
- **英文上下文:** and each of vol(C)1/nand vol(D)1/nis equal to 1: the
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.695 · `high`

$$
(D)^{1 /n}
$$

- **原始转写:** `(D)1/n`
- **英文上下文:** and each of vol(C)1/nand vol(D)1/nis equal to 1: the
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.695 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\ge ^{n}1 +
```

- **原始转写:** `n⩾1 +`
- **英文上下文:** of two cubes, it is certainly true that 2n⩾1 + 1. But the
- **转写说明:** expression appears truncated

### F4. inequality · PDF p.695 · `high`

$$
(C + D)^{1 /n} \ge vol(C)^{1 /n} + vol(D)^{1 /n}.
$$

- **原始转写:** `(C + D)1/n⩾vol(C)1/n+ vol(D)1/n.`
- **英文上下文:** selves. It states that (as long as the two sets C and D are not empty) The inequality looks a bit technical, if only because the volumes appearing in the inequality are raised to the
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.695 · `high`

$$
C + \varepsilon B
$$

- **原始转写:** `C + εB`
- **英文上下文:** C + εB and C is a shell around C of width ε, so we can
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.695 · `high`

$$
(C_{\varepsilon \to 0} + \varepsilon B) -vol(C)
$$

- **原始转写:** `ε→0(C + εB) -vol(C)`
- **英文上下文:** C + εB and C is a shell around C of width ε, so we can express the surface area as a limit as ε approaches 0: Now the Brunn-Minkowski inequality tells us that vol(C + εB)1/n⩾vol(C)1/n+ vol(εB)1/n.
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.695 · `high`

$$
(C + \varepsilon B)^{1 /n} \ge vol(C)^{1 /n} + vol(\varepsilon B)^{1 /n}.
$$

- **原始转写:** `(C + εB)1/n⩾vol(C)1/n+ vol(εB)1/n.`
- **英文上下文:** ε→0 Now the Brunn-Minkowski inequality tells us that
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.695 · `high`

$$
(C+D)^{1 /n} = 2
$$

- **原始转写:** `(C+D)1/n= 2`
- **英文上下文:** volume of C + D is 2n. So, in this case, vol(C+D)1/n= 2
- **转写说明:** clean mathematical typography

### F9. inequality · PDF p.696 · `high`

$$
(C)^{1 /n} + \varepsilon vol(B)^{1 /n} = (1 + \varepsilon ) vol(B)^{1 /n}
$$

- **原始转写:** `(C)1/n+ ε vol(B)1/n= (1 + ε) vol(B)1/n`
- **英文上下文:** The right-hand side of this inequality is Khovanskii and Teissier (using a discovery of D. Berntheory of mixed volumes and the Hodge index theorem the surface area is at least
- **转写说明:** clean mathematical typography

### F10. inequality · PDF p.696 · `high`

$$
(\varepsilon B) = \varepsilon ^{n} vol(B)
$$

- **原始转写:** `(εB) = εnvol(B)`
- **英文上下文:** The right-hand side of this inequality is Khovanskii and Teissier (using a discovery of D. Berntheory of mixed volumes and the Hodge index theorem the surface area is at least
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.696 · `high`

$$
(C) = vol(B)
$$

- **原始转写:** `(C) = vol(B)`
- **英文上下文:** The right-hand side of this inequality is Khovanskii and Teissier (using a discovery of D. Berntheory of mixed volumes and the Hodge index theorem the surface area is at least
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.696 · `high`

$$
(_{\varepsilon \to 0}1 + \varepsilon )^{n} vol(B) -vol(C)
$$

- **原始转写:** `ε→0(1 + ε)nvol(B) -vol(C)`
- **英文上下文:** the surface area is at least in algebraic geometry. (1 + ε)nvol(B) -vol(B) = lim
- **转写说明:** clean mathematical typography

### F13. limit · PDF p.696 · `high`

$$
(_{\varepsilon \to 0}1 + \varepsilon )^{n} vol(B) -vol(B)
$$

- **原始转写:** `ε→0(1 + ε)nvol(B) -vol(B)`
- **英文上下文:** ε ε→0 ably large, then it has a large surface or boundary. Again as in section 2, this limit is n vol(B) and we
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.696 · `high`

$$
(C_{2} + D)
$$

- **原始转写:** `2(C + D)`
- **英文上下文:** 2(C + D), then its volume is scaled by
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.696 · `high`

$$
1/2^{n}
$$

- **原始转写:** `1/2n`
- **英文上下文:** 1/2nand the nth root of this volume is scaled by1
- **转写说明:** clean mathematical typography

### F16. inequality · PDF p.696 · `high`

$$
vol_{2}(C)^{1 /n} + 1
$$

- **原始转写:** `2vol(C)1/n + 1`
- **英文上下文:** Therefore, the inequality can be rewritten the ball; for example, C might be the set pictured in 2(C + D))1/n ⩾1 vol(1
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.696 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(C_{2} + D))^{1 /n} \ge ^{1}
```

- **原始转写:** `2(C + D))1/n ⩾1`
- **英文上下文:** the ball; for example, C might be the set pictured in 2vol(C)1/n + 1 vol(1 2vol(D)1/n.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. inequality · PDF p.696 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x_{2} +^{2}\frac{1}{2}voly \ge (D)\sqrt{}^{1}xy^{/n}. for
```

- **原始转写:** `2x +2 12voly ⩾(D)√1xy/n. for`
- **英文上下文:** 2(C + D))1/n ⩾1 vol(1 Now extend the set C by including all points of the positive numbers, the right-hand side of this inequality
- **转写说明:** clean mathematical typography

### F19. inequality · PDF p.696 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(C_{2} + D))^{1 /n} \ge
```

- **原始转写:** `2(C + D))1/n ⩾`
- **英文上下文:** when deducing the isoperimetric inequality (the dashed vol(C)1/nvol(D)1/n vol(1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.696 · `high`

$$
(C)^{1 /n} vol(D)^{1 /n}
$$

- **原始转写:** `(C)1/nvol(D)1/n`
- **英文上下文:** 2(C + D))1/n ⩾ vol(1 curve in figure 6 shows the boundary of the extended
- **转写说明:** clean mathematical typography

### F21. inequality · PDF p.696 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(C_{2} + D)) \ge
```

- **原始转写:** `2(C + D)) ⩾`
- **英文上下文:** trated). Then if c is a point in C and d is a point in D, vol(1 vol(C) vol(D). (2)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.696 · `medium`

$$
(C) vol(D).
$$

- **原始转写:** `(C) vol(D).`
- **英文上下文:** vol(1 2(C + D)) ⩾ (2) we are guaranteed that c and d are separated by a dis-
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.695-696 · `medium`

**中文导读：** 这是“The Brunn-Minkowski Inequality”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Brunn-Minkowski Inequality The two-dimensional isoperimetric principle was essentially proved in 1841 by Steiner, although there was a technical gap in the argument which was filled later.

### T2. 理论陈述 · PDF p.695-696 · `medium`

**中文导读：** 这是“The Brunn-Minkowski Inequality”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A couple of decades later a different approach to the principle, with far-reaching consequences, was found by hermann minkowski [VI.64]—an approach which was inspired by an idea of Hermann Brunn.

### T3. 理论陈述 · PDF p.695-696 · `medium`

**中文导读：** 这是“The Brunn-Minkowski Inequality”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It states that (as long as the two sets C and D are not empty) vol (C + D) 1 /n ⩾ vol (C) 1 /n + vol (D) 1 /n.

### T4. 理论陈述 · PDF p.695-696 · `medium`

**中文导读：** 这是“The Brunn-Minkowski Inequality”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The importance of the Brunn-Minkowski inequality stems from the fact that it is the most fundamental principle relating volume to the operation of addition, which is the operation that gives space its structure.

### T5. 公式性陈述 · PDF p.695-696 · `medium`

**中文导读：** 这是“The Brunn-Minkowski Inequality”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> At the start of this section it was explained that Minkowski’s formulation of Brunn’s idea provided a new approach to the isoperimetric principle.

### T6. 定理 · PDF p.695-696 · `high`

**中文导读：** 这是“The Brunn-Minkowski Inequality”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Bernstein) found an astonishing connection between the theory of mixed volumes and the Hodge index theorem in algebraic geometry.


## 数学概念清单

- **集合 — sets** · PDF p.695
- **equality — with equality** · PDF p.695

## 展开的原书交叉引用

### R1. 紧致性与紧化 (III.9)

- **对应英文:** Compactness and Compactification
- **图谱节点:** `concept-compactness`
- **出现次数:** 1
- **证据 PDF 页:** 695
> 原文在 PDF 第 695 页显式引用“紧致性与紧化（III.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
