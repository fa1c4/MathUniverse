---
id: section-field-algebraic-geometry-10-classification-of-curves-3ce7026
lang: cn
name: 曲线的分类
name_other: Classification of Curves
name_cn: 曲线的分类
name_en: Classification of Curves
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“曲线的分类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_cn: 本节围绕“曲线的分类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_en: Within “Algebraic Geometry,” this section studies classification, equivalence, and the invariants used to distinguish
  objects for “Classification of Curves.” It is indexed as part of Geometry and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- 离散
- 不变量
- 亏格
- 黎曼
- sphere
- hyperelliptic
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: IV.4 §10
book_page: 369
book_page_end: 371
pdf_page: 392
pdf_page_end: 394
author: János Kollár
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- 曲线的分类
- Classification of Curves
- IV.4 §10
- 代数几何
- Algebraic Geometry
- 离散
- 不变量
- 亏格
- 黎曼
- sphere
- hyperelliptic
source_synopsis_en: ''
outline: []
parent: field-algebraic-geometry
parent_article: field-algebraic-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: bfe31ce09d145c4aa7429c5bf5ce4d220e8033dce843c8185edbb07cf1485c32
source_character_count: 5803
content_path: cn/geometry/section-field-algebraic-geometry-10-classification-of-curves-3ce7026.md
relations:
- target: field-algebraic-geometry
  type: belongs_to
  label: 归属
  note: “曲线的分类”是“代数几何”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-differential-topology
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曲线的分类”显式引用“微分拓扑（IV.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 393
  count: 1
  evidence_en:
  - us that we get a sphere with a certain number of handles attached (see differential topology [IV.7]). The genus of the
    curve is defined to be the number of these
- target: concept-elliptic-curves
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曲线的分类”显式引用“椭圆曲线（III.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 393
  count: 1
  evidence_en:
  - f(x) , where f has degree 3. Genus-1 curves are usually called elliptic curves [III.21], since they first appeared (in
    the guise of elliptic integrals) in connec-
- target: field-moduli-spaces-field
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曲线的分类”显式引用“模空间理论（IV.8）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 393
  count: 1
  evidence_en:
  - another algebraic variety, called the moduli space [IV.8]. Moreover, we would like the variety used for this parametrization
    to be chosen as economically as pos-
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-geometry-10-classification-of-curves-3ce7026
definition_count: 4
theory_statement_count: 1
formula_count: 13
concept_marker_count: 6
expanded_reference_count: 3
formula_confidence:
  high: 8
  medium: 4
  low: 1
---

# 曲线的分类

> English: **Classification of Curves**

## 概览

本节围绕“曲线的分类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**IV.4 §10**
- 书中页码：**369**
- PDF 页码：**392**
- 作者：**János Kollár**
- 所属文章：**代数几何** / Algebraic Geometry

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **代数几何**：“曲线的分类”是“代数几何”之下的原文章节节点。
- **书内交叉引用** → **微分拓扑**：原书在“曲线的分类”中显式指向“微分拓扑”（聚合 1 次）。
- **书内交叉引用** → **椭圆曲线**：原书在“曲线的分类”中显式指向“椭圆曲线”（聚合 1 次）。
- **书内交叉引用** → **模空间理论**：原书在“曲线的分类”中显式指向“模空间理论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Classification of Curves：完整数学理论卡

> English: **Classification of Curves**

## 来源与覆盖

- **原书位置:** IV.4 §10
- **数学分支:** geometry
- **定义陈述:** 4
- **理论陈述:** 1
- **公式:** 13
- **概念标记:** 6
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. 不变量

- **英文术语:** invariants
- **证据位置:** PDF p.392-394; confidence `medium`

**中文结构化表述：** “不变量”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such integers are called discrete invariants.

### D2. 亏格

- **英文术语:** genus
- **证据位置:** PDF p.392-394; confidence `high`

**中文结构化表述：** “亏格”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The genus of the curve is defined to be the number of these handles (that is, the genus of the corresponding surface).

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.392-394; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To see what this means in practice, let us look at some examples.

### D4. sphere

- **英文术语:** sphere
- **证据位置:** PDF p.392-394; confidence `medium`

**中文结构化表述：** “sphere”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (This means that y takes two different values for each x, the positive and negative square roots of x(x - 1)(x - 2), but if one moves x about, one can let y vary in a continuous way.) The sphere minus two slits is topologically like a cylinder, hence the complex cubic is glued together from two cylinders.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.393 · `high`

