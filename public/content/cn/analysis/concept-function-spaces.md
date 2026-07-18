---
id: concept-function-spaces
lang: cn
name: 函数空间
name_other: Function Spaces
name_cn: 函数空间
name_en: Function Spaces
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 把函数视作向量或点，并用范数、内积和光滑性组织它们。
summary_cn: 把函数视作向量或点，并用范数、内积和光滑性组织它们。
summary_en: Function Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects: []
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.29
book_page: 210
book_page_end: 213
pdf_page: 233
pdf_page_end: 236
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 函数空间
- Function Spaces
- III.29
- 分析
- Analysis
source_synopsis_en: Function Spaces is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: What Is a Function Space?
  title_cn: 什么是函数空间？
  pdf_page: 233
  book_page: 210
- number: '2'
  title_en: Examples of Function Spaces
  title_cn: 函数空间的例子
  pdf_page: 233
  book_page: 210
- number: '3'
  title_en: Properties of Function Spaces
  title_cn: 函数空间的性质
  pdf_page: 235
  book_page: 212
parent: null
parent_article: null
content_status: curated-article-synopsis
translation_quality: curated
source_kind: null
source_sha256: 2817fc230ac0e64153ba2b34d49d276acee4d6a3244245c222518697c240ea55
source_character_count: null
content_path: cn/analysis/concept-function-spaces.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 函数空间在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-distributions
  type: prerequisite
  label: 先修
  note: 理解后者通常需要先掌握前者的核心思想。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-variational-methods
  type: prerequisite
  label: 先修
  note: 理解后者通常需要先掌握前者的核心思想。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-compactness
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“函数空间”中显式指向“紧致性与紧化”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“函数空间”中显式指向“连续性”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
- target: concept-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“函数空间”中显式指向“广义函数”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
- target: concept-duality
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“函数空间”中显式指向“对偶性”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 235
  count: 1
- target: field-high-dimensional-geometry
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“函数空间”中显式指向“高维几何及其概率类比”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 233
  count: 1
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“函数空间”中显式指向“希尔伯特空间”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“函数空间”中显式指向“赋范空间与巴拿赫空间”（聚合 2 次）。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 233
  count: 2
---

# 函数空间

> English: **Function Spaces**

## 概览

把函数视作向量或点，并用范数、内积和光滑性组织它们。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.29**
- 书中页码：**210**
- PDF 页码：**233**
- 作者：**Terence Tao**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 原文章节结构

- **1 什么是函数空间？** （PDF p.233）
- **2 函数空间的例子** （PDF p.233）
- **3 函数空间的性质** （PDF p.235）

## 直接联系

- **归属** → **分析**：函数空间在本图中主要归入分析。
- **先修** → **广义函数**：理解后者通常需要先掌握前者的核心思想。
- **先修** → **变分方法**：理解后者通常需要先掌握前者的核心思想。
- **书内交叉引用** → **紧致性与紧化**：原书在“函数空间”中显式指向“紧致性与紧化”（聚合 1 次）。
- **书内交叉引用** → **连续性**：原书在“函数空间”中显式指向“连续性”（聚合 1 次）。
- **书内交叉引用** → **广义函数**：原书在“函数空间”中显式指向“广义函数”（聚合 1 次）。
- **书内交叉引用** → **对偶性**：原书在“函数空间”中显式指向“对偶性”（聚合 1 次）。
- **书内交叉引用** → **高维几何及其概率类比**：原书在“函数空间”中显式指向“高维几何及其概率类比”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“函数空间”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“函数空间”中显式指向“赋范空间与巴拿赫空间”（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。
