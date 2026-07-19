---
id: concept-genus
lang: cn
name: 亏格
name_other: Genus
name_cn: 亏格
name_en: Genus
kind: concept
kind_label: 数学概念
branch: topology
branch_name: 拓扑
summary: 直观上表示曲面把手或洞的数量，是曲面分类的基本不变量。
summary_cn: 直观上表示曲面把手或洞的数量，是曲面分类的基本不变量。
summary_en: Genus is presented as a central concept associated with Topology. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- 亏格
- Euler characteristic
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
section: III.33
book_page: 215
book_page_end: 215
pdf_page: 238
pdf_page_end: 238
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#2dd4bf'
keywords:
- 亏格
- Genus
- III.33
- 拓扑
- Topology
- Euler characteristic
source_synopsis_en: Genus is presented as a central concept associated with Topology. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: dcda6023bed5f698c0a9a77aed3b487d29e0911e437a8fab4a290b21e9adefa0
source_character_count: null
content_path: cn/topology/concept-genus.md
relations:
- target: branch-topology
  type: belongs_to
  label: 归属
  note: 亏格在本图中主要归入拓扑。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-riemann-surfaces
  type: classifies
  label: 分类
  note: 紧致黎曼曲面的拓扑类型由亏格刻画。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-field-algebraic-geometry-10-classification-of-curves-3ce7026
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“亏格”显式引用“Classification of Curves（IV.4 §10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 238
  count: 1
  evidence_en:
  - tic curve [III.21] can be defined as a smooth curve of genus 1. See algebraic geometry [IV.4 §10] for more details.
- target: section-field-differential-topology-2-3-dimension-2-ecb69d5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“亏格”显式引用“Dimension 2（IV.7 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 238
  count: 1
  evidence_en:
  - be defined for nonorientable surfaces, where a similar result holds.) See differential topology [IV.7 §2.3] for more about
    this theorem.
- target: concept-elliptic-curves
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“亏格”显式引用“椭圆曲线（III.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 238
  count: 1
  evidence_en:
  - fore a genus, with a smooth algebraic curve. An elliptic curve [III.21] can be defined as a smooth curve of genus 1. See
    algebraic geometry [IV.4 §10] for more
- target: section-article-i-4-the-general-goals-of-mathematical-research-2-2-equivalence-nonequivalence-and-invariants-eb8f0ae
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“亏格”显式引用“Equivalence, Nonequivalence, and Invariants（I.4 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 238
  count: 1
  evidence_en:
  - shown that if g is the genus and χ is the Euler characteristic, then χ = 2 - 2 g . See [I.4 §2.2] for a fuller discussion.
math_content_version: 0.5.0
source_catalog_id: concept-genus
definition_count: 1
theory_statement_count: 3
formula_count: 2
concept_marker_count: 2
expanded_reference_count: 4
formula_confidence:
  high: 2
---

# 亏格

> English: **Genus**

## 概览

直观上表示曲面把手或洞的数量，是曲面分类的基本不变量。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**拓扑**
- 原书位置：**III.33**
- 书中页码：**215**
- PDF 页码：**238**

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？

## 直接联系

- **归属** → **拓扑**：亏格在本图中主要归入拓扑。
- **分类** → **黎曼曲面**：紧致黎曼曲面的拓扑类型由亏格刻画。
- **书内交叉引用** → **曲线的分类**：原书在“亏格”中显式指向“曲线的分类”（聚合 1 次）。
- **书内交叉引用** → **二维**：原书在“亏格”中显式指向“二维”（聚合 1 次）。
- **书内交叉引用** → **椭圆曲线**：原书在“亏格”中显式指向“椭圆曲线”（聚合 1 次）。
- **书内交叉引用** → **等价、不等价与不变量**：原书在“亏格”中显式指向“等价、不等价与不变量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 亏格：完整数学理论卡

> English: **Genus**

## 来源与覆盖

- **原书位置:** III.33
- **数学分支:** topology
- **定义陈述:** 1
- **理论陈述:** 3
- **公式:** 2
- **概念标记:** 2
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. Euler characteristic

- **英文术语:** Euler characteristic
- **证据位置:** PDF p.238; confidence `high`

**中文结构化表述：** “Euler characteristic”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> If one triangulates an orientable surface and counts the vertices, edges, and faces in the triangulation, denoting their numbers by V, E, and F, respectively, then the Euler characteristic is defined to be V - E + F.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.238 · `high`

$$
V -E + F
$$

- **原始转写:** `V -E + F`
- **英文上下文:** Euler characteristic is defined to be V -E + F. It can be
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.238 · `high`

$$
\chi = 2 -2g
$$

- **原始转写:** `χ = 2 -2g`
- **英文上下文:** acteristic, then χ = 2 -2g. See [I.4 §2.2] for a fuller
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.238 · `medium`

**中文导读：** 这是“亏格”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that if g is the genus and χ is the Euler characteristic, then χ = 2 - 2 g.

### T2. 理论陈述 · PDF p.238 · `medium`

**中文导读：** 这是“亏格”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A famous result of poincaré [VI.61] states that for every nonnegative integer g there is precisely one orientable surface of genus g.

### T3. 定理 · PDF p.238 · `high`

**中文导读：** 这是“亏格”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Moreover, genus can also be defined for nonorientable surfaces, where a similar result holds.) See differential topology [IV.7 §2.3] for more about this theorem.


## 数学概念清单

- **亏格 — genus** · PDF p.238
- **Euler characteristic — Euler characteristic** · PDF p.238

## 展开的原书交叉引用

### R1. Equivalence, Nonequivalence, and Invariants (I.4 §2.2)

- **对应英文:** Equivalence, Nonequivalence, and Invariants
- **图谱节点:** `section-article-i-4-the-general-goals-of-mathematical-research-2-2-equivalence-nonequivalence-and-invariants-eb8f0ae`
- **出现次数:** 1
- **证据 PDF 页:** 238
> 原文在 PDF 第 238 页显式引用“Equivalence, Nonequivalence, and Invariants（I.4 §2.2）”。

### R2. 椭圆曲线 (III.21)

- **对应英文:** Elliptic Curves
- **图谱节点:** `concept-elliptic-curves`
- **出现次数:** 1
- **证据 PDF 页:** 238
> 原文在 PDF 第 238 页显式引用“椭圆曲线（III.21）”。

### R3. Classification of Curves (IV.4 §10)

- **对应英文:** Classification of Curves
- **图谱节点:** `section-field-algebraic-geometry-10-classification-of-curves-3ce7026`
- **出现次数:** 1
- **证据 PDF 页:** 238
> 原文在 PDF 第 238 页显式引用“Classification of Curves（IV.4 §10）”。

### R4. Dimension 2 (IV.7 §2.3)

- **对应英文:** Dimension 2
- **图谱节点:** `section-field-differential-topology-2-3-dimension-2-ecb69d5`
- **出现次数:** 1
- **证据 PDF 页:** 238
> 原文在 PDF 第 238 页显式引用“Dimension 2（IV.7 §2.3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
