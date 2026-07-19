---
id: section-field-algebraic-topology-2-homotopy-groups-5b70090
lang: cn
name: 同伦群
name_other: Homotopy Groups
name_cn: 同伦群
name_en: Homotopy Groups
kind: section
kind_label: 原文章节
branch: topology
branch_name: 拓扑
summary: 本节围绕“同伦群”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。
summary_cn: 本节围绕“同伦群”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。
summary_en: Within “Algebraic Topology,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Homotopy Groups.” It is indexed as part of Topology and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- 基本群
- loops
- winding 数
- 数
- homotopy
- 等价性
- contractible
- homotopy equivalent
- homotopy type
- follows
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？
section: IV.6 §2
book_page: 385
book_page_end: 387
pdf_page: 408
pdf_page_end: 410
author: Burt Totaro
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#2dd4bf'
keywords:
- 同伦群
- Homotopy Groups
- IV.6 §2
- 代数拓扑
- Algebraic Topology
- 基本群
- loops
- winding 数
- 数
- homotopy
- 等价性
- contractible
- homotopy equivalent
- homotopy type
- follows
source_synopsis_en: ''
outline: []
parent: field-algebraic-topology
parent_article: field-algebraic-topology
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 59185917b90088b0fcdcd2a3fa5ab798f45bedef4347551a815780b91015a0a6
source_character_count: 11999
content_path: cn/topology/section-field-algebraic-topology-2-homotopy-groups-5b70090.md
relations:
- target: field-algebraic-topology
  type: belongs_to
  label: 归属
  note: “同伦群”是“代数拓扑”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-homotopy-groups
  type: explains
  label: 解释
  note: 原文章节“同伦群”直接解释或展开知识节点“同伦群”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: result-fundamental-algebra
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同伦群”显式引用“代数基本定理（V.13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 409
  count: 1
  evidence_en:
  - to prove the fundamental theorem of algebra [V.13], which states that every nonconstant polynomial with complex coefficients
    has a complex root. (The
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同伦群”显式引用“Groups（I.3 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 408
  count: 1
  evidence_en:
  - operation turns the set of homotopy classes of loops into a group [I.3 §2.1]. It is this group that we call the fundamental
    group of X . It is denoted π 1 (X) .
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-topology-2-homotopy-groups-5b70090
definition_count: 12
theory_statement_count: 7
formula_count: 18
concept_marker_count: 10
expanded_reference_count: 2
formula_confidence:
  high: 16
  medium: 2
---

# 同伦群

> English: **Homotopy Groups**

## 概览

本节围绕“同伦群”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数拓扑”以及拓扑知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**拓扑**
- 原书位置：**IV.6 §2**
- 书中页码：**385**
- PDF 页码：**408**
- 作者：**Burt Totaro**
- 所属文章：**代数拓扑** / Algebraic Topology

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
- 局部结构如何拼成整体？

## 直接联系

- **归属** → **代数拓扑**：“同伦群”是“代数拓扑”之下的原文章节节点。
- **解释** → **同伦群**：原文章节“同伦群”直接解释或展开知识节点“同伦群”。
- **书内交叉引用** → **代数基本定理**：原书在“同伦群”中显式指向“代数基本定理”（聚合 1 次）。
- **书内交叉引用** → **群**：原书在“同伦群”中显式指向“群”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 同伦群：完整数学理论卡

> English: **Homotopy Groups**

## 来源与覆盖

- **原书位置:** IV.6 §2
- **数学分支:** topology
- **定义陈述:** 12
- **理论陈述:** 7
- **公式:** 18
- **概念标记:** 10
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.408-410; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If this is the case, we say that they are homotopic.

### D2. 基本群

- **英文术语:** fundamental group
- **证据位置:** PDF p.408-410; confidence `medium`

**中文结构化表述：** “基本群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It is this group that we call the fundamental group of X.

### D3. winding 数

- **英文术语:** winding number
- **证据位置:** PDF p.408-410; confidence `medium`

**中文结构化表述：** “winding 数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This integer is known as the winding number.

### D4. 数

- **英文术语:** number
- **证据位置:** PDF p.408-410; confidence `high`

**中文结构化表述：** “数”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> For any natural number n, this is defined to be the set of points in R n + 1 at distance 1 from the origin.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.408-410; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Thus, the 0-sphere S 0 consists of two points, the 1-sphere S 1 is the circle, and the 2-sphere S 2 is the usual sphere, like the surface of Earth.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.408-410; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> However, this does not mean that the topology of S 2 is trivial.

### D7. Definition 7

- **英文术语:** Definition 7
- **证据位置:** PDF p.408-410; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It just means that in order to detect its interesting properties IV.

### D8. follows

- **英文术语:** follows
- **证据位置:** PDF p.408-410; confidence `high`

**中文结构化表述：** “follows”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The “product” mapping A · B from S n to X is defined as follows.

### D9. Definition 9

- **英文术语:** Definition 9
- **证据位置:** PDF p.408-410; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> When n = 1, the equator consists of just two points and the result is a figure eight.

### D10. homotopy

- **英文术语:** homotopy
- **证据位置:** PDF p.408-410; confidence `medium`

**中文结构化表述：** “homotopy”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> As then, if such a homotopy exists, we say that f 0 and f 1 are homotopic.

### D11. homotopy equivalent

- **英文术语:** homotopy equivalent
- **证据位置:** PDF p.408-410; confidence `medium`

**中文结构化表述：** “homotopy equivalent”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (Notice that if we replaced the word “homotopic” with “equal,” we would obtain the definition of a homeomorphism.) When there is a homotopy equivalence from X to Y, we say that X and Y are homotopy equivalent, and also that X and Y have the same homotopy type.

### D12. homotopy equivalent

- **英文术语:** homotopy equivalent
- **证据位置:** PDF p.408-410; confidence `medium`

**中文结构化表述：** “homotopy equivalent”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Indeed, they are all homotopy equivalent to a point: such spaces are called contractible, and one thinks of them as the spaces that have no hole of any sort.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.408 · `high`

$$
\pi _{1}(X).
$$

- **原始转写:** `π1(X).`
- **英文上下文:** fundamental group of X. It is denoted π1(X).
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.408 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\mathbb{R}^{2}\{0}
```

- **原始转写:** `R2\{0}`
- **英文上下文:** other hand, the fundamental group of R2\{0}, the plane
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.408 · `high`

$$
f(0) = f(1)
$$

- **原始转写:** `f(0) = f(1)`
- **英文上下文:** f from [0, 1] to X such that f(0) = f(1). However,
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.408 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** f from [0, 1] to X such that f(0) = f(1). However,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.409 · `high`

$$
\pi _{n}(X)
$$

- **原始转写:** `πn(X)`
- **英文上下文:** elements of the nth homotopy group πn(X) are again
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.409 · `high`

$$
f(0) = f(1) = x
$$

- **原始转写:** `f(0) = f(1) = x`
- **英文上下文:** f(0) = f(1) = x. If we like we can turn the interval
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.409 · `high`

$$
\mathbb{R}^{n + 1}
$$

- **原始转写:** `Rn+1`
- **英文上下文:** number n, this is defined to be the set of points in Rn+1
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.410 · `high`

$$
f : X \to Y
$$

- **原始转写:** `f : X →Y`
- **英文上下文:** space X to a space Y is a continuous map f : X →Y
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.410 · `high`

$$
g : Y \to X
$$

- **原始转写:** `g : Y →X`
- **英文上下文:** such that there is another continuous map g : Y →X
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.410 · `high`

$$
g ◦f : X \to X
$$

- **原始转写:** `g ◦f : X →X`
- **英文上下文:** with the property that the composition g ◦f : X →X is
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.410 · `high`

$$
S^{1} \times [0, 1]
$$

- **原始转写:** `S1× [0, 1]`
- **英文上下文:** cylinder S1× R, the compact cylinder S1× [0, 1], and
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.410 · `high`

$$
S^{1} \times \mathbb{R}
$$

- **原始转写:** `S1× R`
- **英文上下文:** cylinder S1× R, the compact cylinder S1× [0, 1], and
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.410 · `high`

$$
f ◦g : Y \to Y
$$

- **原始转写:** `f ◦g : Y →Y`
- **英文上下文:** homotopic to the identity map on X, and f ◦g : Y →Y
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.410 · `high`

$$
u^{2} + v^{2}, u^{2} + v^{2}
$$

- **原始转写:** `u2+ v2,u2+ v2`
- **英文上下文:** √ is trivial. The two-dimensional torus S1×S1has funda- (Note that u2+v2is never zero because the origin is not
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.410 · `high`

$$
S^{1} \times S^{1}
$$

- **原始转写:** `S1×S1`
- **英文上下文:** is trivial. The two-dimensional torus S1×S1has funda-
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.410 · `high`

$$
u^{2}+v^{2}
$$

- **原始转写:** `u2+v2`
- **英文上下文:** (Note that u2+v2is never zero because the origin is not
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.410 · `high`

$$
\mathbb{Z}^{2} =\mathbb{Z}\times \mathbb{Z}
$$

- **原始转写:** `Z2= Z×Z`
- **英文上下文:** mental group Z2= Z×Z. Thus, a loop in the torus deter-
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.410 · `medium`

$$
ab \ne ba
$$

- **原始转写:** `ab ≠ba`
- **英文上下文:** is, we can have ab ≠ba for some elements a and b
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 定理 · PDF p.408-410 · `high`

**中文导读：** 这是“同伦群”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Such proofs do exist, but it is tricky to find them.) A classic application of the fundamental group is to prove the fundamental theorem of algebra [V.13], which states that every nonconstant polynomial with complex coefficients has a complex root.

### T2. 公式性陈述 · PDF p.408-410 · `medium`

**中文导读：** 这是“同伦群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To say this more formally, the identity map from the sphere to itself is not homotopic to a map from the sphere to just one point.

### T3. 公式性陈述 · PDF p.408-410 · `medium`

**中文导读：** 这是“同伦群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that all the higher homotopy groups of R m are also trivial, which is a precise formulation of the vague idea that R m has no holes.

### T4. 公式性陈述 · PDF p.408-410 · `medium`

**中文导读：** 这是“同伦群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Next, a homotopy equivalence from a space X to a space Y is a continuous map f : X → Y such that there is another continuous map g : Y → X with the property that the composition g ◦ f : X → X is homotopic to the identity map on X, and f ◦ g : Y → Y is homotopic to the identity map on Y.

### T5. 公式性陈述 · PDF p.408-410 · `medium`

**中文导读：** 这是“同伦群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Let g : Y → X be the map that takes (u, v) to v u √ √ u 2 + v 2,. u 2 + v 2 (Note that u 2 + v 2 is never zero because the origin is not contained in Y.) Then g ◦ f is easily seen to equal the identity on the unit circle, so it is certainly homotopic to the identity.

### T6. 公式性陈述 · PDF p.408-410 · `medium`

**中文导读：** 这是“同伦群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As for f ◦ g, it is given by the same formula as g itself.

### T7. 公式性陈述 · PDF p.408-410 · `medium`

**中文导读：** 这是“同伦群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is not hard to show that this map is homotopic to the identity on Y.


## 数学概念清单

- **基本群 — fundamental group** · PDF p.408
- **loops — loops** · PDF p.408
- **winding 数 — winding number** · PDF p.409
- **数 — number** · PDF p.410
- **homotopy — homotopy** · PDF p.410
- **等价性 — equivalence** · PDF p.410
- **contractible — contractible** · PDF p.410
- **homotopy equivalent — homotopy equivalent** · PDF p.410
- **homotopy type — homotopy type** · PDF p.410
- **follows — follows** · PDF p.408

## 展开的原书交叉引用

### R1. Groups (I.3 §2.1)

- **对应英文:** Groups
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **出现次数:** 1
- **证据 PDF 页:** 408
> 原文在 PDF 第 408 页显式引用“Groups（I.3 §2.1）”。

### R2. 代数基本定理 (V.13)

- **对应英文:** The Fundamental Theorem of Algebra
- **图谱节点:** `result-fundamental-algebra`
- **出现次数:** 1
- **证据 PDF 页:** 409
> 原文在 PDF 第 409 页显式引用“代数基本定理（V.13）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
