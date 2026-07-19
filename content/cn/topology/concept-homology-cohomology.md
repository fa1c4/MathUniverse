---
id: concept-homology-cohomology
lang: cn
name: 同调与上同调
name_other: Homology and Cohomology
name_cn: 同调与上同调
name_en: Homology and Cohomology
kind: concept
kind_label: 数学概念
branch: topology
branch_name: 拓扑
summary: 把空间中的洞和拼接信息转化为可计算的代数不变量。
summary_cn: 把空间中的洞和拼接信息转化为可计算的代数不变量。
summary_en: Homology and Cohomology is presented as a central concept associated with Topology. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- 基本群
- homology 群
- 上同调
- 群
- Gaussian
- 整数
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
section: III.38
book_page: 221
book_page_end: 221
pdf_page: 244
pdf_page_end: 244
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#2dd4bf'
keywords:
- 同调与上同调
- Homology and Cohomology
- III.38
- 拓扑
- Topology
- 基本群
- homology 群
- 上同调
- 群
- Gaussian
- 整数
source_synopsis_en: Homology and Cohomology is presented as a central concept associated with Topology. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 53ea00fbcf18b2e844ea32ddac83b7077d2379c4aae7882827d5c8b82da0b90b
source_character_count: null
content_path: cn/topology/concept-homology-cohomology.md
relations:
- target: branch-topology
  type: belongs_to
  label: 归属
  note: 同调与上同调在本图中主要归入拓扑。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-vector-bundles
  type: computes
  label: 计算/表达
  note: 向量丛的特征类和 K 理论可通过上同调表达。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: field-algebraic-topology
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同调与上同调”显式引用“代数拓扑（IV.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - ology groups are described in more detail in algebraic topology [IV.6]. The concepts of homology and cohomology have
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同调与上同调”显式引用“Manifolds and Differential Geometry（I.3 §6.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - sion n . (Of course, for this to make true sense X should be a fairly nice space such as a manifold [I.3 §6.9].) Then,
    if [Y] and [Z] belong to H n (X, R) and H m (X, R) ,
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同调与上同调”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - ment of the cohomology group H n (X) is an equivalence class [I.2 §2.3] [Y] of a subspace Y of codimension n . (Of course,
    for this to make true sense X should
- target: section-concept-rings-ideals-modules-1-rings-f9476d9
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同调与上同调”显式引用“Rings（III.81 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - ciate with it a sequence of groups H n (X, R) , where R is a commutative ring [III.81 §1] such as Z or C . These groups,
    the homology groups of X (with coefficients
- target: concept-topological-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同调与上同调”显式引用“拓扑空间（III.90）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - If X is a topological space [III.90], then one can associate with it a sequence of groups H n (X, R) , where R is
math_content_version: 0.5.0
source_catalog_id: concept-homology-cohomology
definition_count: 0
theory_statement_count: 0
formula_count: 10
concept_marker_count: 6
expanded_reference_count: 5
formula_confidence:
  high: 7
  medium: 2
  low: 1
---

# 同调与上同调

> English: **Homology and Cohomology**

## 概览

把空间中的洞和拼接信息转化为可计算的代数不变量。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**拓扑**
- 原书位置：**III.38**
- 书中页码：**221**
- PDF 页码：**244**

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？

## 直接联系

- **归属** → **拓扑**：同调与上同调在本图中主要归入拓扑。
- **计算/表达** → **向量丛**：向量丛的特征类和 K 理论可通过上同调表达。
- **书内交叉引用** → **代数拓扑**：原书在“同调与上同调”中显式指向“代数拓扑”（聚合 1 次）。
- **书内交叉引用** → **流形与微分几何**：原书在“同调与上同调”中显式指向“流形与微分几何”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“同调与上同调”中显式指向“关系”（聚合 1 次）。
- **书内交叉引用** → **环**：原书在“同调与上同调”中显式指向“环”（聚合 1 次）。
- **书内交叉引用** → **拓扑空间**：原书在“同调与上同调”中显式指向“拓扑空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 同调与上同调：完整数学理论卡

> English: **Homology and Cohomology**

## 来源与覆盖

- **原书位置:** III.38
- **数学分支:** topology
- **定义陈述:** 0
- **理论陈述:** 0
- **公式:** 10
- **概念标记:** 6
- **显式引用:** 5

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.244 · `high`

$$
H_{n}(X, R)
$$

- **原始转写:** `Hn(X, R)`
- **英文上下文:** ciate with it a sequence of groups Hn(X, R), where R is
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.244 · `high`

$$
\pi _{1}(X, x)
$$

- **原始转写:** `π1(X, x)`
- **英文上下文:** is denoted by π1(X, x). If X is connected, then this does
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.244 · `high`

$$
\pi _{1}(X)
$$

- **原始转写:** `π1(X)`
- **英文上下文:** not depend on x and we can write π1(X) instead. The
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.244 · `high`

$$
H^{n} (X, R)
$$

- **原始转写:** `Hn(X, R)`
- **英文上下文:** groups Hn(X, R) are more useful still because they can
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.244 · `high`

$$
H^{n} (X)
$$

- **原始转写:** `Hn(X)`
- **英文上下文:** ment of the cohomology group Hn(X) is an equiva-
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.244 · `high`

$$
H^{n} (X, R) \text{and} H^{m} (X, R),
$$

- **原始转写:** `Hn(X, R) and Hm(X, R),`
- **英文上下文:** be a fairly nice space such as a manifold [I.3 §6.9].) [IV.6 §§2, 3]. III.40 respectively, their product is [Y ∩Z]. Since Y ∩Z “typ-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.244 · `medium`

$$
[Y] \text{and} [Z]
$$

- **原始转写:** `[Y] and [Z]`
- **英文上下文:** be a fairly nice space such as a manifold [I.3 §6.9].) [IV.6 §§2, 3]. III.40 respectively, their product is [Y ∩Z]. Since Y ∩Z “typ-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.244 · `medium`

