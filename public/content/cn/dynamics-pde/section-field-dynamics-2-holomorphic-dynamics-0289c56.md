---
id: section-field-dynamics-2-holomorphic-dynamics-0289c56
lang: cn
name: 全纯动力系统
name_other: Holomorphic Dynamics
name_cn: 全纯动力系统
name_en: Holomorphic Dynamics
kind: section
kind_label: 原文章节
branch: dynamics-pde
branch_name: 微分方程与动力系统
summary: 本节围绕“全纯动力系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_cn: 本节围绕“全纯动力系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。
summary_en: Within “Dynamics,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Holomorphic Dynamics.” It is indexed as part of Differential Equations & Dynamics and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 正态族
- modified argument
- dense
- rationally
- irra
- tionally indifferent
key_ideas: []
questions:
- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？
section: IV.14 §2
book_page: 497
book_page_end: 499
pdf_page: 520
pdf_page_end: 522
author: Bodil Branner
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb923c'
keywords:
- 全纯动力系统
- Holomorphic Dynamics
- IV.14 §2
- 动力系统
- Dynamics
- 正态族
- modified argument
- dense
- rationally
- irra
- tionally indifferent
source_synopsis_en: ''
outline: []
parent: field-dynamics
parent_article: field-dynamics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 91138aa6f4e8a3b901a32fb636b5e14725b6d79c2df1688aaa5396939812d59b
source_character_count: 7546
content_path: cn/dynamics-pde/section-field-dynamics-2-holomorphic-dynamics-0289c56.md
relations:
- target: field-dynamics
  type: belongs_to
  label: 归属
  note: “全纯动力系统”是“动力系统”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“全纯动力系统”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 520
  count: 1
  evidence_en:
  - general holomorphic functions, such as exponential [III.25] and trigonometric [III.92] functions. Whenever one restricts
    attention to a special kind
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“全纯动力系统”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 520
  count: 1
  evidence_en:
  - ical systems where the map to be iterated is a holomorphic function [I.3 §5.6] of the complex numbers [I.3 §1.5]. Complex
    numbers are typically denoted by z .
- target: section-article-i-3-some-fundamental-mathematical-definitions-1-5-the-complex-numbers-7e0e4cc
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“全纯动力系统”显式引用“The Complex Numbers（I.3 §1.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 520
  count: 1
  evidence_en:
  - morphic function [I.3 §5.6] of the complex numbers [I.3 §1.5]. Complex numbers are typically denoted by z . In this article,
    we shall consider iterations of complex
- target: concept-trigonometric-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“全纯动力系统”显式引用“三角函数（III.92）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 520
  count: 1
  evidence_en:
  - general holomorphic functions, such as exponential [III.25] and trigonometric [III.92] functions. Whenever one restricts
    attention to a special kind
math_content_version: 0.5.0
source_catalog_id: section-field-dynamics-2-holomorphic-dynamics-0289c56
definition_count: 2
theory_statement_count: 1
formula_count: 29
concept_marker_count: 6
expanded_reference_count: 4
formula_confidence:
  low: 5
  high: 22
  medium: 2
---

# 全纯动力系统

> English: **Holomorphic Dynamics**

## 概览

本节围绕“全纯动力系统”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“动力系统”以及微分方程与动力系统知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**微分方程与动力系统**
- 原书位置：**IV.14 §2**
- 书中页码：**497**
- PDF 页码：**520**
- 作者：**Bodil Branner**
- 所属文章：**动力系统** / Dynamics

## 核心问题

- 解是否存在且唯一？
- 长期行为是否稳定？
- 奇性或混沌何时出现？

## 直接联系

- **归属** → **动力系统**：“全纯动力系统”是“动力系统”之下的原文章节节点。
- **书内交叉引用** → **指数函数与对数函数**：原书在“全纯动力系统”中显式指向“指数函数与对数函数”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“全纯动力系统”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **复数**：原书在“全纯动力系统”中显式指向“复数”（聚合 1 次）。
- **书内交叉引用** → **三角函数**：原书在“全纯动力系统”中显式指向“三角函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Holomorphic Dynamics：完整数学理论卡

> English: **Holomorphic Dynamics**

