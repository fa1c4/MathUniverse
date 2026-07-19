---
id: section-article-ii-7-the-crisis-in-the-foundations-of-mathematics-2-2-predicativity-8ec8afa
lang: cn
name: 谓述性
name_other: Predicativity
name_cn: 谓述性
name_en: Predicativity
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“谓述性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学基础危机”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“谓述性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学基础危机”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “The Crisis in the Foundations of Mathematics,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Predicativity.” It is indexed as part of Foundations, Logic & Set Theory and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 谓述性
- successor
- 函数
- only
- definable
- lexicographic order
- Principia
- Das Kontinuum
- predicative foundations
- types的理论
- 集合
- Principia Mathematica
- simple
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: II.7 §2.2
book_page: 146
book_page_end: 147
pdf_page: 169
pdf_page_end: 170
author: José Ferreirós
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 谓述性
- Predicativity
- II.7 §2.2
- 数学基础危机
- The Crisis in the Foundations of Mathematics
- successor
- 函数
- only
- definable
- lexicographic order
- Principia
- Das Kontinuum
- predicative foundations
- types的理论
- 集合
- Principia Mathematica
- simple
source_synopsis_en: ''
outline: []
parent: section-article-ii-7-the-crisis-in-the-foundations-of-mathematics-2-around-1900-319233f
parent_article: history-foundations-crisis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: bf592c0f8da8dd664c5cf0e839e9d608111c9e5b7b0446b527defb9a09295aaa
source_character_count: 7677
content_path: cn/foundations/section-article-ii-7-the-crisis-in-the-foundations-of-mathematics-2-2-predicativity-8ec8afa.md
relations:
- target: section-article-ii-7-the-crisis-in-the-foundations-of-mathematics-2-around-1900-319233f
  type: belongs_to
  label: 归属
  note: “谓述性”是“1900 年前后”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-countability
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谓述性”显式引用“可数集与不可数集（III.11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 169
  count: 1
  evidence_en:
  - to this list a diagonal process, of the kind used by Cantor to prove that R is not countable [III.11]. Let the definable
    numbers be a 1 , a 2 , a 3 , . . . . Define a new num-
- target: result-fundamental-algebra
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谓述性”显式引用“代数基本定理（V.13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 170
  count: 1
  evidence_en:
  - example, he cited cauchy ’s [VI.29] proof of the fundamental theorem of algebra [V.13], 4 but a simpler example of impredicative
    definition is the least
math_content_version: 0.5.0
source_catalog_id: section-article-ii-7-the-crisis-in-the-foundations-of-mathematics-2-2-predicativity-8ec8afa
definition_count: 4
theory_statement_count: 6
formula_count: 4
concept_marker_count: 13
expanded_reference_count: 2
formula_confidence:
  medium: 4
---

# 谓述性

> English: **Predicativity**

## 概览

本节围绕“谓述性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学基础危机”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**II.7 §2.2**
- 书中页码：**146**
- PDF 页码：**169**
- 作者：**José Ferreirós**
- 所属文章：**数学基础危机** / The Crisis in the Foundations of Mathematics

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **1900 年前后**：“谓述性”是“1900 年前后”之下的原文章节节点。
- **书内交叉引用** → **可数集与不可数集**：原书在“谓述性”中显式指向“可数集与不可数集”（聚合 1 次）。
- **书内交叉引用** → **代数基本定理**：原书在“谓述性”中显式指向“代数基本定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Predicativity：完整数学理论卡

> English: **Predicativity**

## 来源与覆盖

- **原书位置:** II.7 §2.2
- **数学分支:** foundations
- **定义陈述:** 4
- **理论陈述:** 6
- **公式:** 4
- **概念标记:** 13
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. successor

- **英文术语:** successor
- **证据位置:** PDF p.169-170; confidence `high`

**中文结构化表述：** 原文将该对象命名为“successor”；严格条件见英文陈述。

**原文严谨表述：**

> (The function σ is called the successor function.) His idea was to characterize N as minimal, but in his procedure the set N is first introduced by appeal to a totality of sets that should already include N itself.

### D2. lexicographic order

- **英文术语:** lexicographic order
- **证据位置:** PDF p.169-170; confidence `medium`

