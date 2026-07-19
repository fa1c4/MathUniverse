---
id: result-dirichlet
lang: cn
name: 狄利克雷定理
name_other: Dirichlet's Theorem
name_cn: 狄利克雷定理
name_en: Dirichlet's Theorem
kind: theorem
kind_label: 定理
branch: number-theory
branch_name: 数论
summary: 互素等差数列中存在无穷多个素数。
summary_cn: 互素等差数列中存在无穷多个素数。
summary_en: This result entry situates Dirichlet's Theorem in its mathematical setting. It records whether the item is a theorem,
  conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects:
- invariant subspace
- coprime
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
section: V.8
book_page: 689
book_page_end: 689
pdf_page: 712
pdf_page_end: 712
author: null
status: 已证明
status_cn: 已证明
status_en: Proved
level: 3
value: 5.5
color: '#facc15'
keywords:
- 狄利克雷定理
- Dirichlet's Theorem
- V.8
- 数论
- Number Theory
- invariant subspace
- coprime
source_synopsis_en: This result entry situates Dirichlet's Theorem in its mathematical setting. It records whether the item
  is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: a6897989c22a149022304cfa1e454920ae8d788db74b8af19195eee72b9874d8
source_character_count: null
content_path: cn/number-theory/result-dirichlet.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: 狄利克雷定理主要属于数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-analytic-number-theory
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-l-functions
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-modular-arithmetic
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: core-prime
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-l-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“狄利克雷定理”显式引用“L 函数（III.47）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 712
  count: 1
  evidence_en:
  - a . This was proved by dirichlet [VI.36] using what are now called Dirichlet L -functions [III.47], which are closely
    related to the riemann zeta function
- target: section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“狄利克雷定理”显式引用“Primes in Arithmetic Progressions（IV.2 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 712
  count: 1
  evidence_en:
  - let’s theorem is discussed further in analytic number theory [IV.2 §4]. V.9
- target: section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“狄利克雷定理”显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 712
  count: 1
  evidence_en:
  - are closely related to the riemann zeta function [IV.2 §3]. The condition that m and a have highest common factor 1 is
    clearly necessary, since any common
math_content_version: 0.5.0
source_catalog_id: result-dirichlet
definition_count: 0
theory_statement_count: 3
formula_count: 4
concept_marker_count: 2
expanded_reference_count: 3
formula_confidence:
  high: 3
  low: 1
---

# 狄利克雷定理

> English: **Dirichlet's Theorem**

## 概览

互素等差数列中存在无穷多个素数。

## 知识地图坐标

- 类型：**定理**
- 分支：**数论**
- 原书位置：**V.8**
- 书中页码：**689**
- PDF 页码：**712**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 直接联系

- **归属** → **数论**：狄利克雷定理主要属于数论。
- **定理/问题涉及** → **解析数论**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **L 函数**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **模算术**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **素数**：该定理、猜想或问题直接涉及这一对象或分支。
- **书内交叉引用** → **L 函数**：原书在“狄利克雷定理”中显式指向“L 函数”（聚合 1 次）。
- **书内交叉引用** → **算术级数中的素数**：原书在“狄利克雷定理”中显式指向“算术级数中的素数”（聚合 1 次）。
- **书内交叉引用** → **解析数论中的“分析”**：原书在“狄利克雷定理”中显式指向“解析数论中的“分析””（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 狄利克雷定理：完整数学理论卡

> English: **Dirichlet’s Theorem**

## 来源与覆盖

- **原书位置:** V.8
- **数学分支:** number-theory
- **定义陈述:** 0
- **理论陈述:** 3
- **公式:** 4
- **概念标记:** 2
- **显式引用:** 3

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.712 · `high`

$$
Uf = f
$$

- **原始转写:** `Uf = f`
- **英文上下文:** tors f ∈H such that Uf = f: that is, all vectors that
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.712 · `high`

$$
f \in H,
$$

- **原始转写:** `f ∈H,`
- **英文上下文:** theorem asserts that, for every f ∈H,
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.712 · `high`

$$
mn + a
$$

- **原始转写:** `mn + a`
- **英文上下文:** factor of m and a will be a factor of mn + a. Dirich-
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.712 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(U_{\tau})_{\tau \in \mathbb{R}} .)
```

- **原始转写:** `(Uτ)τ∈R.)`
- **英文上下文:** alent statement about a continuous family of unitary let’s theorem is discussed further in analytic number theory [IV.2 §4]. Before we discuss various applications and refine-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 定理 · PDF p.712 · `high`

**中文导读：** 这是“狄利克雷定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A famous theorem of euclid [VI.2] asserts that there are infinitely many primes.

### T2. 理论陈述 · PDF p.712 · `medium`

**中文导读：** 这是“狄利克雷定理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A fairly straightforward modification of Euclid’s argument shows that there are, and a slightly more difficult modification proves that there are infinitely many of the form 4 n + 1 as well.

### T3. 定理 · PDF p.712 · `high`

**中文导读：** 这是“狄利克雷定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Dirichlet’s theorem is discussed further in analytic number theory [IV.2 §4].


## 数学概念清单

- **invariant subspace — -invariant subspace** · PDF p.712
- **coprime — coprime** · PDF p.712

## 展开的原书交叉引用

### R1. L 函数 (III.47)

- **对应英文:** L-Functions
- **图谱节点:** `concept-l-functions`
- **出现次数:** 1
- **证据 PDF 页:** 712
> 原文在 PDF 第 712 页显式引用“L 函数（III.47）”。

### R2. The “Analysis” in Analytic Number Theory (IV.2 §3)

- **对应英文:** The “Analysis” in Analytic Number Theory
- **图谱节点:** `section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee`
- **出现次数:** 1
- **证据 PDF 页:** 712
> 原文在 PDF 第 712 页显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”。

### R3. Primes in Arithmetic Progressions (IV.2 §4)

- **对应英文:** Primes in Arithmetic Progressions
- **图谱节点:** `section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611`
- **出现次数:** 1
- **证据 PDF 页:** 712
> 原文在 PDF 第 712 页显式引用“Primes in Arithmetic Progressions（IV.2 §4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
