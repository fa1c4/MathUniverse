---
id: section-field-moduli-spaces-field-2-1-moduli-of-elliptic-curves-5d565f3
lang: cn
name: 椭圆曲线的模空间
name_other: Moduli of Elliptic Curves
name_cn: 椭圆曲线的模空间
name_en: Moduli of Elliptic Curves
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“椭圆曲线的模空间”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“模空间理论”以及几何知识体系中的位置。
summary_cn: 本节围绕“椭圆曲线的模空间”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“模空间理论”以及几何知识体系中的位置。
summary_en: Within “Moduli Spaces,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Moduli of Elliptic Curves.” It is indexed as part of Geometry and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- 格
- 离散
- basis
- 非
- 椭圆曲线
- subgroup
- marked
- 集合
- Teichmüller 空间
- 连续
- 黎曼曲面的family
- oriented
- 基本
- parallelogram
- bundle
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: IV.8 §2.1
book_page: 412
book_page_end: 413
pdf_page: 435
pdf_page_end: 436
author: David D. Ben-Zvi
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#38bdf8'
keywords:
- 椭圆曲线的模空间
- Moduli of Elliptic Curves
- IV.8 §2.1
- 模空间理论
- Moduli Spaces
- 格
- 离散
- basis
- 非
- 椭圆曲线
- subgroup
- marked
- 集合
- Teichmüller 空间
- 连续
- 黎曼曲面的family
- oriented
- 基本
- parallelogram
- bundle
source_synopsis_en: ''
outline: []
parent: section-field-moduli-spaces-field-2-the-moduli-of-curves-and-teichmuller-spaces-8406546
parent_article: field-moduli-spaces-field
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 12c3b3b51aba55e6c454e1aa544e0a05b9ce30345cf4784d62a7184fbc0453d2
source_character_count: 6892
content_path: cn/geometry/section-field-moduli-spaces-field-2-1-moduli-of-elliptic-curves-5d565f3.md
relations:
- target: section-field-moduli-spaces-field-2-the-moduli-of-curves-and-teichmuller-spaces-8406546
  type: belongs_to
  label: 归属
  note: “椭圆曲线的模空间”是“曲线的模与泰希米勒空间”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-4-the-general-goals-of-mathematical-research-4-discovering-patterns-07ea612
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线的模空间”显式引用“Discovering Patterns（I.4 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 435
  count: 1
  evidence_en:
  - are also discussed in the general goals of mathematical research [I.4 §4]. A basis for a lattice L is a pair of complex
    numbers u and v belonging to L such
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线的模空间”显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 435
  count: 1
  evidence_en:
  - 'is useful, because any surface E of genus 1 has lots of symmetries, or automorphisms [I.3 §4.1]: there is always a holomorphic
    automorphism of E taking any'
- target: section-field-algebraic-topology-2-homotopy-groups-5b70090
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线的模空间”显式引用“同伦群（IV.6 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 436
  count: 1
  evidence_en:
  - order. From the geometric point of view of the elliptic curve E , L is the fundamental group [IV.6 §2] of E , and the
    orientation condition says that we generate L
math_content_version: 0.5.0
source_catalog_id: section-field-moduli-spaces-field-2-1-moduli-of-elliptic-curves-5d565f3
definition_count: 3
theory_statement_count: 2
formula_count: 13
concept_marker_count: 15
expanded_reference_count: 3
formula_confidence:
  high: 11
  low: 1
  medium: 1
---

# 椭圆曲线的模空间

> English: **Moduli of Elliptic Curves**

## 概览

本节围绕“椭圆曲线的模空间”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“模空间理论”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**IV.8 §2.1**
- 书中页码：**412**
- PDF 页码：**435**
- 作者：**David D. Ben-Zvi**
- 所属文章：**模空间理论** / Moduli Spaces

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **曲线的模与泰希米勒空间**：“椭圆曲线的模空间”是“曲线的模与泰希米勒空间”之下的原文章节节点。
- **书内交叉引用** → **发现模式**：原书在“椭圆曲线的模空间”中显式指向“发现模式”（聚合 1 次）。
- **书内交叉引用** → **同态、同构与自同构**：原书在“椭圆曲线的模空间”中显式指向“同态、同构与自同构”（聚合 1 次）。
- **书内交叉引用** → **同伦群**：原书在“椭圆曲线的模空间”中显式指向“同伦群”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Moduli of Elliptic Curves：完整数学理论卡

> English: **Moduli of Elliptic Curves**

## 来源与覆盖

- **原书位置:** IV.8 §2.1
- **数学分支:** geometry
- **定义陈述:** 3
- **理论陈述:** 2
- **公式:** 13
- **概念标记:** 15
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.435-436; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> For example, we can look at a quotient of C by Z, which means that we regard two complex numbers z and w as equivalent if z - w is an integer.

### D2. 离散

- **英文术语:** discrete
- **证据位置:** PDF p.435-436; confidence `medium`

**中文结构化表述：** “离散”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Second, it is discrete, which means that there is a constant d > 0 such that the distance between any two points in L is at least d.

### D3. 椭圆曲线

- **英文术语:** elliptic curve
- **证据位置:** PDF p.435-436; confidence `medium`

