---
id: section-application-medical-statistics-5-full-parametric-models-21ca52e
lang: cn
name: 完全参数模型
name_other: Full Parametric Models
name_cn: 完全参数模型
name_en: Full Parametric Models
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“完全参数模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“完全参数模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Medical Statistics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Full Parametric Models.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- likelihood
- maximum-likelihood estimate
- Cox regression 模型
- baseline hazard 函数
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.11 §5
book_page: 924
book_page_end: 925
pdf_page: 947
pdf_page_end: 948
author: David J. Spiegelhalter
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 完全参数模型
- Full Parametric Models
- VII.11 §5
- 医学统计
- Mathematics and Medical Statistics
- likelihood
- maximum-likelihood estimate
- Cox regression 模型
- baseline hazard 函数
source_synopsis_en: ''
outline: []
parent: application-medical-statistics
parent_article: application-medical-statistics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b05edecb140910291b2baf342c1e92199ec2d60ec7dd84047a7a58134d72c78c
source_character_count: 6298
content_path: cn/applications/section-application-medical-statistics-5-full-parametric-models-21ca52e.md
relations:
- target: application-medical-statistics
  type: belongs_to
  label: 归属
  note: “完全参数模型”是“医学统计”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“完全参数模型”显式引用“Integration（I.3 §5.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 947
  count: 1
  evidence_en:
  - From this and the fundamental theorem of calculus [I.3 §5.5] it follows that p(t | θ) = - d S(t | θ)/ d t . The hazard
    function h(t | θ) d t is the risk of death in the
math_content_version: 0.5.0
source_catalog_id: section-application-medical-statistics-5-full-parametric-models-21ca52e
definition_count: 4
theory_statement_count: 1
formula_count: 19
concept_marker_count: 4
expanded_reference_count: 1
formula_confidence:
  high: 12
  low: 3
  medium: 4
---

# 完全参数模型

> English: **Full Parametric Models**

## 概览

本节围绕“完全参数模型”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“医学统计”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.11 §5**
- 书中页码：**924**
- PDF 页码：**947**
- 作者：**David J. Spiegelhalter**
- 所属文章：**医学统计** / Mathematics and Medical Statistics

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **医学统计**：“完全参数模型”是“医学统计”之下的原文章节节点。
- **书内交叉引用** → **积分**：原书在“完全参数模型”中显式指向“积分”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Full Parametric Models：完整数学理论卡

> English: **Full Parametric Models**

## 来源与覆盖

- **原书位置:** VII.11 §5
- **数学分支:** applications
- **定义陈述:** 4
- **理论陈述:** 1
- **公式:** 19
- **概念标记:** 4
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.947-948; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> That is, we assume that the survival function belongs to some natural class of functions, each of which can be fully parametrized by a small number of parameters, collectively denoted by θ.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.947-948; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, suppose we assume an exponential survival function with mean survival time θ, so that the probability of surviving beyond time t is S(t | θ) = e - t/θ.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.947-948; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For instance, were the mean postdiagnosis survival to be θ = 1000 days, an exponential model would imply a constant 1/1000 risk of dying each day, regardless of how long the patient had already survived after diagnosis.

### D4. likelihood

- **英文术语:** likelihood
- **证据位置:** PDF p.947-948; confidence `medium`

**中文结构化表述：** “likelihood”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Mathematics and Medical Statistics (a) (b) Log-likelihood -1 Likelihood -2 -3 Mean survival Mean survival Figure 2 Likelihood and log-likelihood for mean survival time θ for lymphoma patients presenting with clinical symptoms. of failures.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. probability · PDF p.947 · `high`

$$
h(t|\theta ) = p(t|\theta )/S(t|\theta ).
$$

- **原始转写:** `h(t|θ) = p(t|θ)/S(t|θ).`
- **英文上下文:** to time t. Using the laws of elementary probability we find that For example, suppose we assume an exponential survival function with mean survival time θ, so that the
- **转写说明:** clean mathematical typography

### F2. probability · PDF p.947 · `high`

$$
.^{- t/\theta}
$$

- **原始转写:** `-t/θ.`
- **英文上下文:** probability of surviving beyond time t is S(t|θ) = e-t/θ.
- **转写说明:** clean mathematical typography

### F3. probability · PDF p.947 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S(t|\theta ) =
```

- **原始转写:** `S(t|θ) =`
- **英文上下文:** probability of surviving beyond time t is S(t|θ) = e-t/θ.
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.947 · `high`

$$
/\theta ^{- t/\theta}
$$

- **原始转写:** `-t/θ/θ`
- **英文上下文:** The density is p(t|θ) = e-t/θ/θ. Therefore, the haz-
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.947 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p(t|\theta ) =
```

