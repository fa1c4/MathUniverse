---
id: section-method-experimental-math-7-the-computation-of-d35bea8
lang: cn
name: π 的计算
name_other: The Computation of π
name_cn: π 的计算
name_en: The Computation of π
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“π 的计算”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“π 的计算”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及计算、算法与数值知识体系中的位置。
summary_en: 'Within “Mathematics: An Experimental Science,” this section focuses on computation, algorithms, efficiency, or
  constructive procedures for “The Computation of π.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.'
intuition: ''
objects:
- 离散数学
- Organic 数学的Proceedings
- Workshop，12-14 December 1995，Simon Fraser Univer
- sity
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: VIII.5 §7
book_page: 998
book_page_end: 999
pdf_page: 1021
pdf_page_end: 1022
author: Herbert S. Wilf
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- π 的计算
- The Computation of π
- VIII.5 §7
- 实验数学
- 'Mathematics: An Experimental Science'
- 离散数学
- Organic 数学的Proceedings
- Workshop，12-14 December 1995，Simon Fraser Univer
- sity
source_synopsis_en: ''
outline: []
parent: method-experimental-math
parent_article: method-experimental-math
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: c10c5a29f86a065aa02b0921564df5ddafa383b09eec7bc86e32979434a3acde
source_character_count: 2110
content_path: cn/computation/section-method-experimental-math-7-the-computation-of-d35bea8.md
relations:
- target: method-experimental-math
  type: belongs_to
  label: 归属
  note: “π 的计算”是“实验数学”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-method-experimental-math-7-the-computation-of-d35bea8
definition_count: 0
theory_statement_count: 4
formula_count: 13
concept_marker_count: 4
expanded_reference_count: 0
formula_confidence:
  low: 3
  high: 10
---

# π 的计算

> English: **The Computation of π**

## 概览

本节围绕“π 的计算”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“实验数学”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**VIII.5 §7**
- 书中页码：**998**
- PDF 页码：**1021**
- 作者：**Herbert S. Wilf**
- 所属文章：**实验数学** / Mathematics as an Experimental Science

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **实验数学**：“π 的计算”是“实验数学”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Computation of π：完整数学理论卡

> English: **The Computation of π**

## 来源与覆盖

- **原书位置:** VIII.5 §7
- **数学分支:** computation
- **定义陈述:** 0
- **理论陈述:** 4
- **公式:** 13
- **概念标记:** 4
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.1021 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\pi = 8i + 1-
```

- **原始转写:** `π =8i + 1-`
- **英文上下文:** \sum. (9) 8i + 4- 8i + 5-
- **转写说明:** expression appears truncated

### F2. mathematical-expression · PDF p.1021 · `high`

$$
8i + 5-8i + 6
$$

- **原始转写:** `8i + 5-8i + 6`
- **英文上下文:** 8i + 1- 8i + 4- i=0
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.1021 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
8i + 4-
```

- **原始转写:** `8i + 4-`
- **英文上下文:** π = 8i + 1- 8i + 5- 16i
- **转写说明:** expression appears truncated

### F4. equation-or-identity · PDF p.1021 · `high`

$$
i=0
$$

- **原始转写:** `i=0`
- **英文上下文:** 16i 8i + 6
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.1022 · `high`

$$
6(\mu + 5)
$$

- **原始转写:** `6(μ + 5)`
- **英文上下文:** ⎛ ⎜⎜⎜⎜⎜⎜⎜⎜⎜⎜⎜⎜⎜⎜⎜⎜⎜⎝ -
- **转写说明:** clean mathematical typography

### F6. matrix · PDF p.1022 · `high`

$$
\mu + 2 (\mu +(\mu 2)(\mu +6 3 +(\mu )( 3 +2)(\mu 5 +2)\mu 11 + 11) )
$$

- **原始转写:** `μ + 2(μ +(μ 2)(μ +6 3 +(μ)(3 +2)(μ 5 +2)μ 11 + 11))`
- **英文上下文:** - Figure 3 The upper triangular matrix E5(μ). a computer can never investigate infinitely many cases,
- **转写说明:** clean mathematical typography

### F7. matrix · PDF p.1022 · `high`

$$
E_{5}(\mu ).
$$

- **原始转写:** `E5(μ).`
- **英文上下文:** Figure 3 The upper triangular matrix E5(μ).
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.1022 · `high`

$$
\pi =^{b - 1}
$$

- **原始转写:** `π =b-1`
- **英文上下文:** seen several examples of how a mathematician can act in concert with a computer to explore a world within bi + k. (10)
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.1022 · `high`

$$
bi_{i = 0 k = 1} + k.
$$

- **原始转写:** `i=0k=1bi + k.`
- **英文上下文:** ak π = understanding, and conjectures, and roads to proofs, might exist. This, of course, leaves open the question
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.1022 · `high`

$$
(_{i = 0}8i + k)16i (k = 1,..., 7)
$$

- **原始转写:** `i=0(8i + k)16i(k = 1,..., 7)`
- **英文上下文:** far-reaching role for computers. Perhaps one day we αk = conclusion, press the “Enter” key, and get a printout that sums to 0. As in equation (3), we now compute the
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.1022 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\alpha _{k} =
```

- **原始转写:** `αk =`
- **英文上下文:** \sum far-reaching role for computers. Perhaps one day we (k = 1,..., 7) (8i + k)16i
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.1022 · `high`

$$
m\pi + m_{1}\alpha _{1} + m_{2}\alpha _{2} + \cdot \cdot \cdot + m_{7}\alpha (m, m_{7} = 0_{i} \in Z)
$$

- **原始转写:** `mπ + m1α1 + m2α2 + · · · + m7α(m, m7 = 0i ∈Z)`
- **英文上下文:** seven numbers αj and we look for a relation which we can do such things, notably in the proofs of long and uncharted. by using, for example, the Maple IntegerRelations
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.1022 · `high`

$$
(m, m_{1}, m_{2},..., m_{7}) = (1, -4, 0, 0, 2, 1, 1, 0),
$$

- **原始转写:** `(m, m1, m2,..., m7) = (1, -4, 0, 0, 2, 1, 1, 0),`
- **英文上下文:** package. The output vector, Further Reading Andrews, G. E. 1998. Pfaff’s method. I. The Mills-Robbinsyields the identity (9). You should do this calculation
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.1021-1022 · `medium`

**中文导读：** 这是“The Computation of π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Computation of π In 1997, a remarkable formula for π was found (Bailey et al.

### T2. 公式性陈述 · PDF p.1021-1022 · `medium`

**中文导读：** 这是“The Computation of π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This formula permits the computation of just a single hexadecimal digit of π, if desired, using minimal space and time.

### T3. 公式性陈述 · PDF p.1021-1022 · `medium`

**中文导读：** 这是“The Computation of π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The output vector, (m, m 1, m 2,..., m 7) = (1, - 4, 0, 0, 2, 1, 1, 0), yields the identity (9).

### T4. 公式性陈述 · PDF p.1021-1022 · `medium`

**中文导读：** 这是“The Computation of π”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> You should do this calculation for yourself, then prove that the apparent identity is in fact true, and, finally, look for something similar that uses powers of 64 instead of 16.


## 数学概念清单

- **离散数学 — Discrete Mathematics** · PDF p.1022
- **Organic 数学的Proceedings — Proceedings of the Organic Mathematics** · PDF p.1022
- **Workshop，12-14 December 1995，Simon Fraser Univer — Workshop, 12-14 December 1995, Simon Fraser Univer-** · PDF p.1022
- **sity — sity** · PDF p.1022

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
