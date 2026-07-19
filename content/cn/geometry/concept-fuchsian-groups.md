---
id: concept-fuchsian-groups
lang: cn
name: 富克斯群
name_other: Fuchsian Groups
name_cn: 富克斯群
name_en: Fuchsian Groups
kind: concept
kind_label: 数学概念
branch: geometry
branch_name: 几何
summary: 作用在双曲平面上的离散等距群，用来构造黎曼曲面和研究自守形式。
summary_cn: 作用在双曲平面上的离散等距群，用来构造黎曼曲面和研究自守形式。
summary_en: Fuchsian Groups is presented as a central concept associated with Geometry. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Jeremy Gray
- torus
- tiled
- tessellated
- locally Euclidean
- 富克斯群
- Möbius 变换
- conformal
- 结构
- 一致化定理
- disk 模型
- locally hyper
- bolic
- Kleinian 群
- discontinuously
- Fuchsian 群
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
section: III.28
book_page: 208
book_page_end: 210
pdf_page: 231
pdf_page_end: 233
author: Jeremy Gray
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#38bdf8'
keywords:
- 富克斯群
- Fuchsian Groups
- III.28
- 几何
- Geometry
- Jeremy Gray
- torus
- tiled
- tessellated
- locally Euclidean
- Möbius 变换
- conformal
- 结构
- 一致化定理
- disk 模型
- locally hyper
- bolic
- Kleinian 群
- discontinuously
- Fuchsian 群
source_synopsis_en: Fuchsian Groups is presented as a central concept associated with Geometry. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 0556b25b6fef97cf146414c61e9d90788298d32737bec079202cbb1ea12fb454
source_character_count: null
content_path: cn/geometry/concept-fuchsian-groups.md
relations:
- target: branch-geometry
  type: belongs_to
  label: 归属
  note: 富克斯群在本图中主要归入几何。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-riemann-surfaces
  type: uniformizes
  label: 一致化/构造
  note: 富克斯群的商可构造双曲黎曼曲面。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“富克斯群”显式引用“双曲几何（I.3 §6.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 231
  count: 1
  evidence_en:
  - The way forward here is to use hyperbolic geometry [I.3 §6.6] instead of Euclidean geometry. But we can also work with
    our bare hands. Take the unit disk
- target: concept-riemann-surfaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“富克斯群”显式引用“黎曼曲面（III.79）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 232
  count: 1
  evidence_en:
  - responding places in different copies of the polygon, then the resulting space is a riemann surface [III.79] of genus
    2.
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“富克斯群”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 232
  count: 1
  evidence_en:
  - bolic geometry. The disk model is defined by means of a riemannian metric [I.3 §6.10] on D , the differential of which
    is given by
math_content_version: 0.5.0
source_catalog_id: concept-fuchsian-groups
definition_count: 7
theory_statement_count: 3
formula_count: 14
concept_marker_count: 16
expanded_reference_count: 3
formula_confidence:
  high: 9
  medium: 2
  low: 3
---

# 富克斯群

> English: **Fuchsian Groups**

## 概览

作用在双曲平面上的离散等距群，用来构造黎曼曲面和研究自守形式。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**几何**
- 原书位置：**III.28**
- 书中页码：**208**
- PDF 页码：**231**
- 作者：**Jeremy Gray**

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？

## 直接联系

- **归属** → **几何**：富克斯群在本图中主要归入几何。
- **一致化/构造** → **黎曼曲面**：富克斯群的商可构造双曲黎曼曲面。
- **书内交叉引用** → **双曲几何**：原书在“富克斯群”中显式指向“双曲几何”（聚合 1 次）。
- **书内交叉引用** → **黎曼曲面**：原书在“富克斯群”中显式指向“黎曼曲面”（聚合 1 次）。
- **书内交叉引用** → **黎曼度量**：原书在“富克斯群”中显式指向“黎曼度量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 富克斯群：完整数学理论卡

> English: **Fuchsian Groups**

## 来源与覆盖

