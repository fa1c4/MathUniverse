---
id: section-field-operator-algebras-1-3-operators-and-quantum-theory-44ac378
lang: cn
name: 算子与量子理论
name_other: Operators and Quantum Theory
name_cn: 算子与量子理论
name_en: Operators and Quantum Theory
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“算子与量子理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_cn: 本节围绕“算子与量子理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。
summary_en: Within “Operator Algebras,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Operators and Quantum Theory.” It is indexed as part of Analysis and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Poisson bracket
- state
- uncertainty 原理
- expected 值
- 群 law
- generator
- Schrödinger
- 方程
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: IV.15 §1.3
book_page: 513
book_page_end: 514
pdf_page: 536
pdf_page_end: 537
author: Nigel Higson and John Roe
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#fb7185'
keywords:
- 算子与量子理论
- Operators and Quantum Theory
- IV.15 §1.3
- 算子代数
- Operator Algebras
- Poisson bracket
- state
- uncertainty 原理
- expected 值
- 群 law
- generator
- Schrödinger
- 方程
source_synopsis_en: ''
outline: []
parent: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
parent_article: field-operator-algebras
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 0038498e7c86b93de39f730aef5c5bad6285cd2e43270f9746987237a1a388d8
source_character_count: 6100
content_path: cn/analysis/section-field-operator-algebras-1-3-operators-and-quantum-theory-44ac378.md
relations:
- target: section-field-operator-algebras-1-the-beginnings-of-operator-theory-1311d14
  type: belongs_to
  label: 归属
  note: “算子与量子理论”是“算子理论的开端”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-mirror-symmetry
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“算子与量子理论”中显式指向“镜像对称”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 536
  count: 1
math_content_version: 0.5.0
source_catalog_id: section-field-operator-algebras-1-3-operators-and-quantum-theory-44ac378
definition_count: 2
theory_statement_count: 7
formula_count: 12
concept_marker_count: 8
expanded_reference_count: 0
formula_confidence:
  high: 10
  low: 2
---

# 算子与量子理论

> English: **Operators and Quantum Theory**

## 概览

本节围绕“算子与量子理论”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算子代数”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**IV.15 §1.3**
- 书中页码：**513**
- PDF 页码：**536**
- 作者：**Nigel Higson and John Roe**
- 所属文章：**算子代数** / Operator Algebras

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **算子理论的开端**：“算子与量子理论”是“算子理论的开端”之下的原文章节节点。
- **书内交叉引用** → **镜像对称**：原书在“算子与量子理论”中显式指向“镜像对称”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Operators and Quantum Theory：完整数学理论卡

> English: **Operators and Quantum Theory**

## 来源与覆盖

- **原书位置:** IV.15 §1.3
- **数学分支:** analysis
- **定义陈述:** 2
- **理论陈述:** 7
- **公式:** 12
- **概念标记:** 8
- **显式引用:** 0

## 严谨定义与定义性陈述

### D1. state

- **英文术语:** state
- **证据位置:** PDF p.536-537; confidence `medium`

**中文结构化表述：** “state”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If, for instance, the system consists of a finite number of particles, then classically its state consists of the list of the position and momentum vectors of all the constituent particles.

### D2. state

- **英文术语:** state
- **证据位置:** PDF p.536-537; confidence `medium`

**中文结构化表述：** state 的充要条件为：the state of the system is an eigenvector for the operator associated with that quantity。

**原文严谨表述：**

> A measurement of an observable quantity will produce a determinate outcome if and only if the state of the system is an eigenvector for the operator associated with that quantity.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.536 · `high`

$$
QP -PQ = iℏI,
$$

- **原始转写:** `QP -PQ = iℏI,`
- **英文上下文:** energy for the hydrogen atom. Like the operator above, experiments produce distinct outcomes. A measure- E = -ℏ2 d2
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.536 · `high`

$$
L^{2}(\mathbb{R})
$$

- **原始转写:** `L2(R)`
- **英文上下文:** Hilbert space H must be L2(R); the operator P must be
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.536 · `high`

$$
E = -ℏ^{2}
$$

- **原始转写:** `E = -ℏ2`
- **英文上下文:** experiments produce distinct outcomes. A measure- QP -PQ = iℏI, d2 dx2 + k
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.536 · `high`

$$
x_{2} + k
$$

