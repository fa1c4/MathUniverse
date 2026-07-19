---
id: concept-complexity-classes
lang: cn
name: 计算复杂性类
name_other: Computational Complexity Classes
name_cn: 计算复杂性类
name_en: Computational Complexity Classes
kind: concept
kind_label: 数学概念
branch: computation
branch_name: 计算、算法与数值
summary: 按解决问题所需时间、空间、随机性或量子资源划分计算问题。
summary_cn: 按解决问题所需时间、空间、随机性或量子资源划分计算问题。
summary_en: Computational Complexity Classes is presented as a central concept associated with Computation, Algorithms & Numerics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
intuition: ''
objects:
- ver
- ified
- found
- complete
- See
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
section: III.10
book_page: 169
book_page_end: 170
pdf_page: 192
pdf_page_end: 193
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#8b5cf6'
keywords:
- 计算复杂性类
- Computational Complexity Classes
- III.10
- 计算、算法与数值
- Computation, Algorithms & Numerics
- ver
- ified
- found
- complete
- See
source_synopsis_en: Computational Complexity Classes is presented as a central concept associated with Computation, Algorithms
  & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links
  to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: ee2d5fcb2f075375dc86894c5ee1ac31bd277996e4d9bd4b5b8511d28f8918cb
source_character_count: null
content_path: cn/computation/concept-complexity-classes.md
relations:
- target: branch-computation
  type: belongs_to
  label: 归属
  note: 计算复杂性类在本图中主要归入计算、算法与数值。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-computational-complexity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“计算复杂性类”显式引用“计算复杂性（IV.20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 193
  count: 1
  evidence_en:
  - classes, are discussed in computational complexity [IV.20]. A vast number of further classes can be found at
- target: concept-euclidean-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“计算复杂性类”显式引用“欧几里得算法与连分数（III.22）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 193
  count: 1
  evidence_en:
  - See the euclidean algorithm and continued fractions [III.22] III.11
math_content_version: 0.5.0
source_catalog_id: concept-complexity-classes
definition_count: 5
theory_statement_count: 0
formula_count: 1
concept_marker_count: 5
expanded_reference_count: 2
formula_confidence:
  high: 1
---

# 计算复杂性类

> English: **Computational Complexity Classes**

## 概览

按解决问题所需时间、空间、随机性或量子资源划分计算问题。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**计算、算法与数值**
- 原书位置：**III.10**
- 书中页码：**169**
- PDF 页码：**192**

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？

## 直接联系

- **归属** → **计算、算法与数值**：计算复杂性类在本图中主要归入计算、算法与数值。
- **书内交叉引用** → **计算复杂性**：原书在“计算复杂性类”中显式指向“计算复杂性”（聚合 1 次）。
- **书内交叉引用** → **欧几里得算法与连分数**：原书在“计算复杂性类”中显式指向“欧几里得算法与连分数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 计算复杂性类：完整数学理论卡

> English: **Computational Complexity Classes**

## 来源与覆盖

- **原书位置:** III.10
- **数学分支:** computation
- **定义陈述:** 5
- **理论陈述:** 0
- **公式:** 1
- **概念标记:** 5
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.192-193; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For instance, the complexity class P consists of all problems that can be performed in “polynomial time”: that is, there is some positive integer k such that if the size of the problem is n (in the example above, the size was the number of digits of the integer to be factorized), then the computation can be carried out in at most n k steps.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.192-193; confidence `medium`

**中文结构化表述：** 的充要条件为：the time taken to solve it scales up by at most a constant factor when the size of the input scales up by a constant factor。

**原文严谨表述：**

> A problem belongs to P if and only if the time taken to solve it scales up by at most a constant factor when the size of the input scales up by a constant factor.

### D3. ified

- **英文术语:** ified
- **证据位置:** PDF p.192-193; confidence `medium`

**中文结构化表述：** “ified”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The complexity class NP consists of those computational tasks for which a correct answer can be verified in polynomial time, even if it cannot necessarily be found in polynomial time.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.192-193; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> PSPACE consists of all problems that can be solved using an amount of memory that grows at most polynomially with the size of the input.

### D5. complete

- **英文术语:** complete
- **证据位置:** PDF p.192-193; confidence `medium`

**中文结构化表述：** “complete”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These problems are said to be complete for the class in question.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.193 · `high`

$$
P \ne NP
$$

- **原始转写:** `P ̸= NP`
- **英文上下文:** to prove that P ̸= NP: this problem is widely consid-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **ver — ver-** · PDF p.193
- **ified — ified** · PDF p.193
- **found — found** · PDF p.193
- **complete — complete** · PDF p.193
- **See — See** · PDF p.193

## 展开的原书交叉引用

### R1. 欧几里得算法与连分数 (III.22)

- **对应英文:** The Euclidean Algorithm and Continued Fractions
- **图谱节点:** `concept-euclidean-algorithm`
- **出现次数:** 1
- **证据 PDF 页:** 193
> 原文在 PDF 第 193 页显式引用“欧几里得算法与连分数（III.22）”。

### R2. 计算复杂性 (IV.20)

- **对应英文:** Computational Complexity
- **图谱节点:** `field-computational-complexity`
- **出现次数:** 1
- **证据 PDF 页:** 193
> 原文在 PDF 第 193 页显式引用“计算复杂性（IV.20）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
