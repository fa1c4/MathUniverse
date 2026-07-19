---
id: concept-ricci-flow
lang: cn
name: 里奇流
name_other: Ricci Flow
name_cn: 里奇流
name_en: Ricci Flow
kind: concept
kind_label: 数学概念
branch: geometry
branch_name: 几何
summary: 按里奇曲率演化度量的几何偏微分方程，可逐步平滑并分析流形。
summary_cn: 按里奇曲率演化度量的几何偏微分方程，可逐步平滑并分析流形。
summary_en: Ricci Flow is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Terence Tao
- intrinsic
- coordinate-independent
- 黎曼 surface
- 黎曼 metric
- the
- 黎曼 surface 具有 be very close的几何
- Euclidean plane 在小 length的几何
- scales
- disk
- radius
- centered 在
- scalar 曲率
- positive scalar 曲率
- negative scalar 曲率
- vanishing
- Gauss 曲率
- Ricci cur
- vature
- 里奇流
- stretching
- contracting
- hyperbolic 空间
- conformal
- geometrization 猜想
- 奇点
- simply connected
- neck
- pinch
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
section: III.78
book_page: 279
book_page_end: 282
pdf_page: 302
pdf_page_end: 305
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#38bdf8'
keywords:
- 里奇流
- Ricci Flow
- III.78
- 几何
- Geometry
- Terence Tao
- intrinsic
- coordinate-independent
- 黎曼 surface
- 黎曼 metric
- the
- 黎曼 surface 具有 be very close的几何
- Euclidean plane 在小 length的几何
- scales
- disk
- radius
- centered 在
- scalar 曲率
- positive scalar 曲率
- negative scalar 曲率
- vanishing
- Gauss 曲率
- Ricci cur
- vature
- stretching
- contracting
- hyperbolic 空间
- conformal
- geometrization 猜想
- 奇点
- simply connected
- neck
- pinch
source_synopsis_en: Ricci Flow is presented as a central concept associated with Geometry. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 0eeffed313191c1fc2cc9b3a04bd5f44d2ee1a0e9192aeb83cfc09136e888124
source_character_count: null
content_path: cn/geometry/concept-ricci-flow.md
relations:
- target: branch-geometry
  type: belongs_to
  label: 归属
  note: 里奇流在本图中主要归入几何。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: result-poincare
  type: used_in_proof
  label: 用于证明
  note: 里奇流是庞加莱猜想证明的核心工具。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-field-differential-topology-2-3-dimension-2-ecb69d5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“里奇流”显式引用“Dimension 2（IV.7 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 304
  count: 1
  evidence_en:
  - that it is possible to perform “surgeries” (see differential topology [IV.7 §§2.3, 2.4]) on the singularities that develop
    this way, so that the manifold becomes