- **原始转写:** `p(t|θ) =`
- **英文上下文:** The density is p(t|θ) = e-t/θ/θ. Therefore, the haz-
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.947 · `high`

$$
h(t|\theta ) = 1/\theta
$$

- **原始转写:** `h(t|θ) = 1/θ`
- **英文上下文:** ard function is a constant h(t|θ) = 1/θ, so that 1/θ
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.947 · `medium`

$$
p(t|\theta )
$$

- **原始转写:** `p(t|θ)`
- **英文上下文:** tion p(t|θ) but considers it as a function of θ rather
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.947 · `medium`

$$
S(t|\theta )
$$

- **原始转写:** `S(t|θ)`
- **英文上下文:** a censored time contributes S(t|θ). If, for example, we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.947 · `high`

$$
/\theta ^{- t/\theta},
$$

- **原始转写:** `-t/θ/θ,`
- **英文上下文:** an observed failure time contributes p(t|θ) = e-t/θ/θ,
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.947 · `high`

$$
L(\theta ) =_{i \in} \theta ^{- 1} e^{- t i /\theta}
$$

- **原始转写:** `L(θ) =i∈θ-1e-ti/θ`
- **英文上下文:** e-ti/θ= θ-nOe-T/θ. i∈Cens Here “Obs” and “Cens” indicate the sets of observed
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.947 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{- t i /\theta} \theta ^{- n O} e^{- T/\theta} .
```

- **原始转写:** `-ti/θ= θ-nOe-T/θ.`
- **英文上下文:** θ-1e-ti/θ L(θ) =
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.947 · `high`

$$
LL(\theta ) = -T/\theta -n_{O} \log \theta.
$$

- **原始转写:** `LL(θ) = -T/θ -nO log θ.`
- **英文上下文:** 68.3 years: figure 2 shows both the likelihood and its logarithm We note that the vertical axis for the likelihood is unlabeled since only relative likelihood is important.
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.947 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S(t|\theta ) = p(x|\theta ) dx = 1 -
```

- **原始转写:** `S(t|θ) =p(x|θ) dx = 1 -`
- **英文上下文:** ∞ t p(x|θ) dx.
- **转写说明:** expression appears truncated

### F14. mathematical-expression · PDF p.947 · `medium`

$$
p(x|\theta ) dx.
$$

- **原始转写:** `p(x|θ) dx.`
- **英文上下文:** S(t|θ) = p(x|θ) dx = 1 - t From this and the fundamental theorem of calcu-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.947 · `high`

$$
\theta ^ = T/n
$$

- **原始转写:** `θ^ = T/n`
- **英文上下文:** and equating to 0 reveals that θ^ = T/nObs = 3.4 years,
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.947 · `high`

$$
p(t|\theta ) = -dS(t|\theta )/dt
$$

- **原始转写:** `p(t|θ) = -dS(t|θ)/dt`
- **英文上下文:** t From this and the fundamental theorem of calcuhazard function h(t|θ) dt is the risk of death in the VII.
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.947 · `medium`

$$
h(t|\theta )
$$

- **原始转写:** `h(t|θ)`
- **英文上下文:** hazard function h(t|θ) dt is the risk of death in the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.948 · `high`

$$
h_{0}(t)
$$

- **原始转写:** `h0(t)`
- **英文上下文:** Here h0(t) is a baseline hazard function and β is typ-
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.948 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=^{\beta \cdot x}
```

- **原始转写:** `β·x=`
- **英文上下文:** risk factor vector is x = 0, since then eβ·x= 1. More
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.947-948 · `high`

**中文导读：** 这是“Full Parametric Models”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That is, ∞ t S(t | θ) = p(x | θ) d x = 1 - p(x | θ) d x. t From this and the fundamental theorem of calculus [I.3 §5.5] it follows that p(t | θ) = - d S(t | θ)/ d t.


## 数学概念清单

- **likelihood — likelihood** · PDF p.947
- **maximum-likelihood estimate — maximum-likelihood estimate** · PDF p.947
- **Cox regression 模型 — Cox regression model** · PDF p.948
- **baseline hazard 函数 — baseline hazard function** · PDF p.948

## 展开的原书交叉引用

### R1. Integration (I.3 §5.5)

- **对应英文:** Integration
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **出现次数:** 1
- **证据 PDF 页:** 947
> 原文在 PDF 第 947 页显式引用“Integration（I.3 §5.5）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
