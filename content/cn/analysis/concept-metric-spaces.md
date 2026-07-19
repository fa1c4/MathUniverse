---
id: concept-metric-spaces
lang: cn
name: 度量空间
name_other: Metric Spaces
name_cn: 度量空间
name_en: Metric Spaces
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 带距离函数的集合，为收敛、连续和几何提供统一框架。
summary_cn: 带距离函数的集合，为收敛、连续和几何提供统一框架。
summary_en: Metric Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- symmetric
- triangle inequality
- metric
- 空间
- Euclidean distance
- Euclidean 空间
- Hamming distance
- geodesic
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.56
book_page: 247
book_page_end: 248
pdf_page: 270
pdf_page_end: 271
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 度量空间
- Metric Spaces
- III.56
- 分析
- Analysis
- symmetric
- triangle inequality
- metric
- 空间
- Euclidean distance
- Euclidean 空间
- Hamming distance
- geodesic
source_synopsis_en: Metric Spaces is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 4d1545f498bfdb435fb5b28a2bf3074de7962ce4a564559305ba13f769ae870b
source_character_count: null
content_path: cn/analysis/concept-metric-spaces.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 度量空间在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-compactness
  type: supports
  label: 提供基础
  note: 紧致性是度量与拓扑空间中控制无限过程的核心性质。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“度量空间”显式引用“双曲几何（I.3 §6.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 271
  count: 1
  evidence_en:
  - In particular, the discovery of the hyperbolic metric [I.3 §§6.6, 6.10] in the early nineteenth century demonstrated that
    the parallel postulate
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“度量空间”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 271
  count: 1
  evidence_en:
  - for thousands of years. See riemannian metrics [I.3 §6.10]. III.57
math_content_version: 0.5.0
source_catalog_id: concept-metric-spaces
definition_count: 6
theory_statement_count: 6
formula_count: 10
concept_marker_count: 8
expanded_reference_count: 2
formula_confidence:
  high: 10
---

# 度量空间

> English: **Metric Spaces**

## 概览

带距离函数的集合，为收敛、连续和几何提供统一框架。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.56**
- 书中页码：**247**
- PDF 页码：**270**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：度量空间在本图中主要归入分析。
- **提供基础** → **紧致性与紧化**：紧致性是度量与拓扑空间中控制无限过程的核心性质。
- **书内交叉引用** → **双曲几何**：原书在“度量空间”中显式指向“双曲几何”（聚合 1 次）。
- **书内交叉引用** → **黎曼度量**：原书在“度量空间”中显式指向“黎曼度量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 度量空间：完整数学理论卡

> English: **Metric Spaces**

## 来源与覆盖

- **原书位置:** III.56
- **数学分支:** analysis
- **定义陈述:** 6
- **理论陈述:** 6
- **公式:** 10
- **概念标记:** 8
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.270-271; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> There are many contexts in mathematics, especially in analysis, where one would like to say that two mathematical objects are close, and understand precisely what that means.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.270-271; confidence `medium`

**中文结构化表述：** 的充要条件为：x = y 。

**原文严谨表述：**

> (P1) d(x, y) ⩾ 0 with equality if and only if x = y.

### D3. triangle inequality

- **英文术语:** triangle inequality
- **证据位置:** PDF p.270-271; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“triangle inequality”： you imagine x, y, and z as the vertices of a triangle, it says that the length of any side never exceeds the sum of the lengths of the other two sides。

**原文严谨表述：**

> The third is called the triangle inequality : if you imagine x, y, and z as the vertices of a triangle, it says that the length of any side never exceeds the sum of the lengths of the other two sides.

### D4. metric

- **英文术语:** metric
- **证据位置:** PDF p.270-271; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“metric”： it has properties (P1)-(P3) above。

**原文严谨表述：**

> A function d defined on pairs of points (x, y) from a set X is called a metric if it has properties (P1)-(P3) above.

### D5. Euclidean distance

- **英文术语:** Euclidean distance
- **证据位置:** PDF p.270-271; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Euclidean distance”；严格条件见英文陈述。

**原文严谨表述：**

> This metric is called the Euclidean distance and the resulting metric space is called Euclidean space.

### D6. Hamming distance

- **英文术语:** Hamming distance
- **证据位置:** PDF p.270-271; confidence `high`

**中文结构化表述：** “Hamming distance”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The Hamming distance between two such strings is defined to be the number of places where the strings are different.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.271 · `high`

$$
(x_{1}, x_{2})
$$

- **原始转写:** `(x1, x2)`
- **英文上下文:** points (x1, x2) and (y1, y2) in a plane, then the task
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.271 · `high`

$$
(y_{1}, y_{2})
$$

- **原始转写:** `(y1, y2)`
- **英文上下文:** points (x1, x2) and (y1, y2) in a plane, then the task
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.271 · `high`