**中文结构化表述：** “椭圆曲线”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that a marked elliptic curve is an elliptic curve E, e together with the choice of an oriented basis ω 1, ω 2 for the associated lattice (fundamental group) L of E.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.435 · `high`

$$
au + bv
$$

- **原始转写:** `au + bv`
- **英文上下文:** that every z in L can be written in the form au + bv
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.435 · `high`

$$
L =\mathbb{Z}\oplus \mathbb{Z}
$$

- **原始转写:** `L = Z⊕Z`
- **英文上下文:** for example, if L = Z⊕Z, then the obvious basis is u = 1
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.435 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
v = 1 +
```

- **原始转写:** `v = 1 +`
- **英文上下文:** and v = i, but u = 1 and v = 1 + i would do just as
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.435 · `high`

$$
e \in E.
$$

- **原始转写:** `e ∈E.`
- **英文上下文:** face E of genus 1, equipped with a marked point e ∈E.
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.435 · `medium`

$$
L \subset \mathbb{C}
$$

- **原始转写:** `L ⊂C`
- **英文上下文:** face E of genus 1, equipped with a marked point e ∈E. Elliptic curves, up to isomorphism, are in bijection with Remark. In fact, since L ⊂C is a subgroup of the Abelian group C, the elliptic curve E = C/L is naturally an
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.435 · `high`

$$
E =\mathbb{C}/L
$$

- **原始转写:** `E = C/L`
- **英文上下文:** lian group C, the elliptic curve E = C/L is naturally an
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.436 · `high`

$$
a + b\omega
$$

- **原始转写:** `a + bω`
- **英文上下文:** the set of all integer combinations a + bω of 1 and ω)
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.436 · `high`

$$
\omega _{1}, \omega _{2} \in L
$$

- **原始转写:** `ω1, ω2 ∈L`
- **英文上下文:** basis ω1, ω2 ∈L: that is, we represent L as the set
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.436 · `high`

$$
a\omega _{1} + b\omega _{2}
$$

- **原始转写:** `aω1 + bω2`
- **英文上下文:** of all integer combinations aω1 + bω2. We do this in
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.436 · `high`

$$
\omega _{1}, \omega _{1}+\omega _{2}
$$

- **原始转写:** `ω1, ω1+ω2`
- **英文上下文:** ented. (That is, the numbers 0, ω1, ω1+ω2, and ω2 list
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.436 · `high`

$$
A = \omega _{1}, B = \omega _{2}
$$

- **原始转写:** `A = ω1, B = ω2`
- **英文上下文:** by two loops, or “meridians,” A = ω1, B = ω2, which
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.436 · `high`

$$
\omega = \omega _{2}/\omega _{1}
$$

- **原始转写:** `ω = ω2/ω1`
- **英文上下文:** 1 and hence ω2 into ω = ω2/ω1. The orientation con-
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.436 · `high`

$$
L =\mathbb{Z}1 \oplus \mathbb{Z}\omega
$$

- **原始转写:** `L = Z1 ⊕Zω`
- **英文上下文:** mines a unique oriented lattice L = Z1 ⊕Zω (that is,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.435-436 · `medium`

**中文导读：** 这是“Moduli of Elliptic Curves”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, since L ⊂ C is a subgroup of the Abelian group C, the elliptic curve E = C /L is naturally an Abelian group, with e as its identity element.

### T2. 公式性陈述 · PDF p.435-436 · `medium`

**中文导读：** 这是“Moduli of Elliptic Curves”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We saw earlier that an elliptic curve is defined by a lattice L and an identity e.


## 数学概念清单

- **格 — lattice** · PDF p.435
- **离散 — discrete** · PDF p.435
- **basis — basis** · PDF p.435
- **非 — not** · PDF p.435
- **椭圆曲线 — elliptic curve** · PDF p.435
- **subgroup — subgroup** · PDF p.435
- **marked — marked** · PDF p.436
- **集合 — set** · PDF p.436
- **Teichmüller 空间 — Teichmüller space** · PDF p.436
- **连续 — continuous** · PDF p.436
- **黎曼曲面的family — family of Riemann surfaces** · PDF p.436
- **oriented — oriented** · PDF p.436
- **基本 — fundamental** · PDF p.436
- **parallelogram — parallelogram** · PDF p.436
- **bundle — bundle** · PDF p.436

## 展开的原书交叉引用

### R1. Homomorphisms, Isomorphisms, and Automorphisms (I.3 §4.1)

- **对应英文:** Homomorphisms, Isomorphisms, and Automorphisms
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91`
- **出现次数:** 1
- **证据 PDF 页:** 435
> 原文在 PDF 第 435 页显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”。

### R2. Discovering Patterns (I.4 §4)

- **对应英文:** Discovering Patterns
- **图谱节点:** `section-article-i-4-the-general-goals-of-mathematical-research-4-discovering-patterns-07ea612`
- **出现次数:** 1
- **证据 PDF 页:** 435
> 原文在 PDF 第 435 页显式引用“Discovering Patterns（I.4 §4）”。

### R3. 同伦群 (IV.6 §2)

- **对应英文:** Homotopy Groups
- **图谱节点:** `section-field-algebraic-topology-2-homotopy-groups-5b70090`
- **出现次数:** 1
- **证据 PDF 页:** 436
> 原文在 PDF 第 436 页显式引用“同伦群（IV.6 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
