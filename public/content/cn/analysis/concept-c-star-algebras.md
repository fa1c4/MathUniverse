---
id: concept-c-star-algebras
lang: cn
name: C* 代数
name_other: C*-Algebras
name_cn: C* 代数
name_en: C*-Algebras
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 带范数和对合、满足 C* 恒等式的算子代数，是量子理论与非交换几何的重要语言。
summary_cn: 带范数和对合、满足 C* 恒等式的算子代数，是量子理论与非交换几何的重要语言。
summary_en: C*-Algebras is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- 代数
- Banach alge
- bra
- involution
- identity
- adjoint
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.12
book_page: 172
book_page_end: 172
pdf_page: 195
pdf_page_end: 195
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- C* 代数
- C*-Algebras
- III.12
- 分析
- Analysis
- 代数
- Banach alge
- bra
- involution
- identity
- adjoint
source_synopsis_en: C*-Algebras is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: c41f64f28b32cab3de72856b1ead96652abf64b17e7b540d3e112955daa090d4
source_character_count: null
content_path: cn/analysis/concept-c-star-algebras.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: C* 代数在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-von-neumann-algebras
  type: related
  label: 相关
  note: C* 代数与冯·诺伊曼代数是算子代数的两大核心类别。
  directed: false
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“C* 代数”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 195
  count: 1
  evidence_en:
  - of a C ∗ -algebra is the algebra B(H) of all continuous linear maps T defined on a hilbert space [III.37] H . The norm
    of T is defined to be the smallest constant
- target: concept-metric-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“C* 代数”显式引用“度量空间（III.56）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 195
  count: 1
  evidence_en:
  - A banach space [III.62] is both a vector space [I.3 §2.3] and a metric space [III.56], and the study of Banach spaces
    is therefore a mixture of linear algebra
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“C* 代数”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 195
  count: 1
  evidence_en:
  - A banach space [III.62] is both a vector space [I.3 §2.3] and a metric space [III.56], and the study of
- target: field-operator-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“C* 代数”中显式指向“算子代数”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 195
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“C* 代数”显式引用“Vector Spaces（I.3 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 195
  count: 1
  evidence_en:
  - A banach space [III.62] is both a vector space [I.3 §2.3] and a metric space [III.56], and the study of Banach spaces
    is therefore a mixture of linear algebra
math_content_version: 0.5.0
source_catalog_id: concept-c-star-algebras
definition_count: 3
theory_statement_count: 3
formula_count: 7
concept_marker_count: 6
expanded_reference_count: 4
formula_confidence:
  high: 7
---

# C* 代数

> English: **C*-Algebras**

## 概览

带范数和对合、满足 C* 恒等式的算子代数，是量子理论与非交换几何的重要语言。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.12**
- 书中页码：**172**
- PDF 页码：**195**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：C* 代数在本图中主要归入分析。
- **相关** → **冯·诺伊曼代数**：C* 代数与冯·诺伊曼代数是算子代数的两大核心类别。
- **书内交叉引用** → **希尔伯特空间**：原书在“C* 代数”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **度量空间**：原书在“C* 代数”中显式指向“度量空间”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“C* 代数”中显式指向“赋范空间与巴拿赫空间”（聚合 1 次）。
- **书内交叉引用** → **算子代数**：原书在“C* 代数”中显式指向“算子代数”（聚合 1 次）。
- **书内交叉引用** → **向量空间**：原书在“C* 代数”中显式指向“向量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# C* 代数：完整数学理论卡

> English: **C*-Algebras**

## 来源与覆盖

- **原书位置:** III.12
- **数学分支:** analysis
- **定义陈述:** 3
- **理论陈述:** 3
- **公式:** 7
- **概念标记:** 6
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. 代数

- **英文术语:** algebra
- **证据位置:** PDF p.195; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“代数”： the vector space is also a Banach space, and if the multiplication has the property that ∥ xy ∥ ⩽ ∥ x ∥∥ y ∥ for any two elements x and y, then it is called a Banach algebra 。

**原文严谨表述：**

> However, sometimes one can: a vector space with a multiplicative structure is called an algebra, and if the vector space is also a Banach space, and if the multiplication has the property that ∥ xy ∥ ⩽ ∥ x ∥∥ y ∥ for any two elements x and y, then it is called a Banach algebra.

### D2. involution

- **英文术语:** involution
- **证据位置:** PDF p.195; confidence `medium`

**中文结构化表述：** “involution”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> A more appropriate name might have been Gelfand algebras.) A C ∗ -algebra is a Banach algebra with an involution, which means a function that associates with each element x another element x ∗ in such a way that x ∗∗ = x, ∥ x ∗ ∥= ∥ x ∥, (x + y) ∗ = x ∗ + y ∗, and (xy) ∗ = y ∗ x ∗ for any elements x and y; this involution is required to satisfy the C ∗ - identity ∥ xx ∗ ∥= ∥ x ∥ 2.

### D3. involution

