---
id: section-field-computational-complexity-3-4-np-versus-co-np-4c4e9a5
lang: cn
name: NP 与 coNP
name_other: NP versus co NP
name_cn: NP 与 coNP
name_en: NP versus co NP
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“NP 与 coNP”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“NP 与 coNP”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “NP versus co NP.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- complements
- 非
- nonmembership
- cannot
- inconsistent
- 'no'
- empty
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §3.4
book_page: 582
book_page_end: 582
pdf_page: 605
pdf_page_end: 605
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- NP 与 coNP
- NP versus co NP
- IV.20 §3.4
- 计算复杂性
- Computational Complexity
- complements
- 非
- nonmembership
- cannot
- inconsistent
- 'no'
- empty
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b3b345143a9488c10d68efd05b8d1c8bba34d66cab1ee89808926f767f02883a
source_character_count: 2641
content_path: cn/computation/section-field-computational-complexity-3-4-np-versus-co-np-4c4e9a5.md
relations:
- target: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
  type: belongs_to
  label: 归属
  note: “NP 与 coNP”是“P 与 NP 问题”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-duality
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“NP 与 coNP”显式引用“对偶性（III.19）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 605
  count: 1
  evidence_en:
  - the regions). Indeed, only when rare extra mathematical structure is available, such as duality [III.19] theorems or complete
    systems of invariants, are we able to
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-3-4-np-versus-co-np-4c4e9a5
definition_count: 1
theory_statement_count: 2
formula_count: 2
concept_marker_count: 7
expanded_reference_count: 1
formula_confidence:
  high: 2
---

# NP 与 coNP

> English: **NP versus co NP**

## 概览

本节围绕“NP 与 coNP”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §3.4**
- 书中页码：**582**
- PDF 页码：**605**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **P 与 NP 问题**：“NP 与 coNP”是“P 与 NP 问题”之下的原文章节节点。
- **书内交叉引用** → **对偶性**：原书在“NP 与 coNP”中显式指向“对偶性”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# NP versus co NP：完整数学理论卡

> English: **NP versus co NP**

## 来源与覆盖

- **原书位置:** IV.20 §3.4
- **数学分支:** computation
- **定义陈述:** 1
- **理论陈述:** 2
- **公式:** 2
- **概念标记:** 7
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.605; confidence `medium`

**中文结构化表述：** 的充要条件为：there is an integer a < p such that a p - 1 ≡ 1 (mod p) and a r ̸≡ 1 whenever r is a factor of p - 1。

**原文严谨表述：**

> To prove this, one uses the following fact from elementary number theory: p is prime if and only if there is an integer a < p such that a p - 1 ≡ 1 (mod p) and a r ̸≡ 1 whenever r is a factor of p - 1.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.605 · `high`

$$
a^{r} \not\equiv
$$

- **原始转写:** `ar̸≡`
- **英文上下文:** such that ap-1≡1 (mod p) and ar̸≡1 whenever r is
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.605 · `high`

$$
a^{p - 1} \equiv
$$

- **原始转写:** `ap-1≡`
- **英文上下文:** such that ap-1≡1 (mod p) and ar̸≡1 whenever r is
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.605 · `high`

**中文导读：** 这是“NP versus co NP”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So another big conjecture is that NP is not equal to co NP.

### T2. 猜想 · PDF p.605 · `high`

**中文导读：** 这是“NP versus co NP”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The section on proof complexity (section 5.3) looks further at this conjecture and at attempts to resolve it.


## 数学概念清单

- **complements — complements** · PDF p.605
- **非 — not** · PDF p.605
- **nonmembership — nonmembership** · PDF p.605
- **cannot — cannot** · PDF p.605
- **inconsistent — inconsistent** · PDF p.605
- **no — no** · PDF p.605
- **empty — empty** · PDF p.605

## 展开的原书交叉引用

### R1. 对偶性 (III.19)

- **对应英文:** Duality
- **图谱节点:** `concept-duality`
- **出现次数:** 1
- **证据 PDF 页:** 605
> 原文在 PDF 第 605 页显式引用“对偶性（III.19）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
