---
id: concept-determinacy-axiom
lang: cn
name: 决定性公理
name_other: Axiom of Determinacy
name_cn: 决定性公理
name_en: Axiom of Determinacy
kind: concept
kind_label: 数学概念
branch: foundations
branch_name: 基础、逻辑与集合
summary: 断言某些无限二人博弈中必有一方拥有制胜策略，与选择公理形成深刻对照。
summary_cn: 断言某些无限二人博弈中必有一方拥有制胜策略，与选择公理形成深刻对照。
summary_en: Axiom of Determinacy is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- See
- 条件性概率
- 概率
- given
- determined
- Bayes’s 定理
- 决定性公理
- without
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
section: III.2
book_page: 159
book_page_end: 159
pdf_page: 182
pdf_page_end: 182
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#a78bfa'
keywords:
- 决定性公理
- Axiom of Determinacy
- III.2
- 基础、逻辑与集合
- Foundations, Logic & Set Theory
- See
- 条件性概率
- 概率
- given
- determined
- Bayes’s 定理
- without
source_synopsis_en: Axiom of Determinacy is presented as a central concept associated with Foundations, Logic & Set Theory.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 7a689fdbd6ed68e98dfce8c82815dffcdafee79fd791caca06b1f2b19caa587b
source_character_count: null
content_path: cn/foundations/concept-determinacy-axiom.md
relations:
- target: branch-foundations
  type: belongs_to
  label: 归属
  note: 决定性公理在本图中主要归入基础、逻辑与集合。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-choice-axiom
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“决定性公理”显式引用“选择公理（III.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 182
  count: 1
  evidence_en:
  - 'It is not too hard to construct nondetermined games, but the constructions use the axiom of choice [III.1]: roughly speaking,
    one can well-order all possible strate-'
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“决定性公理”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 182
  count: 1
  evidence_en:
  - See normed spaces and banach spaces [III.62]
- target: field-set-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“决定性公理”显式引用“集合论（IV.22）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 182
  count: 1
  evidence_en:
  - minacy are closely connected with the theory of large cardinals. For more details, see set theory [IV.22]. Banach Spaces
- target: concept-zf-axioms
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“决定性公理”显式引用“策梅洛–弗兰克尔公理（III.99）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 182
  count: 1
  evidence_en:
  - is a rather interesting axiom when it is added to the zermelo-fraenkel axioms [III.99] without choice. It turns out, for
    example, to imply that many sets of
math_content_version: 0.5.0
source_catalog_id: concept-determinacy-axiom
definition_count: 1
theory_statement_count: 5
formula_count: 5
concept_marker_count: 8
expanded_reference_count: 4
formula_confidence:
  high: 3
  medium: 2
---

# 决定性公理

> English: **Axiom of Determinacy**

## 概览

断言某些无限二人博弈中必有一方拥有制胜策略，与选择公理形成深刻对照。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**基础、逻辑与集合**
- 原书位置：**III.2**
- 书中页码：**159**
- PDF 页码：**182**

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？

## 直接联系

- **归属** → **基础、逻辑与集合**：决定性公理在本图中主要归入基础、逻辑与集合。
- **书内交叉引用** → **选择公理**：原书在“决定性公理”中显式指向“选择公理”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“决定性公理”中显式指向“赋范空间与巴拿赫空间”（聚合 1 次）。
- **书内交叉引用** → **集合论**：原书在“决定性公理”中显式指向“集合论”（聚合 1 次）。
- **书内交叉引用** → **策梅洛–弗兰克尔公理**：原书在“决定性公理”中显式指向“策梅洛–弗兰克尔公理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 决定性公理：完整数学理论卡

> English: **The Axiom of Determinacy**

## 来源与覆盖

- **原书位置:** III.2
- **数学分支:** foundations
- **定义陈述:** 1
- **理论陈述:** 5
- **公式:** 5
- **概念标记:** 8
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. determined

- **英文术语:** determined
- **证据位置:** PDF p.182; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“determined”： one of the two players has a winning strategy。

**原文严谨表述：**

> The resulting game is called determined if one of the two players has a winning strategy.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.182 · `high`

