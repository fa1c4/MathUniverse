---
id: section-field-numerical-analysis-5-numerical-solution-of-differential-equations-7a6cbbd
lang: cn
name: 微分方程的数值解
name_other: Numerical Solution of Differential Equations
name_cn: 微分方程的数值解
name_en: Numerical Solution of Differential Equations
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“微分方程的数值解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“微分方程的数值解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Numerical Analysis,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Numerical Solution of Differential Equations.” It is indexed as part of Computation, Algorithms & Numerics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects: []
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.21 §5
book_page: 609
book_page_end: 612
pdf_page: 632
pdf_page_end: 635
author: Lloyd N. Trefethen
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 微分方程的数值解
- Numerical Solution of Differential Equations
- IV.21 §5
- 数值分析
- Numerical Analysis
source_synopsis_en: ''
outline: []
parent: field-numerical-analysis
parent_article: field-numerical-analysis
content_status: structural-paraphrase
translation_quality: curated
source_kind: section
source_sha256: 4aa6ee547f54cf3165ad5887a715f3930088c0be7f928efea2dfc7f340575a36
source_character_count: 13214
content_path: cn/computation/section-field-numerical-analysis-5-numerical-solution-of-differential-equations-7a6cbbd.md
relations:
- target: field-numerical-analysis
  type: belongs_to
  label: 归属
  note: “微分方程的数值解”是“数值分析”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-application-finance-2-derivatives-pricing-1553829
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分方程的数值解”中显式指向“衍生品定价”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 635
  count: 1
- target: section-field-general-relativity-1-1-einstein-1905-f34c6a2
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分方程的数值解”中显式指向“爱因斯坦，1905”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 635
  count: 1
- target: concept-navier-stokes
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分方程的数值解”中显式指向“欧拉方程与纳维–斯托克斯方程”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 635
  count: 1
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分方程的数值解”中显式指向“傅里叶变换”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 634
  count: 1
- target: concept-waves-solitons
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分方程的数值解”中显式指向“线性与非线性波、孤子”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 635
  count: 1
- target: concept-schrodinger-equation
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分方程的数值解”中显式指向“薛定谔方程”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 635
  count: 1
- target: concept-special-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“微分方程的数值解”中显式指向“特殊函数”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 632
  count: 1
---

# 微分方程的数值解

> English: **Numerical Solution of Differential Equations**

## 概览

本节围绕“微分方程的数值解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数值分析”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.21 §5**
- 书中页码：**609**
- PDF 页码：**632**
- 作者：**Lloyd N. Trefethen**
- 所属文章：**数值分析** / Numerical Analysis

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **数值分析**：“微分方程的数值解”是“数值分析”之下的原文章节节点。
- **书内交叉引用** → **衍生品定价**：原书在“微分方程的数值解”中显式指向“衍生品定价”（聚合 1 次）。
- **书内交叉引用** → **爱因斯坦，1905**：原书在“微分方程的数值解”中显式指向“爱因斯坦，1905”（聚合 1 次）。
- **书内交叉引用** → **欧拉方程与纳维–斯托克斯方程**：原书在“微分方程的数值解”中显式指向“欧拉方程与纳维–斯托克斯方程”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“微分方程的数值解”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **线性与非线性波、孤子**：原书在“微分方程的数值解”中显式指向“线性与非线性波、孤子”（聚合 1 次）。
- **书内交叉引用** → **薛定谔方程**：原书在“微分方程的数值解”中显式指向“薛定谔方程”（聚合 1 次）。
- **书内交叉引用** → **特殊函数**：原书在“微分方程的数值解”中显式指向“特殊函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。
