---
id: section-field-operator-algebras-4-2-the-toeplitz-index-theorem-e6a9c9a
lang: cn
name: Toeplitz 指标定理
name_other: The Toeplitz Index Theorem
name_cn: Toeplitz 指标定理
name_en: The Toeplitz Index Theorem
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“Toeplitz 指标定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_cn: 本节围绕“Toeplitz 指标定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_en: Within “Operator Algebras,” this section situates a major result or conjecture and its role in the surrounding
  theory for “The Toeplitz Index Theorem.” It is indexed as part of Analysis and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- essentially equivalent
- Toeplitz 算子
- essentially 正态
- symbol
- winding 数
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: IV.15 §4.2
book_page: 521
book_page_end: 521
pdf_page: 544
pdf_page_end: 544
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- Toeplitz 指标定理
- The Toeplitz Index Theorem
- IV.15 §4.2
- 算子代数
- Operator Algebras
- essentially equivalent
- Toeplitz 算子
- essentially 正态
- symbol
- winding 数
source_synopsis_en: ''
outline: []
parent: section-field-operator-algebras-4-fredholm-operators-185d738
parent_article: field-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: theorem
source_sha256: eac34a25138f08e6112a0f28db458e71f5d7fe116e1196d9a7566ffe8caea931
source_character_count: 1977
content_path: cn/analysis/section-field-operator-algebras-4-2-the-toeplitz-index-theorem-e6a9c9a.md
relations:
- target: section-field-operator-algebras-4-fredholm-operators-185d738
  type: belongs_to
  label: 归属
  note: “Toeplitz 指标定理”是“弗雷德霍姆算子”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-atiyah-singer
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Toeplitz 指标定理”显式引用“阿蒂亚–辛格指标定理（V.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 544
  count: 1
  evidence_en:
  - Toeplitz index theorem is a very special case of the atiyah-singer index theorem [V.2], which gives a topological formula
    for the indices of various Fredholm
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-4-topology-7f1a31b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“Toeplitz 指标定理”显式引用“拓扑（I.3 §6.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 544
  count: 1
  evidence_en:
  - topology [I.3 §6.4] studies those properties of mathematical systems that remain the same when the sys-
math_content_version: 0.5.0
source_catalog_id: section-field-operator-algebras-4-2-the-toeplitz-index-theorem-e6a9c9a
definition_count: 0
theory_statement_count: 4
formula_count: 14
concept_marker_count: 5
expanded_reference_count: 2
formula_confidence:
  medium: 2
  high: 11
  low: 1
---

# Toeplitz 指标定理

> English: **The Toeplitz Index Theorem**

## 概览

本节围绕“Toeplitz 指标定理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**IV.15 §4.2**
- 书中页码：**521**
- PDF 页码：**544**
- 作者：**Nigel Higson and John Roe**
- 所属文章：**算子代数** / Operator Algebras

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **弗雷德霍姆算子**：“Toeplitz 指标定理”是“弗雷德霍姆算子”之下的原文章节节点。
- **书内交叉引用** → **阿蒂亚–辛格指标定理**：原书在“Toeplitz 指标定理”中显式指向“阿蒂亚–辛格指标定理”（聚合 1 次）。
- **书内交叉引用** → **拓扑**：原书在“Toeplitz 指标定理”中显式指向“拓扑”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Toeplitz Index Theorem：完整数学理论卡

> English: **The Toeplitz Index Theorem**

## 来源与覆盖

- **原书位置:** IV.15 §4.2
- **数学分支:** analysis
- **定义陈述:** 0
- **理论陈述:** 4
- **公式:** 14
- **概念标记:** 5
- **显式引用:** 2

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.544 · `medium`

$$
T -\lambda I
$$

- **原始转写:** `T -λI`
- **英文上下文:** complex numbers λ for which T -λI fails to be Fred-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.544 · `high`

$$
UT_{1}U^{\ast}
$$

- **原始转写:** `UT1U∗`
- **英文上下文:** there is a unitary operator U such that UT1U∗and T2
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.544 · `medium`

$$
\cdot \cdot \cdot
$$

- **原始转写:** `· · ·`
- **英文上下文:** b2 b3 T for which T∗T -TT∗is compact? This apparently ⎜⎜⎜⎜⎜⎜⎜⎜⎝
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.544 · `high`

$$
T^{\ast} T -TT^{\ast}
$$

