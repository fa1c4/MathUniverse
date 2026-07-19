---
id: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
lang: cn
name: 黎曼度量
name_other: Riemannian Metrics
name_cn: 黎曼度量
name_en: Riemannian Metrics
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“黎曼度量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。
summary_cn: 本节围绕“黎曼度量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Riemannian Metrics.” It is indexed as part of Geometry and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- metric
- 流形
- open
- 曲率
- unit disk
- geodesic
- define
- 黎曼 metric
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: I.3 §6.10
book_page: 46
book_page_end: 47
pdf_page: 69
pdf_page_end: 70
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#38bdf8'
keywords:
- 黎曼度量
- Riemannian Metrics
- I.3 §6.10
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- metric
- 流形
- open
- 曲率
- unit disk
- geodesic
- define
- 黎曼 metric
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c4716dc8fd3e206dd101ae1717c5b6bdc271e0518eebdb29ba04bdc9984b05ea
source_character_count: 9328
content_path: cn/geometry/section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-what-is-geometry-66d1c14
  type: belongs_to
  label: 归属
  note: “黎曼度量”是“什么是几何？”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-metric-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“黎曼度量”显式引用“度量空间（III.56）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 69
  count: 1
  evidence_en:
  - tion of distance (the precise definition can be found in [III.56]). A Riemannian metric is a way of determining infinitesimal
    distances. These infinitesimal distances
- target: concept-ricci-flow
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“黎曼度量”显式引用“里奇流（III.78）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 70
  count: 1
  evidence_en:
  - tant concept of curvature , which is discussed in ricci flow [III.78]. Another important definition is that of a geodesic
    , which is the analogue for Riemannian geom-
- target: concept-variational-methods
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“黎曼度量”显式引用“变分方法（III.94）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 70
  count: 1
  evidence_en:
  - is in variational methods [III.94].) However, since we could have just used this formula to begin with, this
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
definition_count: 6
theory_statement_count: 3
formula_count: 27
concept_marker_count: 8
expanded_reference_count: 3
formula_confidence:
  high: 23
  medium: 2
  low: 2
---

# 黎曼度量

> English: **Riemannian Metrics**

## 概览

本节围绕“黎曼度量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**I.3 §6.10**
- 书中页码：**46**
- PDF 页码：**69**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **什么是几何？**：“黎曼度量”是“什么是几何？”之下的原文章节节点。
- **书内交叉引用** → **度量空间**：原书在“黎曼度量”中显式指向“度量空间”（聚合 1 次）。
- **书内交叉引用** → **里奇流**：原书在“黎曼度量”中显式指向“里奇流”（聚合 1 次）。
- **书内交叉引用** → **变分方法**：原书在“黎曼度量”中显式指向“变分方法”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Riemannian Metrics：完整数学理论卡

> English: **Riemannian Metrics**

## 来源与覆盖

- **原书位置:** I.3 §6.10
- **数学分支:** geometry
- **定义陈述:** 6
- **理论陈述:** 3
- **公式:** 27
- **概念标记:** 8
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. 流形

- **英文术语:** manifold
- **证据位置:** PDF p.69-70; confidence `high`

**中文结构化表述：** “流形”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This segment does not lie in the sphere itself, so to use it as a means of defining length does not sit at all well with the idea of a manifold as an intrinsically defined object.

### D2. metric

- **英文术语:** metric
- **证据位置:** PDF p.69-70; confidence `medium`

**中文结构化表述：** “metric”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> A little less roughly, a metric means a sensible notion of distance (the precise definition can be found in [III.56]).

### D3. 黎曼 metric

- **英文术语:** Riemannian metric
- **证据位置:** PDF p.69-70; confidence `high`

**中文结构化表述：** “黎曼 metric”采用英文陈述中给出的记号。

**原文严谨表述：**

> We have just defined a Riemannian metric, which is usually denoted by d x 2 + d y 2.

### D4. define

- **英文术语:** define
- **证据位置:** PDF p.69-70; confidence `medium`

**中文结构化表述：** “define”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This is how we define the square of the distance between (x, y) and (x + d x, y + d y).

### D5. 黎曼 metric

- **英文术语:** Riemannian metric
- **证据位置:** PDF p.69-70; confidence `high`

**中文结构化表述：** “黎曼 metric”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Equivalently, the length of a path (x(t), y(t)) with respect to this Riemannian metric is defined as x ′ (t) 2 + y ′ (t) 2 1 - x(t) 2 - y(t) 2 d t.

### D6. 黎曼 metric

- **英文术语:** Riemannian metric
- **证据位置:** PDF p.69-70; confidence `medium`

**中文结构化表述：** “黎曼 metric”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> A Riemannian metric on a manifold is a way of choosing compatible Riemannian metrics on the charts, where “compatible” means that wherever two charts overlap the distances should be the same.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.69 · `high`

$$
x^{2}+y^{2} +z^{2} = 1
$$

- **原始转写:** `x2+y2+z2= 1`
- **英文上下文:** the set of all points (x, y, z) such that x2+y2+z2= 1
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.69 · `medium`

