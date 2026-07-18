---
id: section-field-computational-complexity-5-1-boolean-circuit-complexity-bc06d07
lang: cn
name: 布尔电路复杂性
name_other: Boolean Circuit Complexity
name_cn: 布尔电路复杂性
name_en: Boolean Circuit Complexity
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“布尔电路复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“布尔电路复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Boolean Circuit Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects: []
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §5.1
book_page: 584
book_page_end: 589
pdf_page: 607
pdf_page_end: 612
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 布尔电路复杂性
- Boolean Circuit Complexity
- IV.20 §5.1
- 计算复杂性
- Computational Complexity
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-5-lower-bounds-94141b4
parent_article: field-computational-complexity
content_status: structural-paraphrase
translation_quality: curated
source_kind: section
source_sha256: db7baf4a9ec62419521103506e08378c1fa8f7e538d2a23ec8f281b8f16de1ad
source_character_count: 23775
content_path: cn/computation/section-field-computational-complexity-5-1-boolean-circuit-complexity-bc06d07.md
relations:
- target: section-field-computational-complexity-5-lower-bounds-94141b4
  type: belongs_to
  label: 归属
  note: “布尔电路复杂性”是“下界”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-fft
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“布尔电路复杂性”中显式指向“快速傅里叶变换”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 609
  count: 1
- target: concept-peano-axioms
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“布尔电路复杂性”中显式指向“皮亚诺公理”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
- target: result-pnt-rh
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“布尔电路复杂性”中显式指向“素数定理与黎曼猜想”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
- target: section-field-set-theory-3-1-the-axioms-of-zfc-6009b14
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“布尔电路复杂性”中显式指向“ZFC 公理”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
---

# 布尔电路复杂性

> English: **Boolean Circuit Complexity**

## 概览

本节围绕“布尔电路复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §5.1**
- 书中页码：**584**
- PDF 页码：**607**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **下界**：“布尔电路复杂性”是“下界”之下的原文章节节点。
- **书内交叉引用** → **快速傅里叶变换**：原书在“布尔电路复杂性”中显式指向“快速傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **皮亚诺公理**：原书在“布尔电路复杂性”中显式指向“皮亚诺公理”（聚合 1 次）。
- **书内交叉引用** → **素数定理与黎曼猜想**：原书在“布尔电路复杂性”中显式指向“素数定理与黎曼猜想”（聚合 1 次）。
- **书内交叉引用** → **ZFC 公理**：原书在“布尔电路复杂性”中显式指向“ZFC 公理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。
