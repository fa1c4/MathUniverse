---
id: section-concept-duality-5-polar-bodies-670cafd
lang: cn
name: 极体
name_other: Polar Bodies
name_cn: 极体
name_en: Polar Bodies
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“极体”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。
summary_cn: 本节围绕“极体”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。
summary_en: Within “Duality,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Polar Bodies.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- 非
- polar
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: III.19 §5
book_page: 189
book_page_end: 189
pdf_page: 212
pdf_page_end: 212
author: null
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 极体
- Polar Bodies
- III.19 §5
- 对偶性
- Duality
- 非
- polar
source_synopsis_en: ''
outline: []
parent: concept-duality
parent_article: concept-duality
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: cfa397cd31ffc30c194f916cb0547869dbe7294bb2c1ed77b4e32d7cbf24bd95
source_character_count: 639
content_path: cn/algebra/section-concept-duality-5-polar-bodies-670cafd.md
relations:
- target: concept-duality
  type: belongs_to
  label: 归属
  note: “极体”是“对偶性”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“极体”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 212
  count: 1
  evidence_en:
  - Let X be a subset of R n and let ⟨· , ·⟩ be the standard inner product [III.37] on R n . Then the polar of X , denoted
    X ◦ , is the set of all points y ∈ R n such that
math_content_version: 0.5.0
source_catalog_id: section-concept-duality-5-polar-bodies-670cafd
definition_count: 0
theory_statement_count: 0
formula_count: 4
concept_marker_count: 2
expanded_reference_count: 1
formula_confidence:
  medium: 1
  high: 3
---

# 极体

> English: **Polar Bodies**

## 概览

本节围绕“极体”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**III.19 §5**
- 书中页码：**189**
- PDF 页码：**212**
- 所属文章：**对偶性** / Duality

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **对偶性**：“极体”是“对偶性”之下的原文章节节点。
- **书内交叉引用** → **希尔伯特空间**：原书在“极体”中显式指向“希尔伯特空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Polar Bodies：完整数学理论卡

> English: **Polar Bodies**

## 来源与覆盖

- **原书位置:** III.19 §5
- **数学分支:** algebra
- **定义陈述:** 0
- **理论陈述:** 0
- **公式:** 4
- **概念标记:** 2
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.212 · `medium`

$$
\langle \cdot, \cdot \rangle
$$

- **原始转写:** `⟨·, ·⟩`
- **英文上下文:** Let X be a subset of Rnand let ⟨·, ·⟩be the standard
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.212 · `high`

$$
y \in \mathbb{R}^{n}
$$

- **原始转写:** `y ∈Rn`
- **英文上下文:** denoted X◦, is the set of all points y ∈Rnsuch that
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.212 · `high`

$$
\langle x, y\rangle \le
$$

- **原始转写:** `⟨x, y⟩⩽`
- **英文上下文:** ⟨x, y⟩⩽1 for every x ∈X. It is not hard to check that
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.212 · `high`

$$
(X^{◦})^{◦} = X
$$

- **原始转写:** `(X◦)◦= X`
- **英文上下文:** convex, then (X◦)◦= X. Furthermore, if n = 3 and X
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **非 — not** · PDF p.212
- **polar — polar** · PDF p.212

## 展开的原书交叉引用

### R1. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 212
> 原文在 PDF 第 212 页显式引用“希尔伯特空间（III.37）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