$$
[Y \cap Z]
$$

- **原始转写:** `[Y ∩Z]`
- **英文上下文:** respectively, their product is [Y ∩Z]. Since Y ∩Z “typ-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.244 · `high`

$$
H^{n + m} (X, R)
$$

- **原始转写:** `Hn+m(X, R)`
- **英文上下文:** respectively, their product is [Y ∩Z]. Since Y ∩Z “typically” has codimension n + m, the equivalence class the fundamental theorem of arithmetic [V.14] ology groups are described in more detail in algebraic
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.244 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-5).
```

- **原始转写:** `-5).`
- **英文上下文:** √ tal properties of homology theories follow from the axioms. The ideal class group is a way of measuring how badly
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **基本群 — fundamental group** · PDF p.244
- **homology 群 — homology groups** · PDF p.244
- **上同调 — cohomology** · PDF p.244
- **群 — groups** · PDF p.244
- **Gaussian — Gaussian** · PDF p.244
- **整数 — integers** · PDF p.244

## 展开的原书交叉引用

### R1. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“Relations（I.2 §2.3）”。

### R2. Manifolds and Differential Geometry (I.3 §6.9)

- **对应英文:** Manifolds and Differential Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“Manifolds and Differential Geometry（I.3 §6.9）”。

### R3. Rings (III.81 §1)

- **对应英文:** Rings
- **图谱节点:** `section-concept-rings-ideals-modules-1-rings-f9476d9`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“Rings（III.81 §1）”。

### R4. 拓扑空间 (III.90)

- **对应英文:** Topological Spaces
- **图谱节点:** `concept-topological-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“拓扑空间（III.90）”。

### R5. 代数拓扑 (IV.6)

- **对应英文:** Algebraic Topology
- **图谱节点:** `field-algebraic-topology`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“代数拓扑（IV.6）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
