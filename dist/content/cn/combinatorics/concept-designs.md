---
id: concept-designs
lang: cn
name: 组合设计
name_other: Designs
name_cn: 组合设计
name_en: Designs
kind: concept
kind_label: 数学概念
branch: combinatorics
branch_name: 组合数学
summary: 把元素按高度均匀的方式安排成区组的离散结构，连接编码、实验设计与有限几何。
summary_cn: 把元素按高度均匀的方式安排成区组的离散结构，连接编码、实验设计与有限几何。
summary_en: Designs is presented as a central concept associated with Combinatorics. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Peter J. Cameron
- balanced incomplete
- block 设计
- orthogonal array
- 射影 plane
- Steiner triple 系统
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
section: III.14
book_page: 172
book_page_end: 173
pdf_page: 195
pdf_page_end: 196
author: Peter J. Cameron
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#34d399'
keywords:
- 组合设计
- Designs
- III.14
- 组合数学
- Combinatorics
- Peter J. Cameron
- balanced incomplete
- block 设计
- orthogonal array
- 射影 plane
- Steiner triple 系统
source_synopsis_en: Designs is presented as a central concept associated with Combinatorics. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 5387ab5a8cabf8b2b5885ae59666467c9bb2521ebc75db841a82719339313128
source_character_count: null
content_path: cn/combinatorics/concept-designs.md
relations:
- target: branch-combinatorics
  type: belongs_to
  label: 归属
  note: 组合设计在本图中主要归入组合数学。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
math_content_version: 0.5.0
source_catalog_id: concept-designs
definition_count: 2
theory_statement_count: 1
formula_count: 5
concept_marker_count: 6
expanded_reference_count: 0
formula_confidence:
  medium: 5
---

# 组合设计

> English: **Designs**

## 概览

把元素按高度均匀的方式安排成区组的离散结构，连接编码、实验设计与有限几何。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**组合数学**
- 原书位置：**III.14**
- 书中页码：**172**
- PDF 页码：**195**
- 作者：**Peter J. Cameron**

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？

## 直接联系

- **归属** → **组合数学**：组合设计在本图中主要归入组合数学。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 组合设计：完整数学理论卡

> English: **Designs**

## 来源与覆盖

- **原书位置:** III.14
- **数学分支:** combinatorics
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 5
- **概念标记:** 6
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. block 设计

- **英文术语:** block design
- **证据位置:** PDF p.195-197; confidence `high`

**中文结构化表述：** 原文将该对象命名为“block 设计”；严格条件见英文陈述。

**原文严谨表述：**

> This arrangement is called a balanced incompleteblock design, or BIBD for short.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.195-197; confidence `medium`

**中文结构化表述：** 的充要条件为：v is congruent to 1 or 3 mod 6。

**原文严谨表述：**

> Kirkman showed that a (v, 3, 1) design exists if and only if v is congruent to 1 or 3 mod 6.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.196 · `medium`

$$
(v, 3, 1)
$$

- **原始转写:** `(v, 3, 1)`
- **英文上下文:** showed that (v, 3, 1) designs with this property exist
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.196 · `medium`

$$
t-(v, k, \lambda )
$$

- **原始转写:** `t-(v, k, λ)`
- **英文上下文:** a t-(v, k, λ) design has the property that any t points
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.196 · `medium`

$$
(7, 3, 1)
$$

- **原始转写:** `(7, 3, 1)`
- **英文上下文:** This is a (7, 3, 1) design: there are seven varieties; each
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.196 · `medium`

$$
{0, 1, 2}
$$

- **原始转写:** `{0, 1, 2}`
- **英文上下文:** in which each ordered pair of symbols from {0, 1, 2}
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.196 · `medium`

$$
(15, 3, 1)
$$

- **原始转写:** `(15, 3, 1)`
- **英文上下文:** The solution requires a (15, 3, 1) Steiner triple system
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.195-197 · `medium`

**中文导读：** 这是“组合设计”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (We noted above that (v, 3, 1) designs exist only if v is congruent to 1 or 3 mod 6.) An asymptotic existence theory developed by Richard Wilson shows that this necessary condition is sufficient for the existence of a design, apart from finitely many exceptions, for each value of k and λ.


## 数学概念清单

- **Peter J. Cameron — Peter J. Cameron** · PDF p.195
- **balanced incomplete — balanced incomplete-** · PDF p.196
- **block 设计 — block design** · PDF p.196
- **orthogonal array — orthogonal array** · PDF p.196
- **射影 plane — projective plane** · PDF p.196
- **Steiner triple 系统 — Steiner triple systems** · PDF p.196

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
