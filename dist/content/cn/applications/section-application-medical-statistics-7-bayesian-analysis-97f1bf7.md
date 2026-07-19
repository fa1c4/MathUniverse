---
id: section-application-medical-statistics-7-bayesian-analysis-97f1bf7
lang: cn
name: 贝叶斯分析
name_other: Bayesian Analysis
name_cn: 贝叶斯分析
name_en: Bayesian Analysis
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“贝叶斯分析”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“贝叶斯分析”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Medical Statistics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Bayesian Analysis.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Bayes’s 定理
- 之前
- 之后
- inverse-Gamma
- 分布
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.11 §7
book_page: 926
book_page_end: 927
pdf_page: 949
pdf_page_end: 950
author: David J. Spiegelhalter
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 贝叶斯分析
- Bayesian Analysis
- VII.11 §7
- 医学统计
- Mathematics and Medical Statistics
- Bayes’s 定理
- 之前
- 之后
- inverse-Gamma
- 分布
source_synopsis_en: ''
outline: []
parent: application-medical-statistics
parent_article: application-medical-statistics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 08d18558cf17b2d5e686b084ea482d165da037eacc4e4feb15681f17a61b5919
source_character_count: 4257
content_path: cn/applications/section-application-medical-statistics-7-bayesian-analysis-97f1bf7.md
relations:
- target: application-medical-statistics
  type: belongs_to
  label: 归属
  note: “贝叶斯分析”是“医学统计”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-bayesian-analysis
  type: explains
  label: 解释
  note: 原文章节“贝叶斯分析”直接解释或展开知识节点“贝叶斯分析”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“贝叶斯分析”显式引用“Random Variables, Mean, and Variance（III.71 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 949
  count: 1
  evidence_en:
  - The Influence of Mathematics [III.71 §4] with probability distributions and therefore making probabilistic statements
    about them. For exam-
math_content_version: 0.5.0
source_catalog_id: section-application-medical-statistics-7-bayesian-analysis-97f1bf7
definition_count: 4
theory_statement_count: 5
formula_count: 3
concept_marker_count: 5
expanded_reference_count: 1
formula_confidence:
  medium: 2
  high: 1
---

# 贝叶斯分析

> English: **Bayesian Analysis**

## 概览

本节围绕“贝叶斯分析”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.11 §7**
- 书中页码：**926**
- PDF 页码：**949**
- 作者：**David J. Spiegelhalter**
- 所属文章：**医学统计** / Mathematics and Medical Statistics

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **医学统计**：“贝叶斯分析”是“医学统计”之下的原文章节节点。
- **解释** → **贝叶斯分析**：原文章节“贝叶斯分析”直接解释或展开知识节点“贝叶斯分析”。
- **书内交叉引用** → **随机变量、均值与方差**：原书在“贝叶斯分析”中显式指向“随机变量、均值与方差”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 贝叶斯分析：完整数学理论卡

> English: **Bayesian Analysis**

## 来源与覆盖

- **原书位置:** VII.11 §7
- **数学分支:** applications
- **定义陈述:** 4
- **理论陈述:** 5
- **公式:** 3
- **概念标记:** 5
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.949-950; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, in the Bayesian framework one could express one’s uncertainty about a survival curve by saying that one had assessed that the probability that the mean survival time was greater than three years was 0.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.949-950; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> As a simple example, suppose that previous studies of lymphoma had suggested that mean survival times of patients presenting with clinical symptoms probably lie between three and six years, with values of around four years being most plausible.

### D3. 分布

- **英文术语:** distribution
- **证据位置:** PDF p.949-950; confidence `medium`

**中文结构化表述：** “分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> By integrating the posterior distribution above three years, we find that the posterior probability that the mean survival is greater than three years is 0.90.

### D4. 分布

- **英文术语:** distribution
- **证据位置:** PDF p.949-950; confidence `medium`

**中文结构化表述：** “分布”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Mathematics and Medical Statistics Likelihood Prior Posterior Mean survival Figure 4 Prior, likelihood, and posterior distributions for mean survival time θ for patients presenting with symptoms.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.949 · `medium`

$$
p(t|\theta )
$$

- **原始转写:** `p(t|θ)`
- **英文上下文:** at the data) with a likelihood p(t|θ) (how likely you
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. probability · PDF p.949 · `medium`

$$
p(\theta |t)
$$

- **原始转写:** `p(θ|t)`
- **英文上下文:** tribution p(θ|t) (a distribution representing the rela-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. probability · PDF p.949 · `high`

$$
p(\theta |t) = p(t|\theta )p(\theta )/p(t).
$$

- **原始转写:** `p(θ|t) = p(t|θ)p(θ)/p(t).`
- **英文上下文:** Bayes’s theorem is a basic result in probability theory. It states that, for two random quantities t and θ, In itself this is a very simple fact, but when θ represents parameters in a model, the use of this theorem rep-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.949-950 · `high`

**中文导读：** 这是“贝叶斯分析”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Bayesian Analysis Bayes’s theorem is a basic result in probability theory.

### T2. 理论陈述 · PDF p.949-950 · `medium`

**中文导读：** 这是“贝叶斯分析”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It states that, for two random quantities t and θ, p(θ | t) = p(t | θ)p(θ)/p(t).

### T3. 定理 · PDF p.949-950 · `high`

**中文导读：** 这是“贝叶斯分析”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In itself this is a very simple fact, but when θ represents parameters in a model, the use of this theorem represents a different philosophy of statistical modeling.

### T4. 定理 · PDF p.949-950 · `high`

**中文导读：** 这是“贝叶斯分析”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The major step in using Bayes’s theorem for inference is in considering parameters as random variables VII.

### T5. 定理 · PDF p.949-950 · `high`

**中文导读：** 这是“贝叶斯分析”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To make such an assessment, one can combine a “prior” distribution p(θ) (a distribution representing the relative plausibility of different values of θ before you look at the data) with a likelihood p(t | θ) (how likely you were to observe the data t with that value of θ) and then use Bayes’s theorem to provide a “posterior” distribution p(θ | t) (a distribution representing the relative plausibility of different values of θ after you look at the data).


## 数学概念清单

- **Bayes’s 定理 — Bayes’s theorem** · PDF p.949
- **之前 — before** · PDF p.949
- **之后 — after** · PDF p.949
- **inverse-Gamma — inverse-Gamma** · PDF p.949
- **分布 — distribution** · PDF p.949

## 展开的原书交叉引用

### R1. Random Variables, Mean, and Variance (III.71 §4)

- **对应英文:** Random Variables, Mean, and Variance
- **图谱节点:** `section-concept-probability-distributions-4-random-variables-mean-and-variance-b470cd0`
- **出现次数:** 1
- **证据 PDF 页:** 949
> 原文在 PDF 第 949 页显式引用“Random Variables, Mean, and Variance（III.71 §4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