- **原书位置:** III.28
- **数学分支:** geometry
- **定义陈述:** 7
- **理论陈述:** 3
- **公式:** 14
- **概念标记:** 16
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.231-233; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We start with the usual (x, y) coordinate plane and the square in it with vertices at (0, 0), (1, 0), (1, 1), and (0, 1), which consists of the points whose coordinates satisfy 0 ⩽ x ⩽ 1, 0 ⩽ y ⩽ 1.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.231-233; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If we shift it m units horizontally and n units vertically, where m and n are integers, we get the square that consists of the points whose coordinates satisfy m ⩽ x ⩽ m + 1, n ⩽ y ⩽ n + 1.

### D3. tessellated

- **英文术语:** tessellated
- **证据位置:** PDF p.231-233; confidence `medium`

**中文结构化表述：** 原文将该对象命名为“tessellated”；严格条件见英文陈述。

**原文严谨表述：**

> The plane is said to be tiled or tessellated (from the Latin word for a marble chip in a mosaic), and it is easy to see that you can color the squares alternately black and white and get an infinite checkerboard pattern.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.231-233; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that the points (x, y) and (x ′, y ′) correspond to the same point in a certain new figure if x - x ′ and y - y ′ are both integers.

### D5. locally Euclidean

- **英文术语:** locally Euclidean
- **证据位置:** PDF p.231-233; confidence `medium`

**中文结构化表述：** “locally Euclidean”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In mathematical language we say that the geometry on the torus is induced from the geometry on the plane, and therefore that it is locally Euclidean.

### D6. Möbius 变换

- **英文术语:** Möbius transformations
- **证据位置:** PDF p.231-233; confidence `medium`

**中文结构化表述：** “Möbius 变换”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Take the group of what are called Möbius transformations, which 4, 1)? are maps of the form z ↦ (az + b)/(cz + d).

### D7. disk 模型

- **英文术语:** disk model
- **证据位置:** PDF p.231-233; confidence `high`

**中文结构化表述：** “disk 模型”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The disk model is defined by means of a riemannian metric [I.3 §6.10] on D, the differential of which is given by | d z | ∫ 1 -| z | 2. d s = The elements of G move figures around in D in a way that preserves hyperbolic distances.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.231 · `high`

$$
(m, n) + (m^{\\text{prime}}, n^{\\text{prime}})
$$