- target: result-poincare
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“里奇流”显式引用“庞加莱猜想（V.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 304
  count: 1
  evidence_en:
  - 'theorem proved by Perelman, is the poincaré conjecture [V.25]: any compact three-dimensional manifold that is simply
    connected (meaning that any closed'
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“里奇流”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 302
  count: 1
  evidence_en:
  - Ricci flow is a technique that allows one to take an arbitrary riemannian manifold [I.3 §6.10] and smooth out the geometry
    of that manifold to make it look more
- target: result-uniformization
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“里奇流”显式引用“一致化定理（V.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 304
  count: 1
  evidence_en:
  - curvature metric can always be found is known as the uniformization theorem [V.34] and is of fundamental importance in
    the theory of surfaces. In higher
math_content_version: 0.5.0
source_catalog_id: concept-ricci-flow
definition_count: 9
theory_statement_count: 6
formula_count: 12
concept_marker_count: 29
expanded_reference_count: 4
formula_confidence:
  medium: 4
  high: 8
---

# 里奇流

> English: **Ricci Flow**

## 概览

按里奇曲率演化度量的几何偏微分方程，可逐步平滑并分析流形。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**几何**
- 原书位置：**III.78**
- 书中页码：**279**
- PDF 页码：**302**
- 作者：**Terence Tao**

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？

## 直接联系

- **归属** → **几何**：里奇流在本图中主要归入几何。
- **用于证明** → **庞加莱猜想**：里奇流是庞加莱猜想证明的核心工具。
- **书内交叉引用** → **二维**：原书在“里奇流”中显式指向“二维”（聚合 1 次）。
- **书内交叉引用** → **庞加莱猜想**：原书在“里奇流”中显式指向“庞加莱猜想”（聚合 1 次）。
- **书内交叉引用** → **黎曼度量**：原书在“里奇流”中显式指向“黎曼度量”（聚合 1 次）。
- **书内交叉引用** → **一致化定理**：原书在“里奇流”中显式指向“一致化定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 里奇流：完整数学理论卡

> English: **Ricci Flow**

## 来源与覆盖

- **原书位置:** III.78
- **数学分支:** geometry
- **定义陈述:** 9
- **理论陈述:** 6
- **公式:** 12
- **概念标记:** 29
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. coordinate-independent

- **英文术语:** coordinate-independent
- **证据位置:** PDF p.302-305; confidence `medium`

**中文结构化表述：** “coordinate-independent”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If a fact regarding a surface does not depend on which atlas one uses, we say that it is intrinsic or coordinate-independent.

### D2. the

- **英文术语:** the
- **证据位置:** PDF p.302-305; confidence `medium`

**中文结构化表述：** “the”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To give an example of what the above statement means, take any point x in the surface M, and pick any positive radius r.

### D3. positive scalar 曲率

- **英文术语:** positive scalar curvature
- **证据位置:** PDF p.302-305; confidence `medium`

**中文结构化表述：** “positive scalar 曲率”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In some cases, such as on the sphere, the area | B(x, r) | of a small disk B(x, r) is actually a little bit smaller than πr 2; when this is the case, we say that the surface has positive scalar curvature at x.

### D4. negative scalar 曲率

- **英文术语:** negative scalar curvature
- **证据位置:** PDF p.302-305; confidence `medium`

**中文结构化表述：** “negative scalar 曲率”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In some other cases, such as on a saddle, the area | B(x, r) | of a small disk B(x, r) is a bit larger than πr 2; then we say that the surface has negative scalar curvature at x.

### D5. vature

- **英文术语:** vature
- **证据位置:** PDF p.302-305; confidence `medium`

**中文结构化表述：** “vature”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In these cases we say that the surface has positive (respectively, negative) Ricci curvature at x in the direction v.

### D6. contracting

- **英文术语:** contracting
- **证据位置:** PDF p.302-305; confidence `medium`

**中文结构化表述：** “contracting”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> For instance, in three dimensions it is possible for a point x to have positive Ricci curvature in one direction but negative Ricci curvature in another; intuitively, this means that narrow sectors in the former direction “curve inward,” whereas narrow sectors in the latter direction “curve outward.” Now we can describe Ricci flow informally as the process of stretching the metric g in directions of negative Ricci curvature, and contracting the metric in directions of positive Ricci curvature.

### D7. 里奇流

- **英文术语:** Ricci flow
- **证据位置:** PDF p.302-305; confidence `medium`

**中文结构化表述：** “里奇流”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> By changing the notion of distance, one also affects the notions of angle and volume (though it turns out that Ricci flow in two dimensions is conformal, which means that the notion of angle remains unaffected by the flow; this fact is closely related to the previously mentioned fact that in two dimensions the Ricci curvature is the same in all directions).

### D8. 里奇流

- **英文术语:** Ricci flow
- **证据位置:** PDF p.302-305; confidence `medium`

**中文结构化表述：** “里奇流”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Ricci flow can be described succinctly and precisely by the equation d d t g = - 2 Ric, although we will not define here exactly what it means to differentiate the metric g with respect to the time variable t, or what it means for that derivative to equal the Ricci curvature multiplied by - 2.

### D9. hyperbolic 空间

- **英文术语:** hyperbolic space
- **证据位置:** PDF p.302-305; confidence `medium`

**中文结构化表述：** “hyperbolic 空间”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For instance, in two dimensions the Ricci flow always ends up endowing the manifold with a metric of constant curvature, which could be positive (as in the sphere), zero (as in the cylinder), or negative (as in hyperbolic space); the fact that such a constantcurvature metric can always be found is known as the uniformization theorem [V.34] and is of fundamental importance in the theory of surfaces.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.303 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|B(x, r)|
```

- **原始转写:** `|B(x, r)|`
- **英文上下文:** In some cases, such as on the sphere, the area |B(x, r)|
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. definition · PDF p.303 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
R(x) = \pi r^{2} -|B(x, r)|
```

- **原始转写:** `R(x) =πr2-|B(x, r)|`
- **英文上下文:** ture R(x) at any given point x can be defined more precisely by the formula. πr4/24
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.303 · `high`

$$
r\to 0 \pi r^{4}/24
$$

- **原始转写:** `r→0πr4/24`
- **英文上下文:** R(x) = lim. (For surfaces in an external space, this intrinsic concept of scalar curvature is almost identical to the extrinsic
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.303 · `medium`

$$
B(x, r)
$$

- **原始转写:** `B(x, r)`
- **英文上下文:** One can refine this notion to that of Ricci curvature Ric(x)(v, v). Consider now an angular sector lar aperture θ (measured in radians) about some direction v (a unit vector) emanating from x. This sector is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.303 · `medium`

$$
A(x, r, \theta, v)
$$

- **原始转写:** `A(x, r, θ, v)`
- **英文上下文:** One can refine this notion to that of Ricci curvature Ric(x)(v, v). Consider now an angular sector lar aperture θ (measured in radians) about some direction v (a unit vector) emanating from x. This sector is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.303 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|A(x, r, \theta , v)|
```

- **原始转写:** `|A(x, r, θ, v)|`
- **英文上下文:** In Euclidean space, the area |A(x, r, θ, v)| of this sec-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. mathematical-expression · PDF p.303 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\theta r_{2} 2 -|A(x, r, \theta , v)|
```

- **原始转写:** `2θr 2 -|A(x, r, θ, v)|`
- **英文上下文:** tive (respectively, negative) Ricci curvature at x in the direction v. More precisely, we have. Ric(x)(v, v) = lim
- **转写说明:** clean mathematical typography

### F8. limit · PDF p.303 · `high`

$$
(x)(v, v) = \lim_{r \to 0}
$$

- **原始转写:** `(x)(v, v) = limr→0`
- **英文上下文:** 2θr 2 -|A(x, r, θ, v)|. θr4/24 θ→0
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.303 · `high`

$$
\theta _{\to} 0 \theta r^{4}/24
$$

- **原始转写:** `θ→0θr4/24`
- **英文上下文:** Ric(x)(v, v) = lim r→0lim Now it turns out that for surfaces, this more complicated notion of curvature is in fact equal to half
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.303 · `high`

$$
(x)(v, v) =^{1}
$$

- **原始转写:** `(x)(v, v) =1`
- **英文上下文:** the scalar curvature: Ric(x)(v, v) =1
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.303 · `high`

$$
R(x)_{2}
$$

- **原始转写:** `2R(x)`
- **英文上下文:** plicated notion of curvature is in fact equal to half the scalar curvature: Ric(x)(v, v) =1 ular, the direction v plays no role in Ricci curvature in two dimensions. However, it is possible to extend
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.304 · `high`

$$
t g = -2 Ric,
$$

- **原始转写:** `t g = -2 Ric,`
- **英文上下文:** smooth again and one can restart the Ricci flow prod cess. (The surgery may, however, change the topology of the manifold: for instance, it can convert a connected
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.302-305 · `medium`

**中文导读：** 这是“里奇流”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The scalar curvature R(x) at any given point x can be defined more precisely by the formula πr 2 -| B(x, r) | R(x) = lim. πr 4 / 24 r → 0 (For surfaces in an external space, this intrinsic concept of scalar curvature is almost identical to the extrinsic concept of Gauss curvature, which we will not discuss here.) One can refine this notion to that of Ricci curvature Ric (x)(v, v).

### T2. 理论陈述 · PDF p.302-305 · `medium`

**中文导读：** 这是“里奇流”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In principle, one could perform Ricci flow on a manifold for as long a period of time as one wished.

### T3. 定理 · PDF p.302-305 · `high`

**中文导读：** 这是“里奇流”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, in two dimensions the Ricci flow always ends up endowing the manifold with a metric of constant curvature, which could be positive (as in the sphere), zero (as in the cylinder), or negative (as in hyperbolic space); the fact that such a constantcurvature metric can always be found is known as the uniformization theorem [V.34] and is of fundamental importance in the theory of surfaces.

### T4. 猜想 · PDF p.302-305 · `high`

**中文导读：** 这是“里奇流”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The surgery may, however, change the topology of the manifold: for instance, it can convert a connected manifold into two disconnected pieces.) In three dimensions it has recently been shown by Perelman that Ricci flow, when augmented by surgery to remove the singularities, does indeed convert an arbitrary manifold (obeying some mild assumptions) into a finite union of some very symmetric and explicitly describable pieces; the precise statement of this conclusion was known as the geometrization conjecture of Thurston.

### T5. 猜想 · PDF p.302-305 · `high`

**中文导读：** 这是“里奇流”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One consequence of this conjecture, which is now a rigorous theorem proved by Perelman, is the poincaré conjecture [V.25]: any compact three-dimensional manifold that is simply connected (meaning that any closed loop on the manifold can be contracted smoothly to a point without ever leaving the manifold) can in fact be smoothly deformed into a 3-sphere (which is to four-dimensional Euclidean space as the usual twodimensional sphere is to three-dimensional Euclidean space).

### T6. 猜想 · PDF p.302-305 · `high`

**中文导读：** 这是“里奇流”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof of Poincaré’s conjecture is one of the most impressive recent achievements of modern mathematics.


## 数学概念清单

- **Terence Tao — Terence Tao** · PDF p.302
- **intrinsic — intrinsic** · PDF p.303
- **coordinate-independent — coordinate-independent** · PDF p.303
- **黎曼 surface — Riemannian surface** · PDF p.303
- **黎曼 metric — Riemannian metric** · PDF p.303
- **the — the** · PDF p.303
- **黎曼 surface 具有 be very close的几何 — geometry of a Riemannian surface has to be very close** · PDF p.303
- **Euclidean plane 在小 length的几何 — to the geometry of the Euclidean plane at small length** · PDF p.303
- **scales — scales** · PDF p.303
- **disk — disk** · PDF p.303
- **radius — of radius** · PDF p.303
- **centered 在 — centered at** · PDF p.303
- **scalar 曲率 — scalar curvature** · PDF p.303
- **positive scalar 曲率 — positive scalar curvature** · PDF p.303
- **negative scalar 曲率 — negative scalar curvature** · PDF p.303
- **vanishing — vanishing** · PDF p.303
- **Gauss 曲率 — Gauss curvature** · PDF p.303
- **Ricci cur — Ricci cur-** · PDF p.303
- **vature — vature** · PDF p.303
- **里奇流 — Ricci flow** · PDF p.304
- **stretching — stretching** · PDF p.304
- **contracting — contracting** · PDF p.304
- **hyperbolic 空间 — hyperbolic space** · PDF p.304
- **conformal — conformal** · PDF p.304
- **geometrization 猜想 — geometrization conjecture** · PDF p.304
- **奇点 — singularities** · PDF p.304
- **simply connected — simply connected** · PDF p.304
- **neck — neck** · PDF p.304
- **pinch — pinch** · PDF p.304

## 展开的原书交叉引用

### R1. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 302
> 原文在 PDF 第 302 页显式引用“Riemannian Metrics（I.3 §6.10）”。

### R2. Dimension 2 (IV.7 §2.3)

- **对应英文:** Dimension 2
- **图谱节点:** `section-field-differential-topology-2-3-dimension-2-ecb69d5`
- **出现次数:** 1
- **证据 PDF 页:** 304
> 原文在 PDF 第 304 页显式引用“Dimension 2（IV.7 §2.3）”。

### R3. 庞加莱猜想 (V.25)

- **对应英文:** The Poincaré Conjecture
- **图谱节点:** `result-poincare`
- **出现次数:** 1
- **证据 PDF 页:** 304
> 原文在 PDF 第 304 页显式引用“庞加莱猜想（V.25）”。

### R4. 一致化定理 (V.34)

- **对应英文:** The Uniformization Theorem
- **图谱节点:** `result-uniformization`
- **出现次数:** 1
- **证据 PDF 页:** 304
> 原文在 PDF 第 304 页显式引用“一致化定理（V.34）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
