---
id: section-field-computational-number-theory-3-factoring-composite-numbers-44cf453
lang: cn
name: 合数分解
name_other: Factoring Composite Numbers
name_cn: 合数分解
name_en: Factoring Composite Numbers
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“合数分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“合数分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_en: Within “Computational Number Theory,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Factoring Composite Numbers.” It is indexed as part of Number Theory and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects: []
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.3 §3
book_page: 353
book_page_end: 356
pdf_page: 376
pdf_page_end: 379
author: Carl Pomerance
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 合数分解
- Factoring Composite Numbers
- IV.3 §3
- 计算数论
- Computational Number Theory
source_synopsis_en: ''
outline: []
parent: field-computational-number-theory
parent_article: field-computational-number-theory
content_status: structural-paraphrase
translation_quality: curated
source_kind: section
source_sha256: e0375671862a2249a40ac9a0efb9a644dd6963fb32215b24a97b9eb7b51e8b12
source_character_count: 16516
content_path: cn/number-theory/section-field-computational-number-theory-3-factoring-composite-numbers-44cf453.md
relations:
- target: field-computational-number-theory
  type: belongs_to
  label: 归属
  note: “合数分解”是“计算数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-elliptic-curves
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“合数分解”中显式指向“椭圆曲线”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
- target: concept-euclidean-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“合数分解”中显式指向“欧几里得算法与连分数”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 376
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“合数分解”中显式指向“群”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 378
  count: 1
- target: application-cryptography
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“合数分解”中显式指向“数学与密码学”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 376
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-7-projective-geometry-137b1a2
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“合数分解”中显式指向“射影几何”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
- target: result-mordell
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“合数分解”中显式指向“曲线上的有理点与 Mordell 猜想”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
- target: result-weil
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“合数分解”中显式指向“Weil 猜想”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 379
  count: 1
---

# 合数分解

> English: **Factoring Composite Numbers**

## 概览

本节围绕“合数分解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.3 §3**
- 书中页码：**353**
- PDF 页码：**376**
- 作者：**Carl Pomerance**
- 所属文章：**计算数论** / Computational Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **计算数论**：“合数分解”是“计算数论”之下的原文章节节点。
- **书内交叉引用** → **椭圆曲线**：原书在“合数分解”中显式指向“椭圆曲线”（聚合 1 次）。
- **书内交叉引用** → **欧几里得算法与连分数**：原书在“合数分解”中显式指向“欧几里得算法与连分数”（聚合 1 次）。
- **书内交叉引用** → **群**：原书在“合数分解”中显式指向“群”（聚合 1 次）。
- **书内交叉引用** → **数学与密码学**：原书在“合数分解”中显式指向“数学与密码学”（聚合 1 次）。
- **书内交叉引用** → **射影几何**：原书在“合数分解”中显式指向“射影几何”（聚合 1 次）。
- **书内交叉引用** → **曲线上的有理点与 Mordell 猜想**：原书在“合数分解”中显式指向“曲线上的有理点与 Mordell 猜想”（聚合 1 次）。
- **书内交叉引用** → **Weil 猜想**：原书在“合数分解”中显式指向“Weil 猜想”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。
