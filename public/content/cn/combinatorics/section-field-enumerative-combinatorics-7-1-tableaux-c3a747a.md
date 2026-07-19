---
id: section-field-enumerative-combinatorics-7-1-tableaux-c3a747a
lang: cn
name: 杨表
name_other: Tableaux
name_cn: 杨表
name_en: Tableaux
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“杨表”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“杨表”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Tableaux.” It is indexed as part of Combinatorics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- natorics
- American 数学 Monthly
- Young 杨表
- Zeitschrift für
- Wahrscheinlichkeitstheorie und Verwandte Gebiete
- 显式
- 枚举组合数学
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.18 §7.1
book_page: 561
book_page_end: 562
pdf_page: 584
pdf_page_end: 585
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 杨表
- Tableaux
- IV.18 §7.1
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- natorics
- American 数学 Monthly
- Young 杨表
- Zeitschrift für
- Wahrscheinlichkeitstheorie und Verwandte Gebiete
- 显式
- 枚举组合数学
source_synopsis_en: ''
outline: []
parent: section-field-enumerative-combinatorics-7-algebraic-combinatorics-96a2338
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4915edaebe39652e7b3b3950f4f805248753bed1c272b4610fb1088c2e18e1eb
source_character_count: 2612
content_path: cn/combinatorics/section-field-enumerative-combinatorics-7-1-tableaux-c3a747a.md
relations:
- target: section-field-enumerative-combinatorics-7-algebraic-combinatorics-96a2338
  type: belongs_to
  label: 归属
  note: “杨表”是“代数组合学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-permutation-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“杨表”显式引用“置换群（III.68）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 584
  count: 1
  evidence_en:
  - explicit bases for the irreducible representations [IV.9 §2] of the symmetric group [III.68]. For any partition λ = λ
    1 · · · λ k of n , a Young tableau of shape λ is
- target: field-representation-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“杨表”显式引用“表示论（IV.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 584
  count: 1
  evidence_en:
  - representation parametrized by λ . It follows by a result in representation theory [IV.9] known as Frobenius reciprocity
    that the same is true for all n . In other
- target: section-field-representation-theory-2-why-vector-spaces-482f10f
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“杨表”显式引用“Why Vector Spaces?（IV.9 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 584
  count: 1
  evidence_en:
  - explicit bases for the irreducible representations [IV.9 §2] of the symmetric group [III.68]. For any partition λ = λ
    1 · · · λ k of n , a Young tableau of shape λ is
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-7-1-tableaux-c3a747a
definition_count: 0
theory_statement_count: 3
formula_count: 3
concept_marker_count: 7
expanded_reference_count: 3
formula_confidence:
  high: 3
---

# 杨表

> English: **Tableaux**

## 概览

本节围绕“杨表”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.18 §7.1**
- 书中页码：**561**
- PDF 页码：**584**
- 作者：**Doron Zeilberger**
- 所属文章：**枚举与代数组合** / Enumerative and Algebraic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **代数组合学**：“杨表”是“代数组合学”之下的原文章节节点。
- **书内交叉引用** → **置换群**：原书在“杨表”中显式指向“置换群”（聚合 1 次）。
- **书内交叉引用** → **表示论**：原书在“杨表”中显式指向“表示论”（聚合 1 次）。
- **书内交叉引用** → **为什么需要向量空间？**：原书在“杨表”中显式指向“为什么需要向量空间？”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Tableaux：完整数学理论卡

> English: **Tableaux**

## 来源与覆盖

- **原书位置:** IV.18 §7.1
- **数学分支:** combinatorics
- **定义陈述:** 0
- **理论陈述:** 3
- **公式:** 3
- **概念标记:** 7
- **显式引用:** 3

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.584 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{\lambda} n!,
```

- **原始转写:** `λ= n!,`
- **英文上下文:** \sum f2 λ⊢n
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.584 · `high`

$$
z^{2} = 1.
$$

- **原始转写:** `2z = 1.`
- **英文上下文:** sin2z + cos2z = 1. American Mathematical Monthly 101:
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.584 · `high`

$$
\lambda = \lambda _{1} \cdot \cdot \cdot \lambda _{k}
$$

- **原始转写:** `λ = λ1 · · · λk`
- **英文上下文:** tition λ = λ1 · · · λk of n, a Young tableau of shape λ is
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.584-585 · `medium`

**中文导读：** 这是“Tableaux”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In other words, ∑ f 2 λ = n!, λ ⊢ n a result known as the Young-Frobenius identity.

### T2. 公式性陈述 · PDF p.584-585 · `medium`

**中文导读：** 这是“Tableaux”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A gorgeous bijective proof of this identity, which has many beautiful properties, was given by Gilbert Robinson and Craige Schensted and later extended by Donald Knuth, and is now known as the Robinson-Schensted- Knuth correspondence.

### T3. 公式性陈述 · PDF p.584-585 · `medium`

**中文导读：** 这是“Tableaux”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It inputs a permutation π = π 1 π 2 · · · π n, and outputs a pair of Young tableaux of the same shape, thereby proving the identity.


## 数学概念清单

- **natorics — natorics** · PDF p.584
- **American 数学 Monthly — American Mathematical Monthly** · PDF p.584
- **Young 杨表 — Young tableaux** · PDF p.584
- **Zeitschrift für — Zeitschrift für** · PDF p.584
- **Wahrscheinlichkeitstheorie und Verwandte Gebiete — Wahrscheinlichkeitstheorie und Verwandte Gebiete** · PDF p.584
- **显式 — explicit** · PDF p.584
- **枚举组合数学 — Enumerative Combinatorics** · PDF p.584

## 展开的原书交叉引用

### R1. 置换群 (III.68)

- **对应英文:** Permutation Groups
- **图谱节点:** `concept-permutation-groups`
- **出现次数:** 1
- **证据 PDF 页:** 584
> 原文在 PDF 第 584 页显式引用“置换群（III.68）”。

### R2. 表示论 (IV.9)

- **对应英文:** Representation Theory
- **图谱节点:** `field-representation-theory`
- **出现次数:** 1
- **证据 PDF 页:** 584
> 原文在 PDF 第 584 页显式引用“表示论（IV.9）”。

### R3. Why Vector Spaces? (IV.9 §2)

- **对应英文:** Why Vector Spaces?
- **图谱节点:** `section-field-representation-theory-2-why-vector-spaces-482f10f`
- **出现次数:** 1
- **证据 PDF 页:** 584
> 原文在 PDF 第 584 页显式引用“Why Vector Spaces?（IV.9 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
