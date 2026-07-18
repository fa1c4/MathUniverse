---
id: result-p-vs-np
lang: cn
name: P 与 NP 问题
name_other: P versus NP Problem
name_cn: P 与 NP 问题
name_en: P versus NP Problem
kind: problem
kind_label: 问题
branch: computation
branch_name: 计算、算法与数值
summary: 询问所有可快速验证的问题是否也都能快速求解。
summary_cn: 询问所有可快速验证的问题是否也都能快速求解。
summary_en: This result entry situates P versus NP Problem in its mathematical setting. It records whether the item is a theorem,
  conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects: []
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
section: V.24
book_page: 713
book_page_end: 714
pdf_page: 736
pdf_page_end: 737
author: null
status: 开放问题
status_cn: 开放问题
status_en: Open problem
level: 3
value: 5.5
color: '#8b5cf6'
keywords:
- P 与 NP 问题
- P versus NP Problem
- V.24
- 计算、算法与数值
- Computation, Algorithms & Numerics
source_synopsis_en: This result entry situates P versus NP Problem in its mathematical setting. It records whether the item
  is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 259c149dc8c1eef5a4eb9f7eec926539607b7a139442f51cd5e3742c332cc038
source_character_count: null
content_path: cn/computation/result-p-vs-np.md
relations:
- target: branch-computation
  type: belongs_to
  label: 归属
  note: P 与 NP 问题主要属于计算、算法与数值。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: core-algorithm
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: field-computational-complexity
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-complexity-classes
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: field-computational-complexity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“P 与 NP 问题”显式引用“计算复杂性（IV.20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 737
  count: 1
  evidence_en:
  - and NP really are distinct. For a detailed discussion of the problem, see computational complexity [IV.20]. V.25
- target: concept-complexity-classes
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“P 与 NP 问题”显式引用“计算复杂性类（III.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 736
  count: 1
  evidence_en:
  - 'of mathematics. P and NP are two of the most basic computational complexity classes [III.10]: P is the class of all computational
    tasks that can be performed'
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“P 与 NP 问题”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 736
  count: 1
  evidence_en:
  - 'metical operations). An example of the latter is searching in a graph [III.34] with n vertices for a set of m vertices,
    any two of which are joined by an edge: if you'
math_content_version: 0.5.0
source_catalog_id: result-p-vs-np
definition_count: 0
theory_statement_count: 0
formula_count: 0
concept_marker_count: 0
expanded_reference_count: 3
formula_confidence: {}
---

# P 与 NP 问题

> English: **P versus NP Problem**

## 概览

询问所有可快速验证的问题是否也都能快速求解。

## 知识地图坐标

- 类型：**问题**
- 分支：**计算、算法与数值**
- 原书位置：**V.24**
- 书中页码：**713**
- PDF 页码：**736**

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？

## 直接联系

- **归属** → **计算、算法与数值**：P 与 NP 问题主要属于计算、算法与数值。
- **定理/问题涉及** → **算法**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **计算复杂性**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **计算复杂性类**：该定理、猜想或问题直接涉及这一对象或分支。
- **书内交叉引用** → **计算复杂性**：原书在“P 与 NP 问题”中显式指向“计算复杂性”（聚合 1 次）。
- **书内交叉引用** → **计算复杂性类**：原书在“P 与 NP 问题”中显式指向“计算复杂性类”（聚合 1 次）。
- **书内交叉引用** → **图**：原书在“P 与 NP 问题”中显式指向“图”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# P 与 NP 问题：完整数学理论卡

> English: **The P versus NP Problem**

## 来源与覆盖

- **原书位置:** V.24
- **数学分支:** computation
- **定义陈述:** 0
- **理论陈述:** 0
- **公式:** 0
- **概念标记:** 0
- **显式引用:** 3

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

未检测到独立的斜体定义标记。

## 展开的原书交叉引用

### R1. 计算复杂性类 (III.10)

- **对应英文:** Computational Complexity Classes
- **图谱节点:** `concept-complexity-classes`
- **出现次数:** 1
- **证据 PDF 页:** 736
> 原文在 PDF 第 736 页显式引用“计算复杂性类（III.10）”。

### R2. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 736
> 原文在 PDF 第 736 页显式引用“图（III.34）”。

### R3. 计算复杂性 (IV.20)

- **对应英文:** Computational Complexity
- **图谱节点:** `field-computational-complexity`
- **出现次数:** 1
- **证据 PDF 页:** 737
> 原文在 PDF 第 737 页显式引用“计算复杂性（IV.20）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
