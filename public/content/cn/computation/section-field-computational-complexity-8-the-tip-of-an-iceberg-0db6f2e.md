---
id: section-field-computational-complexity-8-the-tip-of-an-iceberg-0db6f2e
lang: cn
name: 冰山一角
name_other: The Tip of an Iceberg
name_cn: 冰山一角
name_en: The Tip of an Iceberg
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“冰山一角”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“冰山一角”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Tip of an Iceberg.” It is indexed as part of Computation, Algorithms & Numerics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- always
- 精确
- average-case 复
- ity
- efficiently sampled
- running time
- work 空间
- Distributed Computing：Fun
- damentals，Simulations与Advanced 主题
- time
- European的Bulletin
- 理论计算机科学的Association
- Theoretical 计算机 Sci的Handbook
- distributed com
- ence
- 算法与复杂性
- puting
- On-line 计算与
- Competitive 分析
- Computers与
- NP 完全性的Intractability：Guide 理论
- 通信复
- 计算上的Electronic Colloquium
- 复杂性
- 伪随机性
- 工具
- 应用
- 计算 learning 理论
- spective
- online
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §8
book_page: 602
book_page_end: 603
pdf_page: 625
pdf_page_end: 626
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 冰山一角
- The Tip of an Iceberg
- IV.20 §8
- 计算复杂性
- Computational Complexity
- always
- 精确
- average-case 复
- ity
- efficiently sampled
- running time
- work 空间
- Distributed Computing：Fun
- damentals，Simulations与Advanced 主题
- time
- European的Bulletin
- 理论计算机科学的Association
- Theoretical 计算机 Sci的Handbook
- distributed com
- ence
- 算法与复杂性
- puting
- On-line 计算与
- Competitive 分析
- Computers与
- NP 完全性的Intractability：Guide 理论
- 通信复
- 计算上的Electronic Colloquium
- 复杂性
- 伪随机性
- 工具
- 应用
- 计算 learning 理论
- spective
- online
- NP的近似算法
- Hard 问题
source_synopsis_en: ''
outline: []
parent: field-computational-complexity
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 060eddffd452a4a1bab5f6a544850536bae791edde22e356096883f8683ca8d3
source_character_count: 3567
content_path: cn/computation/section-field-computational-complexity-8-the-tip-of-an-iceberg-0db6f2e.md
relations:
- target: field-computational-complexity
  type: belongs_to
  label: 归属
  note: “冰山一角”是“计算复杂性”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: application-algorithm-design
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“冰山一角”显式引用“算法设计的数学（VII.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 626
  count: 1
  evidence_en:
  - (see Hochbaum (1996) and the mathematics of algorithm design [VII.5]). For decision problems, we might ask how close the
    input is (again in some natural met-
- target: concept-metric-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“冰山一角”显式引用“度量空间（III.56）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 626
  count: 1
  evidence_en:
  - For search problems, we may be satisfied with a solution that is close in some metric [III.56] to being valid (see Hochbaum
    (1996) and the mathematics of algo-
- target: concept-quantum-computation
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“冰山一角”显式引用“量子计算（III.74）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 626
  count: 1
  evidence_en:
  - and El-Yaniv 1998). Finally, quantum computation [III.74] investigates the possibility of using quantum mechanics to speed
    up computation (see Kitaev et al.
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-8-the-tip-of-an-iceberg-0db6f2e
definition_count: 1
theory_statement_count: 0
formula_count: 0
concept_marker_count: 32
expanded_reference_count: 3
formula_confidence: {}
---

# 冰山一角

> English: **The Tip of an Iceberg**

## 概览

本节围绕“冰山一角”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §8**
- 书中页码：**602**
- PDF 页码：**625**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **计算复杂性**：“冰山一角”是“计算复杂性”之下的原文章节节点。
- **书内交叉引用** → **算法设计的数学**：原书在“冰山一角”中显式指向“算法设计的数学”（聚合 1 次）。
- **书内交叉引用** → **度量空间**：原书在“冰山一角”中显式指向“度量空间”（聚合 1 次）。
- **书内交叉引用** → **量子计算**：原书在“冰山一角”中显式指向“量子计算”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Tip of an Iceberg：完整数学理论卡

> English: **The Tip of an Iceberg**

## 来源与覆盖

- **原书位置:** IV.20 §8
- **数学分支:** computation
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 0
- **概念标记:** 32
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.625-626; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This can mean many things, and the best notion of approximation varies from context to context.


## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **always — always** · PDF p.625
- **精确 — exact** · PDF p.625
- **average-case 复 — average-case complex-** · PDF p.626
- **ity — ity** · PDF p.626
- **efficiently sampled — efficiently sampled** · PDF p.626
- **running time — running time** · PDF p.626
- **work 空间 — work space** · PDF p.626
- **Distributed Computing：Fun — Distributed Computing: Fun-** · PDF p.626
- **damentals，Simulations与Advanced 主题 — damentals, Simulations and Advanced Topics** · PDF p.626
- **time — time** · PDF p.626
- **European的Bulletin — Bulletin of the European** · PDF p.626
- **理论计算机科学的Association — Association for Theoretical Computer Science** · PDF p.626
- **Theoretical 计算机 Sci的Handbook — Handbook of Theoretical Computer Sci-** · PDF p.626
- **distributed com — distributed com-** · PDF p.626
- **ence — ence** · PDF p.626
- **算法与复杂性 — Algorithms and Complexity** · PDF p.626
- **puting — puting** · PDF p.626
- **On-line 计算与 — On-line Computation and** · PDF p.626
- **Competitive 分析 — Competitive Analysis** · PDF p.626
- **Computers与 — Computers and** · PDF p.626
- **NP 完全性的Intractability：Guide 理论 — Intractability: A Guide to the Theory of NP-Completeness** · PDF p.626
- **通信复 — communication complex-** · PDF p.626
- **计算上的Electronic Colloquium — Electronic Colloquium on Computational** · PDF p.626
- **复杂性 — Complexity** · PDF p.626
- **伪随机性 — Pseudorandomness** · PDF p.626
- **工具 — Tools** · PDF p.626
- **应用 — Applications** · PDF p.626
- **计算 learning 理论 — computational learning theory** · PDF p.626
- **spective — spective** · PDF p.626
- **online — online** · PDF p.626
- **NP的近似算法 — Approximation Algorithms for NP-** · PDF p.626
- **Hard 问题 — Hard Problems** · PDF p.626

## 展开的原书交叉引用

### R1. 度量空间 (III.56)

- **对应英文:** Metric Spaces
- **图谱节点:** `concept-metric-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 626
> 原文在 PDF 第 626 页显式引用“度量空间（III.56）”。

### R2. 量子计算 (III.74)

- **对应英文:** Quantum Computation
- **图谱节点:** `concept-quantum-computation`
- **出现次数:** 1
- **证据 PDF 页:** 626
> 原文在 PDF 第 626 页显式引用“量子计算（III.74）”。

### R3. 算法设计的数学 (VII.5)

- **对应英文:** The Mathematics of Algorithm Design
- **图谱节点:** `application-algorithm-design`
- **出现次数:** 1
- **证据 PDF 页:** 626
> 原文在 PDF 第 626 页显式引用“算法设计的数学（VII.5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