**中文结构化表述：** “lexicographic order”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (This is known as the lexicographic order.) Richard’s idea was to apply to this list a diagonal process, of the kind used by Cantor to prove that R is not countable [III.11].

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.169-170; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Richard’s paradox takes advantage of an ambiguity as to what the available means of definition are.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.169-170; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This system, together with axioms of infinity, choice, and “reducibility” (a surprisingly ad hoc means to “collapse” the ramification), sufficed for the development of set theory and the number systems.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.169 · `medium`

$$
\notin \sigma (\mathbb{N})
$$

- **原始转写:** `∉σ(N)`
- **英文上下文:** that 1 ∉σ(N). (The function σ is called the successor
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.170 · `medium`

$$
{a, b}
$$

- **原始转写:** `{a, b}`
- **英文上下文:** such as {a, b}, or sets of sets of individuals, such as
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.170 · `medium`

$$
{{a}, {a, b}}
$$

- **原始转写:** `{{a}, {a, b}}`
- **英文上下文:** such as {a, b}, or sets of sets of individuals, such as conventional but by now outdated triad of logicism, formalism, and intuitionism. Russell’s version of type theory became rather compli-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.170 · `medium`

$$
{a, {a, b}}.
$$

- **原始转写:** `{a, {a, b}}.`
- **英文上下文:** such as {a, b}, or sets of sets of individuals, such as conventional but by now outdated triad of logicism, formalism, and intuitionism. Russell’s version of type theory became rather compli-
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 定理 · PDF p.169-170 · `high`

**中文导读：** 这是“Predicativity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As a particular example, he cited cauchy ’s [VI.29] proof of the fundamental theorem of algebra [V.13], 4 but a simpler example of impredicative definition is the least upper bound in real analysis.

### T2. 理论陈述 · PDF p.169-170 · `medium`

**中文导读：** 这是“Predicativity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Poincaré’s idea of abolishing impredicative definitions became important for Russell, who incorporated it as the “vicious circle principle” in his influential theory of types.

### T3. 公理 · PDF p.169-170 · `high`

**中文导读：** 这是“Predicativity”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Ramsey proposed arguments that were aimed at eliminating worries about impredicativity, and he tried to justify the other existence axioms of Principia —the axiom of infinity and the axiom of choice—as logical principles.

### T4. 理论陈述 · PDF p.169-170 · `medium`

**中文导读：** 这是“Predicativity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Poincaré’s suggestions also became a key principle for the interesting foundational approach proposed by Weyl in his book Das Kontinuum (1918).

### T5. 理论陈述 · PDF p.169-170 · `medium`

**中文导读：** 这是“Predicativity”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, unlike Brouwer, Weyl accepted the principle of the excluded middle.

### T6. 定理 · PDF p.169-170 · `high`

**中文导读：** 这是“Predicativity”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (This, and Brouwer’s views, will be discussed in the next section.) However, the full system of the real numbers was not available to him: in his system the set R was not complete and the Bolzano-Weierstrass theorem failed, which meant that he had to devise sophisticated replacements for the usual derivations of results in analysis.


## 数学概念清单

- **谓述性 — predicativity** · PDF p.169
- **successor — successor** · PDF p.169
- **函数 — function** · PDF p.169
- **only — only** · PDF p.169
- **definable — definable** · PDF p.169
- **lexicographic order — lexicographic order** · PDF p.169
- **Principia — Principia** · PDF p.170
- **Das Kontinuum — Das Kontinuum** · PDF p.170
- **predicative foundations — predicative foundations** · PDF p.170
- **types的理论 — theory of types** · PDF p.170
- **集合 — sets** · PDF p.170
- **Principia Mathematica — Principia Mathematica** · PDF p.170
- **simple — simple** · PDF p.170

## 展开的原书交叉引用

### R1. 可数集与不可数集 (III.11)

- **对应英文:** Countable and Uncountable Sets
- **图谱节点:** `concept-countability`
- **出现次数:** 1
- **证据 PDF 页:** 169
> 原文在 PDF 第 169 页显式引用“可数集与不可数集（III.11）”。

### R2. 代数基本定理 (V.13)

- **对应英文:** The Fundamental Theorem of Algebra
- **图谱节点:** `result-fundamental-algebra`
- **出现次数:** 1
- **证据 PDF 页:** 170
> 原文在 PDF 第 170 页显式引用“代数基本定理（V.13）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
