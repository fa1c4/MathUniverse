---
id: concept-differential-forms
lang: cn
name: 微分形式与积分
name_other: Differential Forms and Integration
name_cn: 微分形式与积分
name_en: Differential Forms and Integration
kind: concept
kind_label: 数学概念
branch: geometry
branch_name: 几何
summary: 把可积分的线性/多线性数据放在流形上，并由斯托克斯定理统一多种积分定理。
summary_cn: 把可积分的线性/多线性数据放在流形上，并由斯托克斯定理统一多种积分定理。
summary_en: Differential Forms and Integration is presented as a central concept associated with Geometry. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects: []
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
section: III.16
book_page: 175
book_page_end: 180
pdf_page: 198
pdf_page_end: 203
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#38bdf8'
keywords:
- 微分形式与积分
- Differential Forms and Integration
- III.16
- 几何
- Geometry
source_synopsis_en: Differential Forms and Integration is presented as a central concept associated with Geometry. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: curated-article-synopsis
translation_quality: curated
source_kind: null
source_sha256: e24dd8e0db4644b0a7dec87122825c30197ba8dfb4951b82c669d78a2db2aa54
source_character_count: null
content_path: cn/geometry/concept-differential-forms.md
relations:
- target: branch-geometry
  type: belongs_to
  label: 归属
  note: 微分形式与积分在本图中主要归入几何。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-manifolds
  type: defined_on
  label: 定义在
  note: 微分形式在光滑流形上定义并可积分。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: field-differential-topology
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分形式与积分”中显式指向“微分拓扑”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 203
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分形式与积分”中显式指向“微分”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 200
  count: 1
- target: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分形式与积分”中显式指向“同调群与上同调环”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 198
  count: 1
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分形式与积分”中显式指向“积分”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 198
  count: 1
- target: concept-measures
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分形式与积分”中显式指向“测度”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 198
  count: 1
- target: section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分形式与积分”中显式指向“向量丛与特征类”（聚合 2 次）。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 198
  count: 2
---

# 微分形式与积分

> English: **Differential Forms and Integration**

## 概览

把可积分的线性/多线性数据放在流形上，并由斯托克斯定理统一多种积分定理。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**几何**
- 原书位置：**III.16**
- 书中页码：**175**
- PDF 页码：**198**
- 作者：**Terence Tao**

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？

## 直接联系

- **归属** → **几何**：微分形式与积分在本图中主要归入几何。
- **定义在** → **流形**：微分形式在光滑流形上定义并可积分。
- **书内交叉引用** → **微分拓扑**：原书在“微分形式与积分”中显式指向“微分拓扑”（聚合 1 次）。
- **书内交叉引用** → **微分**：原书在“微分形式与积分”中显式指向“微分”（聚合 1 次）。
- **书内交叉引用** → **同调群与上同调环**：原书在“微分形式与积分”中显式指向“同调群与上同调环”（聚合 1 次）。
- **书内交叉引用** → **积分**：原书在“微分形式与积分”中显式指向“积分”（聚合 1 次）。
- **书内交叉引用** → **测度**：原书在“微分形式与积分”中显式指向“测度”（聚合 1 次）。
- **书内交叉引用** → **向量丛与特征类**：原书在“微分形式与积分”中显式指向“向量丛与特征类”（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。
