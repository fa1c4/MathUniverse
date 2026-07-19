---
id: section-field-computational-complexity-1-1-what-is-an-algorithm-27ff2ca
lang: cn
name: 什么是算法？
name_other: What Is an Algorithm?
name_cn: 什么是算法？
name_en: What Is an Algorithm?
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“什么是算法？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“什么是算法？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section focuses on computation, algorithms, efficiency, or constructive
  procedures for “What Is an Algorithm?.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- correctness
- simple steps
- fixed 大小
- 局部 changes
- 计算
- 算法
- Turing
- machine
- 之前
- 非
- input
- efficiently
- 搜索
- 问题
- decision 问题
- 是 valid solu
- 问题 instance的tion
- solves 搜索问题
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §1.1
book_page: 575
book_page_end: 577
pdf_page: 598
pdf_page_end: 600
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 什么是算法？
- What Is an Algorithm?
- IV.20 §1.1
- 计算复杂性
- Computational Complexity
- correctness
- simple steps
- fixed 大小
- 局部 changes
- 计算
- 算法
- Turing
- machine
- 之前
- 非
- input
- efficiently
- 搜索
- 问题
- decision 问题
- 是 valid solu
- 问题 instance的tion
- solves 搜索问题
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-1-algorithms-and-computation-d53e029
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 7a90972eaa2ec83182096bb940bb9cedaf51cbd00a3b052cc21665eea5413ec4
source_character_count: 8203
content_path: cn/computation/section-field-computational-complexity-1-1-what-is-an-algorithm-27ff2ca.md
relations:
- target: section-field-computational-complexity-1-algorithms-and-computation-d53e029
  type: belongs_to
  label: 归属
  note: “什么是算法？”是“算法与计算”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-dynamics
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“什么是算法？”显式引用“动力系统（IV.14）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 599
  count: 1
  evidence_en:
  - plex modification of the environment if they are iterated many times. (See dynamics [IV.14] for further discussion of
    this phenomenon.)
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-1-1-what-is-an-algorithm-27ff2ca
definition_count: 5
theory_statement_count: 0
formula_count: 2
concept_marker_count: 18
expanded_reference_count: 1
formula_confidence:
  high: 2
---

# 什么是算法？

> English: **What Is an Algorithm?**

## 概览

本节围绕“什么是算法？”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §1.1**
- 书中页码：**575**
- PDF 页码：**598**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **算法与计算**：“什么是算法？”是“算法与计算”之下的原文章节节点。
- **书内交叉引用** → **动力系统**：原书在“什么是算法？”中显式指向“动力系统”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# What Is an Algorithm?：完整数学理论卡

> English: **What Is an Algorithm?**

## 来源与覆盖

- **原书位置:** IV.20 §1.1
- **数学分支:** computation
- **定义陈述:** 5
- **理论陈述:** 0
- **公式:** 2
- **概念标记:** 18
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.598-600; confidence `medium`

**中文结构化表述：** 的充要条件为：the answer to all these questions is no。

**原文严谨表述：**

> If N is composite, then it has a factor between √ 2 and N, so it is prime if and only if the answer to all these questions is no.

### D2. simple steps

- **英文术语:** simple steps
- **证据位置:** PDF p.598-600; confidence `medium`

**中文结构化表述：** “simple steps”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> There is also a third, more subtle, condition, which goes to the heart of what is meant by the word “algorithm.” It is that it should consist of simple steps.

### D3. 非

- **英文术语:** not
- **证据位置:** PDF p.598-600; confidence `medium`

**中文结构化表述：** 非 的充要条件为：it does not.” The problem with this is that we cannot see, just like that, whether N has nontrivial factors。

**原文严谨表述：**

> This is needed in order to rule out ridiculous “procedures” such as, “See whether N has any nontrivial factors; declare N to be prime if and only if it does not.” The problem with this is that we cannot see, just like that, whether N has nontrivial factors.

### D4. 计算

- **英文术语:** computation
- **证据位置:** PDF p.598-600; confidence `medium`

**中文结构化表述：** “计算”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (This rule will typically have some internal structure, such as a list of simpler rules together with specifications of the circumstances under which they should be applied.) In general, this is what we mean by a computation : it modifies an environment by means of repeated applications of a fixed rule.

### D5. machine

- **英文术语:** machine
- **证据位置:** PDF p.598-600; confidence `medium`

**中文结构化表述：** “machine”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For this reason we can define a very simple “environment” for a Turing machine: it is a “tape,” infinitely long in both directions, that consists of a row of “cells,” each of which contains either a 0 or a 1.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.600 · `high`

$$
(x, y) \in R
$$

- **原始转写:** `(x, y) ∈R`
- **英文上下文:** common notation for the same thing is (x, y) ∈R.) For
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.600 · `high`

$$
f_{M} (x)
$$

- **原始转写:** `fM(x)`
- **英文上下文:** we say that M solves the search problem R if fM(x) is
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **correctness — correctness** · PDF p.599
- **simple steps — simple steps** · PDF p.599
- **fixed 大小 — fixed size** · PDF p.599
- **局部 changes — local changes** · PDF p.599
- **计算 — computation** · PDF p.599
- **算法 — algorithm** · PDF p.599
- **Turing — Turing** · PDF p.599
- **machine — machine** · PDF p.599
- **之前 — before** · PDF p.599
- **非 — not** · PDF p.600
- **input — input** · PDF p.600
- **efficiently — efficiently** · PDF p.600
- **搜索 — search** · PDF p.600
- **问题 — problems** · PDF p.600
- **decision 问题 — decision problems** · PDF p.600
- **是 valid solu — is a valid solu-** · PDF p.600
- **问题 instance的tion — tion of problem instance** · PDF p.600
- **solves 搜索问题 — solves the search problem** · PDF p.600

## 展开的原书交叉引用

### R1. 动力系统 (IV.14)

- **对应英文:** Dynamics
- **图谱节点:** `field-dynamics`
- **出现次数:** 1
- **证据 PDF 页:** 599
> 原文在 PDF 第 599 页显式引用“动力系统（IV.14）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
