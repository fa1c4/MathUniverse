---
id: section-field-extremal-combinatorics-3-3-proving-deterministic-theorems-5bf14ba
lang: cn
name: 证明确定性定理
name_other: Proving Deterministic Theorems
name_cn: 证明确定性定理
name_en: Proving Deterministic Theorems
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“证明确定性定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“证明确定性定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。
summary_en: Within “Extremal and Probabilistic Combinatorics,” this section situates a major result or conjecture and its
  role in the surrounding theory for “Proving Deterministic Theorems.” It is indexed as part of Combinatorics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- multicolored
- Lovász 局部 lemma
- choosable
- choice 数
- discrepancy 理论
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.19 §3.3
book_page: 574
book_page_end: 574
pdf_page: 597
pdf_page_end: 597
author: Noga Alon and Michael Krivelevich
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#34d399'
keywords:
- 证明确定性定理
- Proving Deterministic Theorems
- IV.19 §3.3
- 极值与概率组合
- Extremal and Probabilistic Combinatorics
- multicolored
- Lovász 局部 lemma
- choosable
- choice 数
- discrepancy 理论
source_synopsis_en: ''
outline: []
parent: section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1
parent_article: field-extremal-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: af256ddf30045e86d2bcfbcc1ad6eae573f55d3e6fd59b8e7bd1fc6e209f6216
source_character_count: 3545
content_path: cn/combinatorics/section-field-extremal-combinatorics-3-3-proving-deterministic-theorems-5bf14ba.md
relations:
- target: section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1
  type: belongs_to
  label: 归属
  note: “证明确定性定理”是“概率组合学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-extremal-combinatorics-3-3-proving-deterministic-theorems-5bf14ba
definition_count: 2
theory_statement_count: 4
formula_count: 1
concept_marker_count: 5
expanded_reference_count: 0
formula_confidence:
  high: 1
---

# 证明确定性定理

> English: **Proving Deterministic Theorems**

## 概览

本节围绕“证明确定性定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“极值与概率组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.19 §3.3**
- 书中页码：**574**
- PDF 页码：**597**
- 作者：**Noga Alon and Michael Krivelevich**
- 所属文章：**极值与概率组合** / Extremal and Probabilistic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **概率组合学**：“证明确定性定理”是“概率组合学”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Proving Deterministic Theorems：完整数学理论卡

> English: **Proving Deterministic Theorems**

## 来源与覆盖

- **原书位置:** IV.19 §3.3
- **数学分支:** combinatorics
- **定义陈述:** 2
- **理论陈述:** 4
- **公式:** 1
- **概念标记:** 5
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. choice 数

- **英文术语:** choice number
- **证据位置:** PDF p.597; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“choice 数”： you can always do so, no matter what the lists are, then G is called k - choosable, and the smallest k for which G is k -choosable is called the choice number ch (G) 。

**原文严谨表述：**

> If you can always do so, no matter what the lists are, then G is called k - choosable, and the smallest k for which G is k -choosable is called the choice number ch (G).

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.597; confidence `medium`

**中文结构化表述：** 的充要条件为：the distance between them is 1。

**原文严谨表述：**

> Its vertices are all the points in the plane, with two vertices joined by an edge if and only if the distance between them is 1.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.597 · `high`

$$
cn^{3 / 2}
$$

- **原始转写:** `cn3/2`
- **英文上下文:** cn3/2, for some absolute constant c > 0. This problem
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.597 · `high`

**中文导读：** 这是“Proving Deterministic Theorems”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This conjecture was proved by Erd˝os and Lovász.

### T2. 引理 · PDF p.597 · `medium`

**中文导读：** 这是“Proving Deterministic Theorems”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof is probabilistic, and applies a tool called the Lovász local lemma, which, unlike many probabilistic techniques, allows one to show that certain events hold with nonzero probability even when this probability is extremely small.

### T3. 引理 · PDF p.597 · `medium`

**中文导读：** 这是“Proving Deterministic Theorems”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The assertion of this lemma, which has numerous additional applications, is, roughly, that for any finite collection of “nearly independent” low-probability events, there is a positive probability that none of the events holds.

### T4. 猜想 · PDF p.597 · `high`

**中文导读：** 这是“Proving Deterministic Theorems”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Note that the statement of Straus’s conjecture has nothing to do with probability, and yet its proof relies on probabilistic arguments.


## 数学概念清单

- **multicolored — multicolored** · PDF p.597
- **Lovász 局部 lemma — Lovász local lemma** · PDF p.597
- **choosable — choosable** · PDF p.597
- **choice 数 — choice number** · PDF p.597
- **discrepancy 理论 — discrepancy theory** · PDF p.597

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