- **原始转写:** `(m, n) + (m′, n′)`
- **英文上下文:** the bulk of the work for us. In this case the group is the set of all pairs (m, n) where m and n are integers, The torus and the sphere are but two of an infinite class of surfaces that are closed (they have no bound-
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.231 · `high`

$$
(m + m^{\\text{prime}}, n + n^{\\text{prime}}).
$$

- **原始转写:** `(m + m′, n + n′).`
- **英文上下文:** the bulk of the work for us. In this case the group is the set of all pairs (m, n) where m and n are integers, The torus and the sphere are but two of an infinite class of surfaces that are closed (they have no bound-
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.231 · `medium`

$$
(0, 0), (1, 0), (1, 1),
$$

- **原始转写:** `(0, 0), (1, 0), (1, 1),`
- **英文上下文:** and the square in it with vertices at (0, 0), (1, 0), (1, 1),
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.231 · `medium`

$$
(0, 1)
$$

- **原始转写:** `(0, 1)`
- **英文上下文:** and (0, 1), which consists of the points whose coordin-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. inequality · PDF p.231 · `high`

$$
m \le x \le m + 1,
$$

- **原始转写:** `m ⩽x ⩽m + 1,`
- **英文上下文:** the points whose coordinates satisfy m ⩽x ⩽m + 1,
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.231 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n \le y \le n+
```

- **原始转写:** `n ⩽y ⩽n+`
- **英文上下文:** n ⩽y ⩽n+1. As m and n run through all the integers,
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.231 · `high`

$$
(x^{\\text{prime}}, y^{\\text{prime}})
$$

- **原始转写:** `(x′, y′)`
- **英文上下文:** the points (x, y) and (x′, y′) correspond to the same
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.231 · `high`

$$
x -x^{\\text{prime}}
$$

- **原始转写:** `x -x′`
- **英文上下文:** point in a certain new figure if x -x′and y -y′are
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.231 · `high`

$$
y -y^{\\text{prime}}
$$

- **原始转写:** `y -y′`
- **英文上下文:** point in a certain new figure if x -x′and y -y′are
- **转写说明:** clean mathematical typography

### F10. inequality · PDF p.231 · `high`

$$
D = {z : |z| \le 1}
$$

- **原始转写:** `D = {z : |z| ⩽1}`
- **英文上下文:** in the complex plane, D = {z : |z| ⩽1}. Take the
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.231 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,_{4} 0) and (\frac{1}{4}, 1)
```

- **原始转写:** `4, 0) and (14, 1)`
- **英文上下文:** is an integer. So our new space looks a lot like our original square. But what about the points (1 They correspond to the same point in our new space, as do any corresponding pairs of points on the upper and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. transform · PDF p.231 · `high`

$$
z \mapsto (az + b)/(cz + d)
$$

- **原始转写:** `z ↦(az + b)/(cz + d)`
- **英文上下文:** in the complex plane, D = {z : |z| ⩽1}. Take the group of what are called Möbius transformations, which routine calculation to show that these maps send circles and straight lines to circles and straight lines (they
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.232 · `high`

$$
1| -|dz|z|_{2}.
$$

- **原始转写:** `1| -|dz|z|2.`
- **英文上下文:** of which is given by with any possible conformal structure. ds = by poincaré [VI.61] in 1881, who discovered them in
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.232 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n > 2),
```

- **原始转写:** `n > 2),`
- **英文上下文:** tion starting with a regular 4n-sided figure (with n > 2),
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 定理 · PDF p.231-233 · `high`

**中文导读：** 这是“富克斯群”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The fundamental importance of Fuchsian groups derives from the uniformization theorem, which says that all but the simplest Riemann surfaces arise from some Fuchsian group in the fashion described above.

### T2. 猜想 · PDF p.231-233 · `high`

**中文导读：** 这是“富克斯群”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, the idea that every Riemann surface might arise from either the sphere, the Euclidean plane, or the hyperbolic plane was something they both came to conjecture.

### T3. 定理 · PDF p.231-233 · `high`

**中文导读：** 这是“富克斯群”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Rigorous proofs of this statement, the uniformization theorem, were to be given only in 1907, by Poincaré and Koebe independently.


## 数学概念清单

- **Jeremy Gray — Jeremy Gray** · PDF p.231
- **torus — torus** · PDF p.231
- **tiled — tiled** · PDF p.231
- **tessellated — tessellated** · PDF p.231
- **locally Euclidean — locally Euclidean** · PDF p.231
- **富克斯群 — Fuchsian groups** · PDF p.231
- **Möbius 变换 — Möbius transformations** · PDF p.231
- **conformal — conformal** · PDF p.232
- **结构 — structures** · PDF p.232
- **一致化定理 — uniformization theorem** · PDF p.232
- **disk 模型 — disk model** · PDF p.232
- **locally hyper — locally hyper-** · PDF p.232
- **bolic — bolic** · PDF p.232
- **Kleinian 群 — Kleinian groups** · PDF p.232
- **discontinuously — discontinuously** · PDF p.233
- **Fuchsian 群 — Fuchsian group** · PDF p.233

## 展开的原书交叉引用

### R1. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 232
> 原文在 PDF 第 232 页显式引用“Riemannian Metrics（I.3 §6.10）”。

### R2. 双曲几何 (I.3 §6.6)

- **对应英文:** Hyperbolic Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-6-hyperbolic-geometry-ff99eb2`
- **出现次数:** 1
- **证据 PDF 页:** 231
> 原文在 PDF 第 231 页显式引用“双曲几何（I.3 §6.6）”。

### R3. 黎曼曲面 (III.79)

- **对应英文:** Riemann Surfaces
- **图谱节点:** `concept-riemann-surfaces`
- **出现次数:** 1
- **证据 PDF 页:** 232
> 原文在 PDF 第 232 页显式引用“黎曼曲面（III.79）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