- **原始转写:** `T∗T -TT∗`
- **英文上下文:** T for which T∗T -TT∗is compact? This apparently
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.544 · `high`

$$
b_{- 1}
$$

- **原始转写:** `b-1`
- **英文上下文:** ⎜⎜⎜⎜⎜⎜⎜⎜⎝ ⎟⎟⎟⎟⎟⎟⎟⎟⎠ b0 b1
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.544 · `high`

$$
b_{- 2} b_{- 1}
$$

- **原始转写:** `b-2b-1`
- **英文上下文:** · · · modest variation leads to an unexpected result. The unilateral shift S is an example of an essentially nor-
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.544 · `high`

$$
T = b_{- 3} b_{- 2} b_{- 1}
$$

- **原始转写:** `T =b-3b-2b-1`
- **英文上下文:** · · · unilateral shift S is an example of an essentially normal operator. Its essential spectrum is the unit circle,
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.544 · `high`

$$
{b_{n}}^{\infty}
$$

- **原始转写:** `{bn}∞`
- **英文上下文:** the matrix, the entries remain constant. The sequence ent, beyond the essential spectrum, is needed to clasn=-∞defines a function f(z) = sify essentially normal operators. In fact, it follows eas-
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.544 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(z) =
```

- **原始转写:** `f(z) =`
- **英文上下文:** ent, beyond the essential spectrum, is needed to clasof coefficients {bn}∞ sify essentially normal operators. In fact, it follows eas- ∞
- **转写说明:** expression appears truncated

### F10. equation-or-identity · PDF p.544 · `high`

$$
n=-\infty
$$

- **原始转写:** `n=-∞`
- **英文上下文:** ent, beyond the essential spectrum, is needed to clasof coefficients {bn}∞ sify essentially normal operators. In fact, it follows eas- ∞
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.544 · `high`

$$
b_{n =-\infty n}z^{- n}
$$

- **原始转写:** `n=-∞bnz-n`
- **英文上下文:** n=-∞bnz-n on the unit circle in the complex plane,
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.544 · `high`

$$
T_{1}-\lambda I
$$

- **原始转写:** `T1-λI`
- **英文上下文:** the Fredholm index of T1-λI must be equal to the Fred-
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.544 · `high`

$$
T_{2} -\lambda I
$$

- **原始转写:** `T2 -λI`
- **英文上下文:** holm index of T2 -λI. The converse of this statement
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.544 · `high`

$$
f (z) = z
$$

- **原始转写:** `f (z) = z`
- **英文上下文:** is the function f (z) = z (with winding number +1),
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.544 · `high`

**中文导读：** 这是“The Toeplitz Index Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Atkinson’s theorem tells us that the Fredholm index is a topological quantity.

### T2. 公式性陈述 · PDF p.544 · `medium`

**中文导读：** 这是“The Toeplitz Index Theorem”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In many contexts it is possible to obtain a formula for the index of a Fredholm operator in terms of other, apparently quite different, topological quantities.

### T3. 理论陈述 · PDF p.544 · `medium`

**中文导读：** 这是“The Toeplitz Index Theorem”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that a Toeplitz operator whose symbol is a continuous function which is never zero is Fredholm.

### T4. 定理 · PDF p.544 · `high`

**中文导读：** 这是“The Toeplitz Index Theorem”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Toeplitz index theorem is a very special case of the atiyah-singer index theorem [V.2], which gives a topological formula for the indices of various Fredholm operators that arise in geometry.


## 数学概念清单

- **essentially equivalent — essentially equivalent** · PDF p.544
- **Toeplitz 算子 — Toeplitz operators** · PDF p.544
- **essentially 正态 — essentially normal** · PDF p.544
- **symbol — symbol** · PDF p.544
- **winding 数 — winding number** · PDF p.544

## 展开的原书交叉引用

### R1. 拓扑 (I.3 §6.4)

- **对应英文:** Topology
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-4-topology-7f1a31b`
- **出现次数:** 1
- **证据 PDF 页:** 544
> 原文在 PDF 第 544 页显式引用“拓扑（I.3 §6.4）”。

### R2. 阿蒂亚-辛格指标定理 (V.2)

- **对应英文:** The Atiyah-Singer Index Theorem
- **图谱节点:** `result-atiyah-singer`
- **出现次数:** 1
- **证据 PDF 页:** 544
> 原文在 PDF 第 544 页显式引用“阿蒂亚-辛格指标定理（V.2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
