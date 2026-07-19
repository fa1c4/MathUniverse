---
id: section-concept-duality-3-sets-and-their-complements-56e3b53
lang: cn
name: 集合及其补集
name_other: Sets and Their Complements
name_cn: 集合及其补集
name_en: Sets and Their Complements
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“集合及其补集”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。
summary_cn: 本节围绕“集合及其补集”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。
summary_en: Within “Duality,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Sets and Their Complements.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- com
- plement
- De Morgan’s
- 定律
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: III.19 §3
book_page: 188
book_page_end: 188
pdf_page: 211
pdf_page_end: 211
author: null
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 集合及其补集
- Sets and Their Complements
- III.19 §3
- 对偶性
- Duality
- com
- plement
- De Morgan’s
- 定律
source_synopsis_en: ''
outline: []
parent: concept-duality
parent_article: concept-duality
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 5003fbc8da0518aae5b5401e6168fdaa2a022db6c4dd79bf3bc6cf47f914622f
source_character_count: 962
content_path: cn/algebra/section-concept-duality-3-sets-and-their-complements-56e3b53.md
relations:
- target: concept-duality
  type: belongs_to
  label: 归属
  note: “集合及其补集”是“对偶性”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-concept-duality-3-sets-and-their-complements-56e3b53
definition_count: 0
theory_statement_count: 5
formula_count: 5
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  medium: 2
  high: 3
---

# 集合及其补集

> English: **Sets and Their Complements**

## 概览

本节围绕“集合及其补集”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**III.19 §3**
- 书中页码：**188**
- PDF 页码：**211**
- 所属文章：**对偶性** / Duality

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **对偶性**：“集合及其补集”是“对偶性”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Sets and Their Complements：完整数学理论卡

> English: **Sets and Their Complements**

## 来源与覆盖

- **原书位置:** III.19 §3
- **数学分支:** algebra
- **定义陈述:** 0
- **理论陈述:** 5
- **公式:** 5
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.211 · `medium`

$$
(A \cap B)
$$

- **原始转写:** `(A ∩B)`
- **英文上下文:** laws are the statements that (A ∩B)c= Ac∪Bcand
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.211 · `medium`

$$
(A \cup B)
$$

- **原始转写:** `(A ∪B)`
- **英文上下文:** (A ∪B)c= Ac∩Bc: they tell us that complementation
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. equation-or-identity · PDF p.211 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= A \cup B
```

- **原始转写:** `= A ∪B`
- **英文上下文:** that (Ac∩Bc)c= A ∪B. Taking complements of both
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.211 · `high`

$$
A \cup (B \cap C) = (A \cup B) \cap (A \cup C)
$$

- **原始转写:** `A ∪(B ∩C) = (A ∪B) ∩(A ∪C)`
- **英文上下文:** ing unions and intersections remains true when you interchange them. For example, one useful identity is complements of the sets and using de Morgan’s laws, it is straightforward to deduce the equally useful identity
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.211 · `high`

$$
A \cap (B \cup C) = (A \cap B) \cup (A \cap C).
$$

- **原始转写:** `A ∩(B ∪C) = (A ∩B) ∪(A ∩C).`
- **英文上下文:** complements of the sets and using de Morgan’s laws, it is straightforward to deduce the equally useful identity Dual Vector Spaces Let V be a vector space [I.3 §2.3], over R, say. The dual
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.211 · `high`

**中文导读：** 这是“Sets and Their Complements”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Notice that if we apply the first law to A c and B c, then we find that (A c ∩ B c) c = A ∪ B.

### T2. 理论陈述 · PDF p.211 · `high`

**中文导读：** 这是“Sets and Their Complements”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Taking complements of both sides of this equality gives us the second law.

### T3. 公式性陈述 · PDF p.211 · `medium`

**中文导读：** 这是“Sets and Their Complements”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Because of de Morgan’s laws, any identity involving unions and intersections remains true when you interchange them.

### T4. 公式性陈述 · PDF p.211 · `medium`

**中文导读：** 这是“Sets and Their Complements”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, one useful identity is A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C).

### T5. 公式性陈述 · PDF p.211 · `medium`

**中文导读：** 这是“Sets and Their Complements”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Applying this to the complements of the sets and using de Morgan’s laws, it is straightforward to deduce the equally useful identity A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C).


## 数学概念清单

- **com — com-** · PDF p.211
- **plement — plement** · PDF p.211
- **De Morgan’s — De Morgan’s** · PDF p.211
- **定律 — laws** · PDF p.211

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
