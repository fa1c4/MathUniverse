---
id: section-field-dynamics-2-2-characterization-of-periodic-points-78f4ef8
lang: cn
name: 周期点的刻画
name_other: Characterization of Periodic Points
name_cn: 周期点的刻画
name_en: Characterization of Periodic Points
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“周期点的刻画”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“周期点的刻画”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Characterization of Periodic Points.” It is indexed as part of Differential Equations & Dynamics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- multiplier
- attracting
- super-attracting
- repelling
- indifferent
- 临界值
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.14 §2.2
book_page: 499
book_page_end: 499
pdf_page: 522
pdf_page_end: 522
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb923c'
keywords:
- 周期点的刻画
- Characterization of Periodic Points
- IV.14 §2.2
- 动力系统
- Dynamics
- multiplier
- attracting
- super-attracting
- repelling
- indifferent
- 临界值
source_synopsis_en: ''
outline: []
parent: section-field-dynamics-2-holomorphic-dynamics-0289c56
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 82e824b1c01adc601cf93177c66c76e68bc92c5cec0bc9240f91e2d013cb32af
source_character_count: 2045
content_path: cn/dynamics-pde/section-field-dynamics-2-2-characterization-of-periodic-points-78f4ef8.md
relations:
- target: section-field-dynamics-2-holomorphic-dynamics-0289c56
  type: belongs_to
  label: 归属
  note: “周期点的刻画”是“全纯动力系统”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-2-2-characterization-of-periodic-points-78f4ef8
definition_count: 6
theory_statement_count: 1
formula_count: 11
concept_marker_count: 6
expanded_reference_count: 0
formula_confidence:
  high: 10
  low: 1
---

# 周期点的刻画

> English: **Characterization of Periodic Points**

## 概览

本节围绕“周期点的刻画”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.14 §2.2**
- 书中页码：**499**
- PDF 页码：**522**
- 作者：**Bodil Branner**
- 所属文章：**动力系统** / Dynamics

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **全纯动力系统**：“周期点的刻画”是“全纯动力系统”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Characterization of Periodic Points：完整数学理论卡

> English: **Characterization of Periodic Points**

## 来源与覆盖

- **原书位置:** IV.14 §2.2
- **数学分支:** dynamics-pde
- **定义陈述:** 6
- **理论陈述:** 1
- **公式:** 11
- **概念标记:** 6
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. multiplier

- **英文术语:** multiplier
- **证据位置:** PDF p.522; confidence `high`

**中文结构化表述：** “multiplier”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The answer depends crucially on a number ρ, called the multiplier of the fixed point, which is defined to be F ′ (z 0).

### D2. attracting

- **英文术语:** attracting
- **证据位置:** PDF p.522; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“attracting”： | ρ | < 1, then nearby points will get closer to z 0, in which case z 0 is called an attracting fixed point。

**原文严谨表述：**

> If | ρ | < 1, then nearby points will get closer to z 0, in which case z 0 is called an attracting fixed point.

### D3. super-attracting

- **英文术语:** super-attracting
- **证据位置:** PDF p.522; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“super-attracting”： ρ = 0, then this happens very quickly and z 0 is called super-attracting 。

**原文严谨表述：**

> If ρ = 0, then this happens very quickly and z 0 is called super-attracting.

### D4. repelling

- **英文术语:** repelling
- **证据位置:** PDF p.522; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“repelling”： | ρ | > 1, then nearby points get farther away and z 0 is called repelling 。

**原文严谨表述：**

> If | ρ | > 1, then nearby points get farther away and z 0 is called repelling.

### D5. indifferent

- **英文术语:** indifferent
- **证据位置:** PDF p.522; confidence `medium`

**中文结构化表述：** “indifferent”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call the fixed point rationally or irrationally indifferent if θ is rational or irrational, respectively.

### D6. multiplier

- **英文术语:** multiplier
- **证据位置:** PDF p.522; confidence `medium`

**中文结构化表述：** “multiplier”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For this reason we define its multiplier by ρ = (F k) ′ (z 0).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.522 · `high`

$$
(F^{k})^{\\text{prime}}(z_{0}) =^{k - 1}
$$

- **原始转写:** `(Fk)′(z0) =k-1`
- **英文上下文:** form ρ = e2πiθ, and near z0 the map F will be approxcoincides with the only critical value of Qc in the plane: F′(zj) j=0
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.522 · `high`

$$
F_{j = 0}^{\\text{prime}}(z_{j})
$$

- **原始转写:** `j=0F′(zj)`
- **英文上下文:** (Fk)′(z0) = A One-Parameter Family of Quadratic Polynomials
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.522 · `high`

$$
w = az + b
$$

- **原始转写:** `w = az + b`
- **英文上下文:** by a simple substitution w = az + b, similar to the
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.522 · `high`

$$
F^{\\text{prime}}(z_{0})
$$

- **原始转写:** `F′(z0)`
- **英文上下文:** of the fixed point, which is defined to be F′(z0). To see
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.522 · `high`

$$
F(z_{0}) + F^{\\text{prime}}(z_{0})(z -z_{0}) = z_{0} + \rho (z -z_{0})
$$

- **原始转写:** `F(z0) + F′(z0)(z -z0) = z0 + ρ(z -z0)`
- **英文上下文:** substitution w = az + b and one c such that then F(z) is, to a first-order approximation, equal to you apply F to a point near z0, its difference from z0 Therefore, if we understand the dynamics of the poly-
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.522 · `high`

$$
|\rho | <
$$

- **原始转写:** `|ρ| <`
- **英文上下文:** approximately multiplies by ρ. If |ρ| < 1, then nearby
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.522 · `high`

$$
|\rho | > 1,
$$

- **原始转写:** `|ρ| > 1,`
- **英文上下文:** very quickly and z0 is called super-attracting. If |ρ| > 1,
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.522 · `high`

$$
w = z +^{1}
$$

- **原始转写:** `w = z +1`
- **英文上下文:** very quickly and z0 is called super-attracting. If |ρ| > 1, polynomials that can be useful. One example is the then nearby points get farther away and z0 is called changes Fλ into Qc, where c =1
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.522 · `high`

$$
F_{\lambda}(z) = \lambda z + z^{2}
$$

- **原始转写:** `Fλ(z) = λz + z2`
- **英文上下文:** very quickly and z0 is called super-attracting. If |ρ| > 1, polynomials that can be useful. One example is the then nearby points get farther away and z0 is called changes Fλ into Qc, where c =1
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.522 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\rho | =
```

- **原始转写:** `|ρ| =`
- **英文上下文:** repelling. Finally, if |ρ| = 1, then one says that z0 is
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.522 · `high`

$$
c = Q_{c}(0)
$$

- **原始转写:** `c = Qc(0)`
- **英文上下文:** the family of polynomials Qc, the parameter c = Qc(0)
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.522 · `medium`

**中文导读：** 这是“Characterization of Periodic Points”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This formula also implies that a super-attracting periodic orbit must contain a critical point (that is, a point where the derivative of F is zero): if (F k) ′ (z 0) = 0, then at least one F ′ (z j) must be 0.


## 数学概念清单

- **multiplier — multiplier** · PDF p.522
- **attracting — attracting** · PDF p.522
- **super-attracting — super-attracting** · PDF p.522
- **repelling — repelling** · PDF p.522
- **indifferent — indifferent** · PDF p.522
- **临界值 — critical value** · PDF p.522

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
