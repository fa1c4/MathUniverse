---
id: section-field-set-theory-5-1-the-constructible-universe-ea45694
lang: cn
name: 可构造宇宙
name_other: The Constructible Universe
name_cn: 可构造宇宙
name_en: The Constructible Universe
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“可构造宇宙”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“可构造宇宙”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “The Constructible Universe.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- constructible 宇宙
- 所有
- definable
- real
- gener
- alized 连续统假设
- inner 模型论
- constructible
- closure
- transitive clo
- sure
- inner 模型
- 力迫法
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.22 §5.1
book_page: 623
book_page_end: 624
pdf_page: 646
pdf_page_end: 647
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 可构造宇宙
- The Constructible Universe
- IV.22 §5.1
- 集合论
- Set Theory
- constructible 宇宙
- 所有
- definable
- real
- gener
- alized 连续统假设
- inner 模型论
- constructible
- closure
- transitive clo
- sure
- inner 模型
- 力迫法
source_synopsis_en: ''
outline: []
parent: section-field-set-theory-5-the-continuum-hypothesis-b3eca48
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 7778e520c1e904b01eb345834f2531efa5ec5636ddcb339f0937dade909379de
source_character_count: 5371
content_path: cn/foundations/section-field-set-theory-5-1-the-constructible-universe-ea45694.md
relations:
- target: section-field-set-theory-5-the-continuum-hypothesis-b3eca48
  type: belongs_to
  label: 归属
  note: “可构造宇宙”是“连续统假设”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-banach-tarski
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“可构造宇宙”显式引用“巴拿赫–塔斯基悖论（V.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 647
  count: 1
  evidence_en:
  - has some that at first sight can appear counterintuitive, such as the banach-tarski paradox [V.3]. That CH holds in L
    is due to the fact that in L every
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-5-1-the-constructible-universe-ea45694
definition_count: 3
theory_statement_count: 6
formula_count: 6
concept_marker_count: 13
expanded_reference_count: 1
formula_confidence:
  high: 4
  low: 1
  medium: 1
---

# 可构造宇宙

> English: **The Constructible Universe**

## 概览

本节围绕“可构造宇宙”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.22 §5.1**
- 书中页码：**623**
- PDF 页码：**646**
- 作者：**Joan Bagaria**
- 所属文章：**集合论** / Set Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **连续统假设**：“可构造宇宙”是“连续统假设”之下的原文章节节点。
- **书内交叉引用** → **巴拿赫–塔斯基悖论**：原书在“可构造宇宙”中显式指向“巴拿赫–塔斯基悖论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Constructible Universe：完整数学理论卡

> English: **The Constructible Universe**

## 来源与覆盖

- **原书位置:** IV.22 §5.1
- **数学分支:** foundations
- **定义陈述:** 3
- **理论陈述:** 6
- **公式:** 6
- **概念标记:** 13
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. constructible 宇宙

- **英文术语:** constructible universe
- **证据位置:** PDF p.646-647; confidence `medium`

**中文结构化表述：** “constructible 宇宙”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Gödel’s model is known as the constructible universe and is represented by the letter L.

### D2. 所有

- **英文术语:** all
- **证据位置:** PDF p.646-647; confidence `medium`

**中文结构化表述：** “所有”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> That is, L α + 1 consists of all sets of the form {a : a ∈ L α and ϕ(a) holds in L α}, where ϕ(x) is a formula of the language of set theory that may mention elements of L α.

### D3. closure

- **英文术语:** closure
- **证据位置:** PDF p.646-647; confidence `medium`

**中文结构化表述：** “closure”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This model, called L(A), is built in the same way as L, but instead of beginning with the empty set one begins with the transitive closure of A, which consists of A, the elements of A, the elements of the elements of A, and so on.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.647 · `high`

$$
\aleph _{\alpha + 1}.
$$

- **原始转写:** `ℵα+1.`
- **英文上下文:** alized continuum hypothesis (GCH) holds: that is, for every ordinal α, 2ℵαhas the smallest possible value, The theory of constructible sets went through an extraordinary development in the hands of Ronald
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.647 · `high`

$$
V_{\alpha + 1}
$$

- **原始转写:** `Vα+1`
- **英文上下文:** important difference. When we passed from Vα to Vα+1
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.647 · `high`

$$
L_{\alpha + 1}
$$

- **原始转写:** `Lα+1`
- **英文上下文:** we took all subsets of Vα, but to go from Lα to Lα+1 one
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.647 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{a : a \in
```

- **原始转写:** `{a : a ∈`
- **英文上下文:** That is, Lα+1 consists of all sets of the form {a : a ∈
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. inequality · PDF p.647 · `high`

$$
L_{\alpha}, \alpha < \lambda
$$

- **原始转写:** `Lα, α < λ`
- **英文上下文:** all the Lα, α < λ, and L is the union of all the Lα, α an
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.647 · `medium`

$$
L(\mathbb{R})
$$

- **原始转写:** `L(R)`
- **英文上下文:** models L(r), where r is a real number, and L(R), the
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.646-647 · `medium`

**中文导读：** 这是“The Constructible Universe”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That is, L α + 1 consists of all sets of the form {a : a ∈ L α and ϕ(a) holds in L α}, where ϕ(x) is a formula of the language of set theory that may mention elements of L α.

### T2. 公式性陈述 · PDF p.646-647 · `medium`

**中文导读：** 这是“The Constructible Universe”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The verification of AC is based on the fact that every element of L is defined at some stage α, and so it is uniquely determined by a formula and some ordinals.

### T3. 理论陈述 · PDF p.646-647 · `medium`

**中文导读：** 这是“The Constructible Universe”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that if ZF (i.e., ZFC minus AC) is consistent, then so is ZFC.

### T4. 定理 · PDF p.646-647 · `high`

**中文导读：** 这是“The Constructible Universe”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Then, with the help of the Löwenheim-Skolem theorem, one can show that there is a countable subset X of L β that contains r and satisfies the same axioms as L β.

### T5. 公式性陈述 · PDF p.646-647 · `medium`

**中文导读：** 这是“The Constructible Universe”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> And then one shows that X must be isomorphic to L α for some countable ordinal α, via an isomorphism that is the identity on r; this finishes the proof that r appears at a countable stage.

### T6. 猜想 · PDF p.646-647 · `high`

**中文导读：** 这是“The Constructible Universe”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> He showed that in L a well-known conjecture called Suslin’s hypothesis was false (see section 10 below) and isolated two important combinatorial principles, known as ♦ (diamond) and □ (square), that hold in L.


## 数学概念清单

- **constructible 宇宙 — constructible universe** · PDF p.647
- **所有 — all** · PDF p.647
- **definable — definable** · PDF p.647
- **real — real** · PDF p.647
- **gener — gener-** · PDF p.647
- **alized 连续统假设 — alized continuum hypothesis** · PDF p.647
- **inner 模型论 — inner model theory** · PDF p.647
- **constructible — constructible** · PDF p.647
- **closure — closure** · PDF p.647
- **transitive clo — transitive clo-** · PDF p.647
- **sure — sure** · PDF p.647
- **inner 模型 — inner models** · PDF p.647
- **力迫法 — forcing** · PDF p.647

## 展开的原书交叉引用

### R1. 巴拿赫-塔斯基悖论 (V.3)

- **对应英文:** The Banach-Tarski Paradox
- **图谱节点:** `result-banach-tarski`
- **出现次数:** 1
- **证据 PDF 页:** 647
> 原文在 PDF 第 647 页显式引用“巴拿赫-塔斯基悖论（V.3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
