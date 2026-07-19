---
id: section-field-stochastic-processes-6-stochastic-differential-equations-6f01184
lang: cn
name: 随机微分方程
name_other: Stochastic Differential Equations
name_cn: 随机微分方程
name_en: Stochastic Differential Equations
kind: section
kind_label: 原文章节
branch: probability
branch_name: 概率与统计
summary: 本节围绕“随机微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_cn: 本节围绕“随机微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。
summary_en: Within “Stochastic Processes,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Stochastic Differential Equations.” It is indexed as part of Probability & Statistics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- stochastic Loewner evolution
- Loewner 方程
- 临界
- genealogical tree
- volatility
- diffusion
- 过程
- Galton-Watson tree
- offspring 分布
- contour 函数
key_ideas: []
questions:
- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？
section: IV.24 §6
book_page: 654
book_page_end: 655
pdf_page: 677
pdf_page_end: 678
author: Jean-François Le Gall
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#60a5fa'
keywords:
- 随机微分方程
- Stochastic Differential Equations
- IV.24 §6
- 随机过程
- Stochastic Processes
- stochastic Loewner evolution
- Loewner 方程
- 临界
- genealogical tree
- volatility
- diffusion
- 过程
- Galton-Watson tree
- offspring 分布
- contour 函数
source_synopsis_en: ''
outline: []
parent: field-stochastic-processes
parent_article: field-stochastic-processes
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 9524a352d0c267c8cfa690e20be7261326dd512ad86386e63eab4ca7a42060c1
source_character_count: 3832
content_path: cn/probability/section-field-stochastic-processes-6-stochastic-differential-equations-6f01184.md
relations:
- target: field-stochastic-processes
  type: belongs_to
  label: 归属
  note: “随机微分方程”是“随机过程”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-application-finance-2-derivatives-pricing-1553829
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“随机微分方程”显式引用“Derivatives Pricing（VII.9 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 678
  count: 1
  evidence_en:
  - An important example can be found in the famous black-scholes model [VII.9 §2] of mathematical finance. In this model,
    the price of a share solves a
math_content_version: 0.5.0
source_catalog_id: section-field-stochastic-processes-6-stochastic-differential-equations-6f01184
definition_count: 2
theory_statement_count: 0
formula_count: 15
concept_marker_count: 10
expanded_reference_count: 1
formula_confidence:
  high: 9
  low: 2
  medium: 4
---

# 随机微分方程

> English: **Stochastic Differential Equations**

## 概览

本节围绕“随机微分方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“随机过程”以及概率与统计知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**概率与统计**
- 原书位置：**IV.24 §6**
- 书中页码：**654**
- PDF 页码：**677**
- 作者：**Jean-François Le Gall**
- 所属文章：**随机过程** / Stochastic Processes

## 核心问题

- 事件发生的概率多大？
- 平均与波动如何刻画？
- 数据能支持什么推断？

## 直接联系

- **归属** → **随机过程**：“随机微分方程”是“随机过程”之下的原文章节节点。
- **书内交叉引用** → **衍生品定价**：原书在“随机微分方程”中显式指向“衍生品定价”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Stochastic Differential Equations：完整数学理论卡

> English: **Stochastic Differential Equations**

## 来源与覆盖

- **原书位置:** IV.24 §6
- **数学分支:** probability
- **定义陈述:** 2
- **理论陈述:** 0
- **公式:** 15
- **概念标记:** 10
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 过程

- **英文术语:** process
- **证据位置:** PDF p.677-678; confidence `high`

**中文结构化表述：** “过程”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> More precisely, a solution to the above equation is defined to be a continuous stochastic process (X t) that satisfies, for every t ⩾ 0, the integral equation t t X t = X 0 + σ(X s) d B s + b(X s) d s.

### D2. volatility

- **英文术语:** volatility
- **证据位置:** PDF p.677-678; confidence `high`

**中文结构化表述：** 原文将该对象命名为“volatility”；严格条件见英文陈述。

**原文严谨表述：**

> In this context, the number σ is called the volatility of the share.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.677 · `high`

$$
(B_{t})
$$

- **原始转写:** `(Bt)`
- **英文上下文:** of some “one-dimensional water.”) Let (Bt) be a one-
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.677 · `high`

$$
X_{t} = \sigma (X_{t}) dB_{t} + b(X_{t}) dt.
$$

