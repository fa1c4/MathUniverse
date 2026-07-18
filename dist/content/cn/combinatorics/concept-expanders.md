---
id: concept-expanders
lang: cn
name: 扩展图
name_other: Expanders
name_cn: 扩展图
name_en: Expanders
kind: concept
kind_label: 数学概念
branch: combinatorics
branch_name: 组合数学
summary: 度数稀疏却具有强连通与谱扩张性质的图，在算法、编码和群论中非常重要。
summary_cn: 度数稀疏却具有强连通与谱扩张性质的图，在算法、编码和群论中非常重要。
summary_en: Expanders is presented as a central concept associated with Combinatorics. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects: []
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
section: III.24
book_page: 196
book_page_end: 199
pdf_page: 219
pdf_page_end: 222
author: Avi Wigderson
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#34d399'
keywords:
- 扩展图
- Expanders
- III.24
- 组合数学
- Combinatorics
source_synopsis_en: Expanders is presented as a central concept associated with Combinatorics. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: The Basic Definition
  title_cn: 基本定义
  pdf_page: 219
  book_page: 196
- number: '2'
  title_en: The Existence of Expanders
  title_cn: 扩展图的存在性
  pdf_page: 220
  book_page: 197
- number: '3'
  title_en: Expanders and Eigenvalues
  title_cn: 扩展图与特征值
  pdf_page: 221
  book_page: 198
- number: '4'
  title_en: Applications of Expanders
  title_cn: 扩展图的应用
  pdf_page: 221
  book_page: 198
parent: null
parent_article: null
content_status: curated-article-synopsis
translation_quality: curated
source_kind: null
source_sha256: 94cf6408064f0842dd74f324accd938987272f8a0812eb2dcbeada8e682b1c68
source_character_count: null
content_path: cn/combinatorics/concept-expanders.md
relations:
- target: branch-combinatorics
  type: belongs_to
  label: 归属
  note: 扩展图在本图中主要归入组合数学。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-extremal-combinatorics
  type: constructed_by
  label: 可由其构造
  note: 概率方法是构造和证明扩展图存在性的主要手段之一。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: field-computational-complexity
  type: used_by
  label: 被使用
  note: 扩展图用于去随机化、复杂性与近似算法。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-field-computational-complexity-2-efficiency-and-complexity-6dcd541
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“扩展图”中显式指向“效率与复杂性”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“扩展图”中显式指向“特征值与特征向量”（聚合 2 次）。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 221
  count: 2
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“扩展图”中显式指向“图”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 219
  count: 1
- target: field-harmonic-analysis
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“扩展图”中显式指向“调和分析”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
- target: section-field-operator-algebras-4-4-k-theory-2b5f379
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“扩展图”中显式指向“K-理论”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
- target: section-field-extremal-combinatorics-3-probabilistic-combinatorics-234d8d1
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“扩展图”中显式指向“概率组合学”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
- target: concept-probability-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“扩展图”中显式指向“概率分布”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
- target: application-information-transmission
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“扩展图”中显式指向“可靠信息传输”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 222
  count: 1
- target: field-representation-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“扩展图”中显式指向“表示论”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 220
  count: 1
- target: section-field-computational-complexity-3-the-p-versus-np-question-013dc38
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“扩展图”中显式指向“P 与 NP 问题”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 221
  count: 1
---

# 扩展图

> English: **Expanders**

## 概览

度数稀疏却具有强连通与谱扩张性质的图，在算法、编码和群论中非常重要。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**组合数学**
- 原书位置：**III.24**
- 书中页码：**196**
- PDF 页码：**219**
- 作者：**Avi Wigderson**

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？

## 原文章节结构

- **1 基本定义** （PDF p.219）
- **2 扩展图的存在性** （PDF p.220）
- **3 扩展图与特征值** （PDF p.221）
- **4 扩展图的应用** （PDF p.221）

## 直接联系

- **归属** → **组合数学**：扩展图在本图中主要归入组合数学。
- **可由其构造** → **极值与概率组合**：概率方法是构造和证明扩展图存在性的主要手段之一。
- **被使用** → **计算复杂性**：扩展图用于去随机化、复杂性与近似算法。
- **书内交叉引用** → **效率与复杂性**：原书在“扩展图”中显式指向“效率与复杂性”（聚合 1 次）。
- **书内交叉引用** → **特征值与特征向量**：原书在“扩展图”中显式指向“特征值与特征向量”（聚合 2 次）。
- **书内交叉引用** → **图**：原书在“扩展图”中显式指向“图”（聚合 1 次）。
- **书内交叉引用** → **调和分析**：原书在“扩展图”中显式指向“调和分析”（聚合 1 次）。
- **书内交叉引用** → **K-理论**：原书在“扩展图”中显式指向“K-理论”（聚合 1 次）。
- **书内交叉引用** → **概率组合学**：原书在“扩展图”中显式指向“概率组合学”（聚合 1 次）。
- **书内交叉引用** → **概率分布**：原书在“扩展图”中显式指向“概率分布”（聚合 1 次）。
- **书内交叉引用** → **可靠信息传输**：原书在“扩展图”中显式指向“可靠信息传输”（聚合 1 次）。
- **书内交叉引用** → **表示论**：原书在“扩展图”中显式指向“表示论”（聚合 1 次）。
- **书内交叉引用** → **P 与 NP 问题**：原书在“扩展图”中显式指向“P 与 NP 问题”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。
