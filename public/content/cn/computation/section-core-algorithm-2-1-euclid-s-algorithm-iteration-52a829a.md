---
id: section-core-algorithm-2-1-euclid-s-algorithm-iteration-52a829a
lang: cn
name: 欧几里得算法：迭代
name_other: 'Euclid’s Algorithm: Iteration'
name_cn: 欧几里得算法：迭代
name_en: 'Euclid’s Algorithm: Iteration'
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“欧几里得算法：迭代”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“欧几里得算法：迭代”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。
summary_en: 'Within “Algorithms,” this section focuses on computation, algorithms, efficiency, or constructive procedures
  for “Euclid’s Algorithm: Iteration.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects: []
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: II.4 §2.1
book_page: 107
book_page_end: 108
pdf_page: 130
pdf_page_end: 131
author: Jean-Luc Chabert
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 欧几里得算法：迭代
- 'Euclid’s Algorithm: Iteration'
- II.4 §2.1
- 算法的发展
- Algorithms
source_synopsis_en: ''
outline: []
parent: section-core-algorithm-2-three-historical-examples-712c042
parent_article: history-algorithms
content_status: structural-paraphrase
translation_quality: curated
source_kind: section
source_sha256: fd30be8044e380c83f83c96e014d84b2d1d9f8842f9d04e98f9df65d73f7d546
source_character_count: 6526
content_path: cn/computation/section-core-algorithm-2-1-euclid-s-algorithm-iteration-52a829a.md
relations:
- target: section-core-algorithm-2-three-historical-examples-712c042
  type: belongs_to
  label: 归属
  note: “欧几里得算法：迭代”是“三个历史实例”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“欧几里得算法：迭代”中显式指向“效率与复杂性”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 131
  count: 1
- target: concept-euclidean-algorithm
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“欧几里得算法：迭代”中显式指向“欧几里得算法与连分数”（聚合 2 次）。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 130
  - 131
  count: 2
- target: section-concept-rings-ideals-modules-1-rings-f9476d9
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“欧几里得算法：迭代”中显式指向“环”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 131
  count: 1
---

# 欧几里得算法：迭代

> English: **Euclid’s Algorithm: Iteration**

## 概览

本节围绕“欧几里得算法：迭代”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法的发展”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**II.4 §2.1**
- 书中页码：**107**
- PDF 页码：**130**
- 作者：**Jean-Luc Chabert**
- 所属文章：**算法的发展** / Algorithms

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **三个历史实例**：“欧几里得算法：迭代”是“三个历史实例”之下的原文章节节点。
- **书内交叉引用** → **效率与复杂性**：原书在“欧几里得算法：迭代”中显式指向“效率与复杂性”（聚合 1 次）。
- **书内交叉引用** → **欧几里得算法与连分数**：原书在“欧几里得算法：迭代”中显式指向“欧几里得算法与连分数”（聚合 2 次）。
- **书内交叉引用** → **环**：原书在“欧几里得算法：迭代”中显式指向“环”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。
