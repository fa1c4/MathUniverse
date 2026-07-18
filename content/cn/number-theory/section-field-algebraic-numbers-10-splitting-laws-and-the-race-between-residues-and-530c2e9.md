---
id: section-field-algebraic-numbers-10-splitting-laws-and-the-race-between-residues-and-530c2e9
lang: cn
name: 分裂律与二次剩余、非剩余之间的竞赛
name_other: Splitting Laws and the Race between Residues and Nonresidues
name_cn: 分裂律与二次剩余、非剩余之间的竞赛
name_en: Splitting Laws and the Race between Residues and Nonresidues
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“分裂律与二次剩余、非剩余之间的竞赛”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“分裂律与二次剩余、非剩余之间的竞赛”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Splitting Laws and the Race between Residues and Nonresidues.” It is indexed as part of Number Theory
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects: []
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.1 §10
book_page: 325
book_page_end: 325
pdf_page: 348
pdf_page_end: 348
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 分裂律与二次剩余、非剩余之间的竞赛
- Splitting Laws and the Race between Residues and Nonresidues
- IV.1 §10
- 代数数论
- Algebraic Numbers
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c1c3984ffca928d22d7dc2b018780a52970ec926c3a0bf1ada3da36a9ed0ce0a
source_character_count: 1394
content_path: cn/number-theory/section-field-algebraic-numbers-10-splitting-laws-and-the-race-between-residues-and-530c2e9.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: 归属
  note: “分裂律与二次剩余、非剩余之间的竞赛”是“代数数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“分裂律与二次剩余、非剩余之间的竞赛”显式引用“Primes in Arithmetic Progressions（IV.2 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 348
  count: 1
  evidence_en:
  - of primes less than x that split to the number that do not tends to 1. (See analytic number theory [IV.2 §4] for a further
    discussion of Dirichlet’s theorem.)
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-10-splitting-laws-and-the-race-between-residues-and-530c2e9
definition_count: 0
theory_statement_count: 2
formula_count: 0
concept_marker_count: 0
expanded_reference_count: 1
formula_confidence: {}
---

# 分裂律与二次剩余、非剩余之间的竞赛

> English: **Splitting Laws and the Race between Residues and Nonresidues**

## 概览

本节围绕“分裂律与二次剩余、非剩余之间的竞赛”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.1 §10**
- 书中页码：**325**
- PDF 页码：**348**
- 作者：**Barry Mazur**
- 所属文章：**代数数论** / Algebraic Numbers

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **代数数论**：“分裂律与二次剩余、非剩余之间的竞赛”是“代数数论”之下的原文章节节点。
- **书内交叉引用** → **算术级数中的素数**：原书在“分裂律与二次剩余、非剩余之间的竞赛”中显式指向“算术级数中的素数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Splitting Laws and the Race between Residues and Nonresidues：完整数学理论卡

> English: **Splitting Laws and the Race between Residues and Nonresidues**

## 来源与覆盖

- **原书位置:** IV.1 §10
- **数学分支:** number-theory
- **定义陈述:** 0
- **理论陈述:** 2
- **公式:** 0
- **概念标记:** 0
- **显式引用:** 1

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

本条目未检测到可稳定转写的公式。

## 定理、命题与理论陈述

### T1. 定理 · PDF p.348 · `high`

**中文导读：** 这是“Splitting Laws and the Race between Residues and Nonresidues”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> between Residues and Nonresidues The simple splitting law for ordinary prime integers p in the ring of Gaussian integers, which states that p splits if p ≡ 1 mod 4 and not if p ≡- 1 mod 4, invites us to ask how often each of these cases occurs (see figure 4). dirichlet [VI.36] proved a famous theorem that says that there are infinitely many primes in the arithmetic progression c, m + c, 2 m + c, . . . if the integers m and c are relatively prime.

### T2. 定理 · PDF p.348 · `high`

**中文导读：** 这是“Splitting Laws and the Race between Residues and Nonresidues”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (See analytic number theory [IV.2 §4] for a further discussion of Dirichlet’s theorem.) For fun, one might ask a fussier question: which type of prime less than x is actually in greater abundance, the nonsplit primes or the split ones (see figure 4)?


## 数学概念清单

未检测到独立的斜体定义标记。

## 展开的原书交叉引用

### R1. Primes in Arithmetic Progressions (IV.2 §4)

- **对应英文:** Primes in Arithmetic Progressions
- **图谱节点:** `section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611`
- **出现次数:** 1
- **证据 PDF 页:** 348
> 原文在 PDF 第 348 页显式引用“Primes in Arithmetic Progressions（IV.2 §4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