$$
P[A \land B] P[A \land B] = P[A|B] P[B]. Now
$$

- **原始转写:** `P[A ∧B] P[A ∧B] = P[A|B] P[B]. Now`
- **英文上下文:** object is now to ensure that the sequence produced is one of the sequences in S, and B’s object is to ensure one of the two players has a winning strategy. As we have seen, the game is certainly determined when S is
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.182 · `medium`

$$
P[B \land A]
$$

- **原始转写:** `P[B ∧A]`
- **英文上下文:** object is now to ensure that the sequence produced is one of the sequences in S, and B’s object is to ensure one of the two players has a winning strategy. As we have seen, the game is certainly determined when S is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.182 · `medium`

$$
P[A \land B]
$$

- **原始转写:** `P[A ∧B]`
- **英文上下文:** since the left-hand side is P[A ∧B] and the right-hand
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.182 · `high`

$$
P[H_{3}|C = n]
$$

- **原始转写:** `P[H3|C = n]`
- **英文上下文:** ability P[H3|C = n], but we would like to know the
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.182 · `high`

$$
P[C = n|H_{3}]
$$

- **原始转写:** `P[C = n|H3]`
- **英文上下文:** reverse, namely P[C = n|H3]. Bayes’s theorem tells us
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公理 · PDF p.182 · `high`

**中文导读：** 这是“决定性公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Axiom of Determinacy Consider the following “infinite game.” Two players, A and B, take turns to name natural numbers, with A going first, say.

### T2. 公理 · PDF p.182 · `high`

**中文导读：** 这是“决定性公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (It is an instructive exercise to see where the plausible-seeming argument, “If A does not have a winning strategy, then A cannot force a win, so B must have a winning strategy,” breaks down.) It is not too hard to construct nondetermined games, but the constructions use the axiom of choice [III.1]: roughly speaking, one can well-order all possible strategies so that each one has fewer predecessors than there are infinite sequences, and select sequences to belong to S or its complement in a way that stops each strategy in turn from being a winning strategy for either player.

### T3. 公理 · PDF p.182 · `high`

**中文导读：** 这是“决定性公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The axiom of determinacy states that all games are determined.

### T4. 公理 · PDF p.182 · `high`

**中文导读：** 这是“决定性公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It contradicts the axiom of choice, but it is a rather interesting axiom when it is added to the zermelo-fraenkel axioms [III.99] without choice.

### T5. 公理 · PDF p.182 · `high`

**中文导读：** 这是“决定性公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Variants of the axiom of determinacy are closely connected with the theory of large cardinals.


## 数学概念清单

- **See — See** · PDF p.182
- **条件性概率 — conditional probability** · PDF p.182
- **概率 — probability of** · PDF p.182
- **given — given** · PDF p.182
- **determined — determined** · PDF p.182
- **Bayes’s 定理 — Bayes’s theorem** · PDF p.182
- **决定性公理 — axiom of determinacy** · PDF p.182
- **without — without** · PDF p.182

## 展开的原书交叉引用

### R1. 选择公理 (III.1)

- **对应英文:** The Axiom of Choice
- **图谱节点:** `concept-choice-axiom`
- **出现次数:** 1
- **证据 PDF 页:** 182
> 原文在 PDF 第 182 页显式引用“选择公理（III.1）”。

### R2. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 182
> 原文在 PDF 第 182 页显式引用“赋范空间与巴拿赫空间（III.62）”。

### R3. 策梅洛-弗兰克尔公理 (III.99)

- **对应英文:** The Zermelo-Fraenkel Axioms
- **图谱节点:** `concept-zf-axioms`
- **出现次数:** 1
- **证据 PDF 页:** 182
> 原文在 PDF 第 182 页显式引用“策梅洛-弗兰克尔公理（III.99）”。

### R4. 集合论 (IV.22)

- **对应英文:** Set Theory
- **图谱节点:** `field-set-theory`
- **出现次数:** 1
- **证据 PDF 页:** 182
> 原文在 PDF 第 182 页显式引用“集合论（IV.22）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