$$
(1, 0, 0) \text{and} (0, 1, 0)
$$

- **原始转写:** `(1, 0, 0) and (0, 1, 0)`
- **英文上下文:** √ 2. However, do we really want to measure the length of the line segment PQ? This segment does not lie in the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.69 · `high`

$$
(x +\delta x, y +\delta y)
$$

- **原始转写:** `(x +δx, y +δy)`
- **英文上下文:** belongs to a path and (x +δx, y +δy) is another point
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.69 · `high`

$$
\delta x^{2} + \delta y^{2}
$$

- **原始转写:** `δx2+ δy2`
- **英文上下文:** on the path, very close to (x, y). Then the distance \int between the two points is length of a sufficiently smooth path, one can choose a
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.69 · `high`

$$
x(t + \delta t)
$$

- **原始转写:** `x(t + δt)`
- **英文上下文:** when t = 1. If δt is very small, then x(t + δt) is
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.69 · `high`

$$
x(t)+x^{\\text{prime}}(t)\delta t \text{and} y(t +\delta t)
$$

- **原始转写:** `x(t)+x′(t)δt and y(t +δt)`
- **英文上下文:** point (x(t), y(t)) that starts when t = 0 and ends when t = 1. If δt is very small, then x(t + δt) is mately y(t)+y′(t)δt. Therefore, the distance between (x(t), y(t)) and (x(t + δt), y(t + δt)) is approxi-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.69 · `high`

$$
y(t)+y^{\\text{prime}}(t)\delta t
$$

- **原始转写:** `y(t)+y′(t)δt`
- **英文上下文:** mately y(t)+y′(t)δt. Therefore, the distance between
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.69 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x(t), y(t))x and_{′}(t)_{2} (x(t+ y_{′} +(t) \delta t), y(t_{2} + \delta t)) is approxi-
```

- **原始转写:** `(x(t), y(t))x and′(t)2 (x(t+ y′ +(t) δt), y(t2 + δt)) is approxi-`
- **英文上下文:** approximately x(t)+x′(t)δt and y(t +δt) is approximately y(t)+y′(t)δt. Therefore, the distance between mately δt rem. Therefore, letting δt go to zero and integrating
- **转写说明:** expression appears truncated

### F9. mathematical-expression · PDF p.69 · `high`

$$
x^{\\text{prime}}(t)^{2} + y^{\\text{prime}}(t)^{2}dt
$$

- **原始转写:** `x′(t)2+ y′(t)2dt`
- **英文上下文:** the formula
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.70 · `high`

$$
x^{\\text{prime}}(t) \text{and} y^{\\text{prime}}(t) as dx/dt \text{and} dy/dt
$$

- **原始转写:** `x′(t) and y′(t) as dx/dt and dy/dt`
- **英文上下文:** to specify the squared distance between the points for the length of the path. Notice that if we write (x1,..., xn) and (x1 + dx1,..., xn + dxn). The num- \int
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.70 · `high`

$$
(x_{1},..., x_{n}) \text{and} (x_{1} + dx_{1},..., x_{n} + dx_{n})
$$

- **原始转写:** `(x1,..., xn) and (x1 + dx1,..., xn + dxn)`
- **英文上下文:** for the length of the path. Notice that if we write x′(t) and y′(t) as dx/dt and dy/dt, then we can \int
- **转写说明:** clean mathematical typography

### F12. matrix · PDF p.70 · `high`

$$
x^{2} + dy^{2}
$$

- **原始转写:** `x2+ dy2`
- **英文上下文:** \int x′(t)2+ y′(t)2dt as bers Fij(x1,..., xn) form an n×n matrix that depends rewrite
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.70 · `medium`

$$
n\times n
$$

- **原始转写:** `n×n`
- **英文上下文:** x′(t)2+ y′(t)2dt as dx2+ dy2, which is rewrite \int
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.70 · `high`

$$
F_{ij} (x_{1},..., x_{n})
$$

- **原始转写:** `Fij(x1,..., xn)`
- **英文上下文:** x′(t)2+ y′(t)2dt as dx2+ dy2, which is rewrite \int
- **转写说明:** clean mathematical typography

### F15. matrix · PDF p.70 · `high`

$$
(x_{1},..., x_{n})
$$

- **原始转写:** `(x1,..., xn)`
- **英文上下文:** on the point (x1,..., xn). This matrix is required to be
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.70 · `high`

$$
F_{ji} (x_{1},..., x_{n})
$$

- **原始转写:** `Fji(x1,..., xn)`
- **英文上下文:** should always equal Fji(x1,..., xn), and the expression
- **转写说明:** clean mathematical typography

### F17. definition · PDF p.70 · `high`

$$
(x_{1},..., x_{n}).
$$

- **原始转写:** `(x1,..., xn).`
- **英文上下文:** positive. It should also depend smoothly on the point between the point (x, y) and the infinitesimally close point (x + dx, y + dy). Finally, now that we know how to define many differ-
- **转写说明:** clean mathematical typography

### F18. definition · PDF p.70 · `high`

$$
(x + dx, y + dy).
$$

- **原始转写:** `(x + dx, y + dy).`
- **英文上下文:** between the point (x, y) and the infinitesimally close (x1,..., xn). Finally, now that we know how to define many differ- If we want to, we can now prove that the shortest path
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.70 · `high`

$$
(x_{0}, y_{0})
$$

- **原始转写:** `(x0, y0)`
- **英文上下文:** between two points (x0, y0) and (x1, y1) is a straight
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.70 · `high`

$$
(x_{1}, y_{1})
$$

- **原始转写:** `(x1, y1)`
- **英文上下文:** between two points (x0, y0) and (x1, y1) is a straight
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.70 · `high`

$$
(x_{1} -x_{0})^{2} + (y_{1} -y_{0})^{2}
$$

- **原始转写:** `(x1 -x0)2+ (y1 -y0)2`
- **英文上下文:** (x1 -x0)2+ (y1 -y0)2. (A proof can be found
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.70 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y^{2})/(1-x^{2}-y^{2})
```