$$
(y_{1} -x_{1})^{2} + (y_{2} -x_{2})^{2},
$$

- **原始转写:** `(y1 -x1)2+ (y2 -x2)2,`
- **英文上下文:** is straightforward: the distance between them is by the Pythagorean theorem, and it makes sense to say that the points are close if this distance is small.
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.271 · `high`

$$
(x_{1},..., x_{n}) \text{and} (y_{1},..., y_{n})
$$

- **原始转写:** `(x1,..., xn) and (y1,..., yn)`
- **英文上下文:** that the points are close if this distance is small. Now suppose that we have two points in n-dimenple matter to generalize the formula just given when n = 2 and define the distance between them to be
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.271 · `high`

$$
(y_{1} -x_{1})^{2} + (y_{2} -x_{2})^{2} + \cdot \cdot \cdot + (y_{n} -x_{n})^{2}.
$$

- **原始转写:** `(y1 -x1)2+ (y2 -x2)2+ · · · + (yn -xn)2.`
- **英文上下文:** n = 2 and define the distance between them to be Of course, the fact that the formula can be easily generalized is not in itself a guarantee that the resulting
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.271 · `high`

$$
x = y.
$$

- **原始转写:** `x = y.`
- **英文上下文:** (P1) d(x, y) ⩾0 with equality if and only if x = y.
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.271 · `high`

$$
d(x, y) \ge
$$

- **原始转写:** `d(x, y) ⩾`
- **英文上下文:** (P1) d(x, y) ⩾0 with equality if and only if x = y.
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.271 · `high`

$$
(P3) d(x, y)+d(y, z) \ge d(x, z) x \text{and} y.
$$

- **原始转写:** `(P3) d(x, y)+d(y, z) ⩾d(x, z) x and y.`
- **英文上下文:** of distance to have. (P1) d(x, y) ⩾0 with equality if and only if x = y. y, and z. The first of these properties says that the distance
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.271 · `high`

$$
d(x, y) = d(y, x)
$$

- **原始转写:** `d(x, y) = d(y, x)`
- **英文上下文:** of distance to have. (P1) d(x, y) ⩾0 with equality if and only if x = y. y, and z. The first of these properties says that the distance
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.271 · `high`

$$
(x_{1},..., x_{n})
$$

- **原始转写:** `(x1,..., xn)`
- **英文上下文:** of all sequences (x1,..., xn) of n real numbers. It
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.270-271 · `high`

**中文导读：** 这是“度量空间”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If the two objects are the points (x 1, x 2) and (y 1, y 2) in a plane, then the task is straightforward: the distance between them is (y 1 - x 1) 2 + (y 2 - x 2) 2, by the Pythagorean theorem, and it makes sense to say that the points are close if this distance is small.

### T2. 公式性陈述 · PDF p.270-271 · `medium`

**中文导读：** 这是“度量空间”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is a simple matter to generalize the formula just given when n = 2 and define the distance between them to be (y 1 - x 1) 2 + (y 2 - x 2) 2 + · · · + (y n - x n) 2.

### T3. 公式性陈述 · PDF p.270-271 · `medium`

**中文导读：** 这是“度量空间”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Of course, the fact that the formula can be easily generalized is not in itself a guarantee that the resulting notion is a sensible definition of distance.

### T4. 定理 · PDF p.270-271 · `high`

**中文导读：** 这是“度量空间”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This abstraction of the usual notion of distance is very useful, and there are many important examples of metrics that are not necessarily derived from the Pythagorean theorem.

### T5. 定理 · PDF p.270-271 · `high`

**中文导读：** 这是“度量空间”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematical Concepts can be shown that the formula derived above from the Pythagorean theorem gives a notion of distance that does indeed satisfy properties (P1)-(P3).

### T6. 理论陈述 · PDF p.270-271 · `medium`

**中文导读：** 这是“度量空间”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Many useful metrics come from this general idea of a shortest route, which guarantees that property (P3) will hold.


## 数学概念清单

- **symmetric — symmetric** · PDF p.271
- **triangle inequality — triangle inequality** · PDF p.271
- **metric — metric** · PDF p.271
- **空间 — space** · PDF p.271
- **Euclidean distance — Euclidean distance** · PDF p.271
- **Euclidean 空间 — Euclidean space** · PDF p.271
- **Hamming distance — Hamming distance** · PDF p.271
- **geodesic — geodesic** · PDF p.271

## 展开的原书交叉引用

### R1. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 271
> 原文在 PDF 第 271 页显式引用“Riemannian Metrics（I.3 §6.10）”。

### R2. 双曲几何 (I.3 §6.6)

- **对应英文:** Hyperbolic Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2`
- **出现次数:** 1
- **证据 PDF 页:** 271
> 原文在 PDF 第 271 页显式引用“双曲几何（I.3 §6.6）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