## 来源与覆盖

- **原书位置:** IV.14 §2
- **数学分支:** dynamics-pde
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 29
- **概念标记:** 6
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.520-522; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> Complex numbers are typically denoted by z.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.520-522; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> From now on, when we say “the point θ,” we shall mean the point e 2 π i θ, and when we say “argument” we shall mean modified argument.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.521 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0, 2\pi )
```

- **原始转写:** `[0, 2π)`
- **英文上下文:** lie in the interval [0, 2π). When we square this number,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F2. inequality · PDF p.521 · `high`

$$
\theta < 2\pi
$$

- **原始转写:** `θ < 2π`
- **英文上下文:** 2θ if 2θ < 2π, but if 2θ ⩾2π, then we subtract 2π so
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.521 · `high`

$$
\theta \ge 2\pi
$$

- **原始转写:** `θ ⩾2π`
- **英文上下文:** 2θ if 2θ < 2π, but if 2θ ⩾2π, then we subtract 2π so
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.521 · `medium`

$$
\theta -2\pi
$$

- **原始转写:** `θ -2π`
- **英文上下文:** that the argument, 2θ -2π, still lies in [0, 2π). This is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.521 · `high`

$$
P_{\\text{prime}}(z)= zP^{\\text{prime}}(z) -P(z)
$$

- **原始转写:** `P′(z)= zP ′(z) -P(z)`
- **英文上下文:** sponding Newton function NP is a rational function, given by the formula NP(z) = z -P(z).
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.521 · `high`

$$
N_{P}(z) = z -P(z)
$$

- **原始转写:** `NP(z) = z -P(z)`
- **英文上下文:** given by the formula P′(z)= zP ′(z) -P(z). P′(z)
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.521 · `medium`

$$
\theta /2\pi
$$

- **原始转写:** `θ/2π`
- **英文上下文:** ment θ by its modified argument θ/2π, which amounts
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.521 · `high`

$$
P^{\\text{prime}}(z)
$$

- **原始转写:** `P′(z)`
- **英文上下文:** NP(z) = z -P(z). To apply Newton’s method, one iterates this rational function.
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.521 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Q_{0}(0) =
```

- **原始转写:** `Q0(0) =`
- **英文上下文:** asymptotically stable fixed point, Q0(0) = 0. For any
- **转写说明:** expression appears truncated

### F10. mathematical-expression · PDF p.521 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|z_{k}|
```

- **原始转写:** `|zk|`
- **英文上下文:** unit circle the distance |zk| between the iterates zk and
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.521 · `high`

$$
|z_{0}| \le 1.
$$

- **原始转写:** `|z0| ⩽1.`
- **英文上下文:** the closed unit disk, i.e., all points for which |z0| ⩽1.
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.521 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\theta _{0}^{k} = \theta _{0}(
```

- **原始转写:** `kθ0 = θ0(`
- **英文上下文:** odic with period k, we must have 2kθ0 = θ0(mod 1):
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.521 · `high`

$$
(2^{k} -1)\theta _{0}
$$

- **原始转写:** `(2k-1)θ0`
- **英文上下文:** that is, (2k-1)θ0 must be an integer. Because of this,
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.521 · `high`

$$
Q_{0}(z) = z^{2}
$$

- **原始转写:** `Q0(z) = z2`
- **英文上下文:** Q0(z) = z2, plays a fundamental role in the under-
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.521 · `high`

$$
(2^{k} -1)\theta
$$

- **原始转写:** `(2k-1)θ`
- **英文上下文:** odic with period k only if (2k-1)θ is an integer. It
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.521 · `high`

$$
\mapsto _{3}\frac{2}{3}\mapsto ^{1}
$$

- **原始转写:** `3↦23↦1`
- **英文上下文:** θ0 = 0. There are two points of period 2, forming one orbit, namely1 3. There are six points for period 3, forming two orbits, namely1
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.521 · `high`

$$
\mapsto _{7}\frac{2}{7}\mapsto \frac{4}{7}\mapsto ^{1}
$$

- **原始转写:** `7↦27↦47↦1`
- **英文上下文:** 3. There are six points for period 3, forming two orbits, namely1 and3 7↦6
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.521 · `high`