- **原始转写:** `x2 + k`
- **英文上下文:** E = -ℏ2 d2 2x2, 2m
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.536 · `high`

$$
{(n +\frac{1}{2})ℏ(k/m)^{1 / 2} : n = 0, 1, 2,... }.
$$

- **原始转写:** `{(n +12)ℏ(k/m)1/2 : n = 0, 1, 2,...}.`
- **英文上下文:** 2x2, 2m
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.537 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{-1, -\frac{1}{4}, -^{1}
```

- **原始转写:** `{-1, -14, -1`
- **英文上下文:** ferential operator. It can be shown that the eigenvalues of this operator form a sequence proportional 9,...}. A hydrogen atom, when disturbed, may release a photon, resulting in a drop in its total
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. mathematical-expression · PDF p.537 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, . . ._{9} }
```

- **原始转写:** `9,...}`
- **英文上下文:** 9,...}. A hydrogen atom, when disturbed,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.537 · `high`

$$
/n^{2} -1/m^{2}
$$

- **原始转写:** `/n2-1/m2`
- **英文上下文:** tional to a number of the form 1/n2-1/m2. When
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.537 · `high`

$$
U_{t} : H \to H
$$

- **原始转写:** `Ut : H →H`
- **英文上下文:** of unitary operators Ut : H →H, parametrized by the
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.537 · `high`

$$
U_{s}U_{t} = U_{s + t}.
$$

- **原始转写:** `UsUt = Us+t.`
- **英文上下文:** tary operators Ut satisfy the group law UsUt = Us+t.
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.537 · `high`

$$
{U_{t}}
$$

- **原始转写:** `{Ut}`
- **英文上下文:** groups {Ut} and self-adjoint operators E given by the
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.537 · `high`

$$
t _{t = 0 t \to 0}(U_{t} -I).
$$

- **原始转写:** `t=0t→0t (Ut -I).`
- **英文上下文:** dUt iE = The quantum law of motion is that the generator E corresponding in this way to time evolution is the opera-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.536-537 · `medium`

**中文导读：** 这是“Operators and Quantum Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (This is an instance of a general principle which relates the noncommutativity of observables in quantum mechanics to the Poisson bracket of the corresponding observables in classical mechanics: see mirror symmetry [IV.16 §§2.1.3, 2.2.1].) As a result, it is impossible for the particle simultaneously to have a determinate momentum and position.

### T2. 理论陈述 · PDF p.536-537 · `medium`

**中文导读：** 这是“Operators and Quantum Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is the uncertainty principle.

### T3. 定理 · PDF p.536-537 · `high`

**中文导读：** 这是“Operators and Quantum Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This theorem allows one to determine explicitly the observable operators for simple physical systems.

### T4. 理论陈述 · PDF p.536-537 · `medium`

**中文导读：** 这是“Operators and Quantum Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that the eigenvalues of this operator form a sequence proportional to {- 1, - 1 4, - 1 9,...}.

### T5. 理论陈述 · PDF p.536-537 · `high`

**中文导读：** 这是“Operators and Quantum Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, quantum systems evolve in time, just as classical systems do: to describe this evolution we need a law of motion.

### T6. 理论陈述 · PDF p.536-537 · `high`

**中文导读：** 这是“Operators and Quantum Theory”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Because the passage of s units of time followed by t further units is the same as the passage of s + t units, the unitary operators U t satisfy the group law U s U t = U s + t.

### T7. 定理 · PDF p.536-537 · `high`

**中文导读：** 这是“Operators and Quantum Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An important theorem of Marshall Stone asserts that there is a one-to-one correspondence between unitary groups {U t} and self-adjoint operators E given by the formula d U t i E = t (U t - I). = lim d t t → 0 t = 0 The quantum law of motion is that the generator E corresponding in this way to time evolution is the operator associated with the observable “total energy.” When E is realized as a differential operator on a Hilbert space of functions (as in the examples above), this statement becomes a differential equation, the Schrödinger equation.


## 数学概念清单

- **Poisson bracket — Poisson bracket** · PDF p.536
- **state — state** · PDF p.536
- **uncertainty 原理 — uncertainty principle** · PDF p.536
- **expected 值 — expected value** · PDF p.536
- **群 law — group law** · PDF p.537
- **generator — generator** · PDF p.537
- **Schrödinger — Schrödinger** · PDF p.537
- **方程 — equation** · PDF p.537

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