- **英文术语:** involution
- **证据位置:** PDF p.195; confidence `high`

**中文结构化表述：** “involution”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The norm of T is defined to be the smallest constant M such that ∥ Tx ∥ ⩽ M ∥ x ∥ for every x ∈ H, and the involution takes T to its adjoint.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.195 · `high`

$$
∥xy∥\le ∥x∥∥y∥
$$

- **原始转写:** `∥xy∥⩽∥x∥∥y∥`
- **英文上下文:** cation has the property that ∥xy∥⩽∥x∥∥y∥for any
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.195 · `high`

$$
x^{\ast \ast} = x,
$$

- **原始转写:** `x∗∗= x,`
- **英文上下文:** ment x another element x∗in such a way that x∗∗= x,
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.195 · `high`

$$
∥x^{\ast}∥= ∥x∥, (x + y)^{\ast} = x^{\ast} + y^{\ast}, \text{and} (xy)^{\ast} = y^{\ast} x^{\ast}
$$

- **原始转写:** `∥x∗∥= ∥x∥, (x + y)∗= x∗+ y∗, and (xy)∗= y∗x∗`
- **英文上下文:** which means a function that associates with each element x another element x∗in such a way that x∗∗= x, for any elements x and y; this involution is required to satisfy the C∗-identity ∥xx∗∥= ∥x∥2. A basic example
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.195 · `high`

$$
∥xx^{\ast}∥= ∥x∥^{2}
$$

- **原始转写:** `∥xx∗∥= ∥x∥2`
- **英文上下文:** satisfy the C∗-identity ∥xx∗∥= ∥x∥2. A basic example
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.195 · `high`

$$
x \in H
$$

- **原始转写:** `x ∈H`
- **英文上下文:** linear maps T defined on a hilbert space [III.37] H. The norm of T is defined to be the smallest constant involution takes T to its adjoint. This is a map T∗that has the property that ⟨x, Ty⟩= ⟨T∗x, y⟩for every x
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.195 · `high`

$$
∥Tx∥\le M∥x∥
$$

- **原始转写:** `∥Tx∥⩽M∥x∥`
- **英文上下文:** linear maps T defined on a hilbert space [III.37] H. The norm of T is defined to be the smallest constant involution takes T to its adjoint. This is a map T∗that has the property that ⟨x, Ty⟩= ⟨T∗x, y⟩for every x
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.195 · `high`

$$
\langle x, Ty\rangle = \langle T^{\ast} x, y\rangle
$$

- **原始转写:** `⟨x, Ty⟩= ⟨T∗x, y⟩`
- **英文上下文:** M such that ∥Tx∥⩽M∥x∥for every x ∈H, and the involution takes T to its adjoint. This is a map T∗that and y in H. (It can be shown that there is exactly one map with this property.) If H is finite dimensional, then
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.195 · `medium`

**中文导读：** 这是“C* 代数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A more appropriate name might have been Gelfand algebras.) A C ∗ -algebra is a Banach algebra with an involution, which means a function that associates with each element x another element x ∗ in such a way that x ∗∗ = x, ∥ x ∗ ∥= ∥ x ∥, (x + y) ∗ = x ∗ + y ∗, and (xy) ∗ = y ∗ x ∗ for any elements x and y; this involution is required to satisfy the C ∗ - identity ∥ xx ∗ ∥= ∥ x ∥ 2.

### T2. 理论陈述 · PDF p.195 · `medium`

**中文导读：** 这是“C* 代数”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (It can be shown that there is exactly one map with this property.) If H is finite dimensional, then T can be thought of as an n × n matrix for some n, and T ∗ is then the complex conjugate of the transpose of T.

### T3. 定理 · PDF p.195 · `high`

**中文导读：** 这是“C* 代数”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A fundamental theorem of Gelfand and Naimark states that every C ∗ -algebra can be represented as a subalgebra of B(H) for some Hilbert space H.


## 数学概念清单

- **代数 — algebra** · PDF p.195
- **Banach alge — Banach alge-** · PDF p.195
- **bra — bra** · PDF p.195
- **involution — involution** · PDF p.195
- **identity — identity** · PDF p.195
- **adjoint — adjoint** · PDF p.195

## 展开的原书交叉引用

### R1. Vector Spaces (I.3 §2.3)

- **对应英文:** Vector Spaces
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **出现次数:** 1
- **证据 PDF 页:** 195
> 原文在 PDF 第 195 页显式引用“Vector Spaces（I.3 §2.3）”。

### R2. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 195
> 原文在 PDF 第 195 页显式引用“希尔伯特空间（III.37）”。

### R3. 度量空间 (III.56)

- **对应英文:** Metric Spaces
- **图谱节点:** `concept-metric-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 195
> 原文在 PDF 第 195 页显式引用“度量空间（III.56）”。

### R4. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 195
> 原文在 PDF 第 195 页显式引用“赋范空间与巴拿赫空间（III.62）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