- **原始转写:** `Xt = σ(Xt) dBt + b(Xt) dt.`
- **英文上下文:** The notation used for the associated stochastic differential equation is (3)
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.678 · `high`

$$
(X_{t})
$$

- **原始转写:** `(Xt)`
- **英文上下文:** Here (Xt) is an unknown stochastic process. The idea
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.678 · `high`

$$
\sigma (X_{t})
$$

- **原始转写:** `σ(Xt)`
- **英文上下文:** of a Brownian motion with diffusivity σ(Xt) (which is
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.678 · `high`

$$
b(X_{t})
$$

- **原始转写:** `b(Xt)`
- **英文上下文:** imposed onto a linear motion at speed b(Xt). More pre-
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.678 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X_{t} = X_{0} + \sigma (X_{s}) dB_{s} +
```

- **原始转写:** `Xt = X0 +σ(Xs) dBs +`
- **英文上下文:** t large number of two-dimensional models, and their defb(Xs) ds. inition involves both linear Brownian motion and the
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.678 · `high`

$$
b(X_{s}) ds.
$$

- **原始转写:** `b(Xs) ds.`
- **英文上下文:** Xt = X0 + σ(Xs) dBs + inition involves both linear Brownian motion and the Notice that if σ(x) = 0 for every x, this boils down to
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.678 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\sigma (x) =
```

- **原始转写:** `σ(x) =`
- **英文上下文:** Notice that if σ(x) = 0 for every x, this boils down to
- **转写说明:** expression appears truncated

### F9. equation-or-identity · PDF p.678 · `high`

$$
x^{\\text{prime}}(t) = b(x(t))
$$

- **原始转写:** `x′(t) = b(x(t))`
- **英文上下文:** the ordinary differential equation x′(t) = b(x(t)). The
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.678 · `high`

$$
\sigma (X_{0 s}) dB_{s}
$$

- **原始转写:** `0σ(Xs) dBs`
- **英文上下文:** trying to give a general presentation of the relationship t stochastic integral between Brownian motion and discrete models, in this
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.678 · `high`

$$
\sigma (x) = \sigma x \text{and} b(x) = bx, \text{where} \sigma \text{and} b
$$

- **原始转写:** `σ(x) = σx and b(x) = bx, where σ and b`
- **英文上下文:** stochastic differential equation of the type above with the population to its children. As for the labels, the children of the original ancestor are labeled 1, 2,..., left to constants. This is motivated by the simple idea that the
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.678 · `medium`

$$
(1, 1), (1, 2),...
$$

- **原始转写:** `(1, 1), (1, 2),...`
- **英文上下文:** right, the children of 1 are labeled (1, 1), (1, 2),..., the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.678 · `medium`

$$
(2, 1), (2, 2),...
$$

- **原始转写:** `(2, 1), (2, 2),...`
- **英文上下文:** children of 2 are labeled (2, 1), (2, 2),..., and so on. (For
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.678 · `medium`

$$
(3, 4, 2)
$$

- **原始转写:** `(3, 4, 2)`
- **英文上下文:** instance, the children of (3, 4, 2), if it is ever born, are
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.678 · `medium`

$$
(3, 4, 2, 1), (3, 4, 2, 2),...
$$

- **原始转写:** `(3, 4, 2, 1), (3, 4, 2, 2),...`
- **英文上下文:** labeled (3, 4, 2, 1), (3, 4, 2, 2),....) See the left-hand side
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **stochastic Loewner evolution — stochastic Loewner evolution** · PDF p.678
- **Loewner 方程 — Loewner equation** · PDF p.678
- **临界 — critical** · PDF p.678
- **genealogical tree — genealogical tree** · PDF p.678
- **volatility — volatility** · PDF p.678
- **diffusion — diffusion** · PDF p.678
- **过程 — process** · PDF p.678
- **Galton-Watson tree — Galton-Watson tree** · PDF p.678
- **offspring 分布 — with offspring distribution** · PDF p.678
- **contour 函数 — contour function** · PDF p.678

## 展开的原书交叉引用

### R1. Derivatives Pricing (VII.9 §2)

- **对应英文:** Derivatives Pricing
- **图谱节点:** `section-application-finance-2-derivatives-pricing-1553829`
- **出现次数:** 1
- **证据 PDF 页:** 678
> 原文在 PDF 第 678 页显式引用“Derivatives Pricing（VII.9 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
