---
id: section-field-computational-complexity-2-1-complexity-of-algorithms-d963f87
lang: cn
name: 算法复杂度
name_other: Complexity of Algorithms
name_cn: 算法复杂度
name_en: Complexity of Algorithms
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“算法复杂度”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“算法复杂度”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive
  procedures for “Complexity of Algorithms.” It is indexed as part of Computation, Algorithms & Numerics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 复杂性
- 复杂性函数
- worst
- case 复杂性
- time 复杂性
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §2.1
book_page: 578
book_page_end: 578
pdf_page: 601
pdf_page_end: 601
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 算法复杂度
- Complexity of Algorithms
- IV.20 §2.1
- 计算复杂性
- Computational Complexity
- 复杂性
- 复杂性函数
- worst
- case 复杂性
- time 复杂性
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0260d69ee6af00cc59278f9c2eb50bf61d77785b503fd0c5a234eab1c64deed8
source_character_count: 1943
content_path: cn/computation/section-field-computational-complexity-2-1-complexity-of-algorithms-d963f87.md
relations:
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: belongs_to
  label: 归属
  note: “算法复杂度”是“效率与复杂性”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-2-1-complexity-of-algorithms-d963f87
definition_count: 2
theory_statement_count: 1
formula_count: 5
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  high: 5
---

# 算法复杂度

> English: **Complexity of Algorithms**

## 概览

本节围绕“算法复杂度”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §2.1**
- 书中页码：**578**
- PDF 页码：**601**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **效率与复杂性**：“算法复杂度”是“效率与复杂性”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Complexity of Algorithms：完整数学理论卡

> English: **Complexity of Algorithms**

## 来源与覆盖

- **原书位置:** IV.20 §2.1
- **数学分支:** computation
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 5
- **概念标记:** 5
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.601; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> How can we describe mathematically what it means for a procedure to “take too long to be practical”?

### D2. 复杂性

- **英文术语:** complexity
- **证据位置:** PDF p.601; confidence `high`

**中文结构化表述：** “复杂性”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The Turing-machine formalization is particularly useful for answering questions like this, because we can say precisely what a step of a Turing-machine computation is and this allows us to give a precise definition: an algorithm is a Turing machine, and its complexity is defined to be the number of steps the machine takes before halting.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.601 · `high`

$$
t_{M} (x)
$$

- **原始转写:** `tM(x)`
- **英文上下文:** define tM(x) to be the number of steps M takes before
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.601 · `high`

$$
T_{M} :\mathbb{N} \to \mathbb{N}
$$

- **原始转写:** `TM : N →N`
- **英文上下文:** TM : N →N defined as follows. Given a positive integer
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.601 · `high`

$$
n, T_{M} (n)
$$

- **原始转写:** `n, TM(n)`
- **英文上下文:** n, TM(n) is the maximum value of tM(x) over all input
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.601 · `high`

$$
T_{M} (n)
$$

- **原始转写:** `TM(n)`
- **英文上下文:** do not look for an exact formula for TM(n): for most
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.601 · `high`

$$
s_{M} (x)
$$

- **原始转写:** `sM(x)`
- **英文上下文:** machine M and an input x, we can define sM(x) to be
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.601 · `medium`

**中文导读：** 这是“Complexity of Algorithms”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> And usually we do not look for an exact formula for T M (n) : for most purposes it is enough to have a good upper bound.


## 数学概念清单

- **复杂性 — complexity** · PDF p.601
- **复杂性函数 — complexity function** · PDF p.601
- **worst — worst-** · PDF p.601
- **case 复杂性 — case complexity** · PDF p.601
- **time 复杂性 — time complexity** · PDF p.601

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