$$
z^{2} = r^{2}
$$

- **原始转写:** `z2= r2`
- **英文上下文:** If z = reiθ, then z2= r2e2iθ, so squaring a complex
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.521 · `high`

$$
\mapsto _{7}\frac{6}{7}\mapsto \frac{5}{7}\mapsto ^{3}
$$

- **原始转写:** `7↦67↦57↦3`
- **英文上下文:** 7↦1 and3 7. (At each stage, we double the number we have, and subtract 1 if that is needed to get us
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.521 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0, 1)
```

- **原始转写:** `[0, 1)`
- **英文上下文:** back into the interval [0, 1).) The points of period 4
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. equation-or-identity · PDF p.521 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{15} 1
```

- **原始转写:** `15= 1`
- **英文上下文:** 15= 1
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.521 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
=_{15} 2
```

- **原始转写:** `15= 2`
- **英文上下文:** 15= 2
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.522 · `high`

$$
F^{k} = F ◦\cdot \cdot \cdot ◦F
$$

- **原始转写:** `Fk= F ◦· · · ◦F`
- **英文上下文:** the kth iterate Fk= F ◦· · · ◦F of F. For this reason we
- **转写说明:** clean mathematical typography

### F24. definition · PDF p.522 · `high`

$$
\rho = (F^{k})^{\\text{prime}}(z_{0})
$$

- **原始转写:** `ρ = (Fk)′(z0)`
- **英文上下文:** define its multiplier by ρ = (Fk)′(z0). It follows from
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.522 · `high`

$$
p/(2^{ℓ}q)
$$

- **原始转写:** `p/(2ℓq)`
- **英文上下文:** written in the form p/(2ℓq) for some odd number q.
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.522 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(F^{k})^{′}(z_{0}) =
```

- **原始转写:** `(Fk)′(z0) =`
- **英文上下文:** is zero): if (Fk)′(z0) = 0, then at least one F′(zj) must
- **转写说明:** expression appears truncated

### F27. mathematical-expression · PDF p.522 · `high`

$$
F^{\\text{prime}}(z_{j})
$$

- **原始转写:** `F′(zj)`
- **英文上下文:** is zero): if (Fk)′(z0) = 0, then at least one F′(zj) must
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.522 · `high`

$$
\theta _{0} = 0.0100011011000001010011100101110111...,
$$

- **原始转写:** `θ0 = 0.0100011011000001010011100101110111...,`
- **英文上下文:** θ0 = 0.0100011011000001010011100101110111...,
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.522 · `high`

$$
Q_{c}(z) = z^{2} + c
$$

- **原始转写:** `Qc(z) = z2+ c`
- **英文上下文:** form Qc(z) = z2+ c. (We considered this family ear-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.520-522 · `medium`

**中文导读：** 这是“Holomorphic Dynamics”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Given any polynomial P, the corresponding Newton function N P is a rational function, given by the formula P ′ (z) = zP ′ (z) - P(z) N P (z) = z - P(z) P ′ (z) To apply Newton’s method, one iterates this rational function.


## 数学概念清单

- **正态族 — normal families** · PDF p.521
- **modified argument — its modified argument** · PDF p.521
- **dense — dense** · PDF p.522
- **rationally — rationally** · PDF p.522
- **irra — irra-** · PDF p.522
- **tionally indifferent — tionally indifferent** · PDF p.522

## 展开的原书交叉引用

### R1. The Complex Numbers (I.3 §1.5)

- **对应英文:** The Complex Numbers
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-1-5-the-complex-numbers-7e0e4cc`
- **出现次数:** 1
- **证据 PDF 页:** 520
> 原文在 PDF 第 520 页显式引用“The Complex Numbers（I.3 §1.5）”。

### R2. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 520
> 原文在 PDF 第 520 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R3. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 520
> 原文在 PDF 第 520 页显式引用“指数函数与对数函数（III.25）”。

### R4. 三角函数 (III.92)

- **对应英文:** Trigonometric Functions
- **图谱节点:** `concept-trigonometric-functions`
- **出现次数:** 1
- **证据 PDF 页:** 520
> 原文在 PDF 第 520 页显式引用“三角函数（III.92）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