- **原始转写:** `y2)/(1-x2-y2)`
- **英文上下文:** given by the expression (dx2+dy2)/(1-x2-y2). This
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F23. mathematical-expression · PDF p.70 · `high`

$$
1x -^{\\text{prime}}(t)x(t)^{2}+_{2} y-^{\\text{prime}}y(t)(t)_{2}^{2} dt.
$$

- **原始转写:** `1x -′(t)x(t)2+2 y-′y(t)(t)22 dt.`
- **英文上下文:** the great circles. on any given manifold there is a multitude of possible Riemannian metrics. A major theme in Riemannian
- **转写说明:** clean mathematical typography

### F24. definition · PDF p.70 · `high`

$$
E(x, y) dx^{2} + 2F(x, y) dx dy + G(x, y) dy^{2}
$$

- **原始转写:** `E(x, y) dx2+ 2F(x, y) dx dy + G(x, y) dy2`
- **英文上下文:** the plane is an expression of the form For example, on the sphere, if we take the obvious definition of the length of a path, then the resulting metric is particularly symmetric, and this is a highly desirable
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.70 · `high`

$$
E(x, y) \text{and} G(x, y) to be 1/(1 -x^{2} -y^{2}) \text{and} F(x, y)
$$

- **原始转写:** `E(x, y) and G(x, y) to be 1/(1 -x2-y2) and F(x, y)`
- **英文上下文:** hence lengths of paths. (In the disk model we took the curvature of the sphere is the same everywhere. More generally, one searches for extra conditions to to be 0.) It is important for these distances to be
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.70 · `high`

$$
E(x, y)G(x, y) -F(x, y)^{2}
$$

- **原始转写:** `E(x, y)G(x, y) -F(x, y)2`
- **英文上下文:** positive, which will turn out to be the case provided tions should be strong enough that there is just one Riemannian metric that satisfies them, or at least that also needs the functions E, F, and G to satisfy certain
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.70 · `high`

$$
F_{i,j = 1 ij} (x_{1},..., x_{n}) dx_{i} dx_{j}.
$$

- **原始转写:** `i,j=1Fij(x1,..., xn) dxi dxj.`
- **英文上下文:** \sum The previous article introduced many concepts that The General Goals of Mathematical Research
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.69-70 · `high`

**中文导读：** 这是“Riemannian Metrics”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One can therefore use the Pythagorean theorem to calculate the distance between them.

### T2. 公式性陈述 · PDF p.69-70 · `medium`

**中文导读：** 这是“Riemannian Metrics”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Therefore, letting δt go to zero and integrating all the infinitesimal distances along the path, we obtain the formula x ′ (t) 2 + y ′ (t) 2 d t I.4.

### T3. 公式性陈述 · PDF p.69-70 · `medium`

**中文导读：** 这是“Riemannian Metrics”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (A proof can be found is in variational methods [III.94].) However, since we could have just used this formula to begin with, this example does not really illustrate what is distinctive about Riemannian metrics.


## 数学概念清单

- **metric — metric** · PDF p.69
- **流形 — manifold** · PDF p.70
- **open — open** · PDF p.70
- **曲率 — curvature** · PDF p.70
- **unit disk — unit disk** · PDF p.70
- **geodesic — geodesic** · PDF p.70
- **define — define** · PDF p.70
- **黎曼 metric — Riemannian metric** · PDF p.70

## 展开的原书交叉引用

### R1. 度量空间 (III.56)

- **对应英文:** Metric Spaces
- **图谱节点:** `concept-metric-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 69
> 原文在 PDF 第 69 页显式引用“度量空间（III.56）”。

### R2. 里奇流 (III.78)

- **对应英文:** Ricci Flow
- **图谱节点:** `concept-ricci-flow`
- **出现次数:** 1
- **证据 PDF 页:** 70
> 原文在 PDF 第 70 页显式引用“里奇流（III.78）”。

### R3. 变分方法 (III.94)

- **对应英文:** Variational Methods
- **图谱节点:** `concept-variational-methods`
- **出现次数:** 1
- **证据 PDF 页:** 70
> 原文在 PDF 第 70 页显式引用“变分方法（III.94）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