$$
y^{2} = f(x)
$$

- **原始转写:** `y2= f(x)`
- **英文上下文:** equation y2= f(x), where f has degree 3. What is the
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.393 · `high`

$$
y^{2} = x(x -1)(x -2).
$$

- **原始转写:** `y2= x(x -1)(x -2).`
- **英文上下文:** Consider the special case y2= x(x -1)(x -2).
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.393 · `high`

$$
0 \le x \le
$$

- **原始转写:** `0 ⩽x ⩽`
- **英文上下文:** 0 ⩽x ⩽1 and the half line 2 ⩽x ⩽+∞from the Rie-
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.393 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le x \le +\infty
```

- **原始转写:** `⩽x ⩽+∞`
- **英文上下文:** 0 ⩽x ⩽1 and the half line 2 ⩽x ⩽+∞from the Rie-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.393 · `medium`

$$
x(x -1)(x -2)
$$

- **原始转写:** `x(x -1)(x -2)`
- **英文上下文:** 0 ⩽x ⩽1 and the half line 2 ⩽x ⩽+∞from the Rie- \int mann sphere, then the function y = has two branches. (This means that y takes two differ-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.393 · `high`

$$
(d_{2} -1)(d -2)
$$

- **原始转写:** `2(d -1)(d -2)`
- **英文上下文:** 2(d -1)(d -2), but I find this hard to see
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.393 · `high`

$$
y = x^{2}
$$

- **原始转写:** `y = x2`
- **英文上下文:** by an equation y = x2. The polynomial map t ↦(t, t2),
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.393 · `high`

$$
t \mapsto (t, t^{2}),
$$

- **原始转写:** `t ↦(t, t2),`
- **英文上下文:** by an equation y = x2. The polynomial map t ↦(t, t2),
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.393 · `medium`

$$
f(x), \text{where} f
$$

- **原始转写:** `f(x), where f`
- **英文上下文:** Genus 2. Every curve of genus 2 can be given by an equation of the form y2 = degree 5. (These curves are singular at infinity.) More
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.393 · `medium`

$$
(x, y) \mapsto x
$$

- **原始转写:** `(x, y) ↦x`
- **英文上下文:** with its inverse (x, y) ↦x, shows that this parabola is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. equation-or-identity · PDF p.393 · `high`

$$
y = x^{3}
$$

- **原始转写:** `y = x3`
- **英文上下文:** ing is that y = x3is the wrong cubic to look at. It is
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.394 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x, y) \mapsto (-x, \pm
```

- **原始转写:** `(x, y) ↦(-x, ±`
- **英文上下文:** tic curve y2 not form a separate family. One can move continuously from any hyperelliptic curve to a general curve of the (An unusual feature of elliptic curves is that they all
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.394 · `medium`

$$
\mathbb{C} \ {0, 1}.
$$

- **原始转写:** `C \ {0, 1}.`
- **英文上下文:** tations of a three-element set) on the set C \ {0, 1}.
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.392-394 · `medium`

**中文导读：** 这是“Classification of Curves”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The polynomial map t ↦ (t, t 2), with its inverse (x, y) ↦ x, shows that this parabola is isomorphic to a line, so again has genus 0.


## 数学概念清单

- **离散 — discrete** · PDF p.393
- **不变量 — invariants** · PDF p.393
- **亏格 — genus** · PDF p.393
- **黎曼 — Riemann** · PDF p.393
- **sphere — sphere** · PDF p.393
- **hyperelliptic — hyperelliptic** · PDF p.393

## 展开的原书交叉引用

### R1. 椭圆曲线 (III.21)

- **对应英文:** Elliptic Curves
- **图谱节点:** `concept-elliptic-curves`
- **出现次数:** 1
- **证据 PDF 页:** 393
> 原文在 PDF 第 393 页显式引用“椭圆曲线（III.21）”。

### R2. 微分拓扑 (IV.7)

- **对应英文:** Differential Topology
- **图谱节点:** `field-differential-topology`
- **出现次数:** 1
- **证据 PDF 页:** 393
> 原文在 PDF 第 393 页显式引用“微分拓扑（IV.7）”。

### R3. 模空间理论 (IV.8)

- **对应英文:** Moduli Spaces
- **图谱节点:** `field-moduli-spaces-field`
- **出现次数:** 1
- **证据 PDF 页:** 393
> 原文在 PDF 第 393 页显式引用“模空间理论（IV.8）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
