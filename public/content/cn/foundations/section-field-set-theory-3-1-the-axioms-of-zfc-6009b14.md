---
id: section-field-set-theory-3-1-the-axioms-of-zfc-6009b14
lang: cn
name: ZFC 公理
name_other: The Axioms of ZFC
name_cn: ZFC 公理
name_en: The Axioms of ZFC
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“ZFC 公理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“ZFC 公理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Set Theory,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “The Axioms of ZFC.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 函数
- class
- pairing axiom
- separation的axiom
- definable 性质
- 公理
- foundation
- ZFC的模型
- 集合的first-order 逻辑
- 变量
- 量词
- 逻辑 connec
- tives
- 集合
- 公式
- atomic 公式
- if与only if
- 是 ordinal与
- rank
- function-class
- pair ⟨ M
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.22 §3.1
book_page: 620
book_page_end: 621
pdf_page: 643
pdf_page_end: 644
author: Joan Bagaria
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- ZFC 公理
- The Axioms of ZFC
- IV.22 §3.1
- 集合论
- Set Theory
- 函数
- class
- pairing axiom
- separation的axiom
- definable 性质
- 公理
- foundation
- ZFC的模型
- 集合的first-order 逻辑
- 变量
- 量词
- 逻辑 connec
- tives
- 集合
- 公式
- atomic 公式
- if与only if
- 是 ordinal与
- rank
- function-class
- pair ⟨ M
source_synopsis_en: ''
outline: []
parent: section-field-set-theory-3-the-universe-of-all-sets-5098705
parent_article: field-set-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4506ee50e95c65bb98a4334b20a34cdbdfa4c5cc1c0dfb6662c508cd4b994109
source_character_count: 6094
content_path: cn/foundations/section-field-set-theory-3-1-the-axioms-of-zfc-6009b14.md
relations:
- target: section-field-set-theory-3-the-universe-of-all-sets-5098705
  type: belongs_to
  label: 归属
  note: “ZFC 公理”是“所有集合的宇宙”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“ZFC 公理”显式引用“Fields（I.3 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 643
  count: 1
  evidence_en:
  - 'tion of axioms for algebraic structures, e.g., the axioms for groups [I.3 §2.1], or fields [I.3 §2.2]: in both cases
    they give rules for creating new objects from old ones,'
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“ZFC 公理”显式引用“Groups（I.3 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 643
  count: 1
  evidence_en:
  - 'tion of axioms for algebraic structures, e.g., the axioms for groups [I.3 §2.1], or fields [I.3 §2.2]: in both cases
    they give rules for creating new objects from old ones,'
math_content_version: 0.5.0
source_catalog_id: section-field-set-theory-3-1-the-axioms-of-zfc-6009b14
definition_count: 8
theory_statement_count: 22
formula_count: 19
concept_marker_count: 21
expanded_reference_count: 2
formula_confidence:
  medium: 2
  low: 3
  high: 14
---

# ZFC 公理

> English: **The Axioms of ZFC**

## 概览

本节围绕“ZFC 公理”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“集合论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.22 §3.1**
- 书中页码：**620**
- PDF 页码：**643**
- 作者：**Joan Bagaria**
- 所属文章：**集合论** / Set Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **所有集合的宇宙**：“ZFC 公理”是“所有集合的宇宙”之下的原文章节节点。
- **书内交叉引用** → **域**：原书在“ZFC 公理”中显式指向“域”（聚合 1 次）。
- **书内交叉引用** → **群**：原书在“ZFC 公理”中显式指向“群”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Axioms of ZFC：完整数学理论卡

> English: **The Axioms of ZFC**

## 来源与覆盖

- **原书位置:** IV.22 §3.1
- **数学分支:** foundations
- **定义陈述:** 8
- **理论陈述:** 22
- **公式:** 19
- **概念标记:** 21
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. ZFC的模型

- **英文术语:** models of ZFC
- **证据位置:** PDF p.643-644; confidence `medium`

**中文结构化表述：** “ZFC的模型”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These are called models of ZFC.

### D2. ZFC的模型

- **英文术语:** models of ZFC
- **证据位置:** PDF p.643-644; confidence `medium`

**中文结构化表述：** “ZFC的模型”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Since, for reasons to be explained below, models of ZFC are x whose not easy to come by, one is also interested in models of fragments of ZFC: that is, of axiom systems A that consist of just some of the axioms of ZFC.

### D3. pair ⟨ M

- **英文术语:** a pair ⟨ M
- **证据位置:** PDF p.643-644; confidence `high`

**中文结构化表述：** “pair ⟨ M”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> A model of a fragment A of ZFC is defined to be a pair ⟨ M, E ⟩, where M is a nonempty set and E is a binary relation on M, IV.22.

### D4. if与only if

- **英文术语:** if and only if
- **证据位置:** PDF p.643-644; confidence `medium`

**中文结构化表述：** if与only if 的充要条件为：there exists w such that zEw and wEx 。

**原文严谨表述：**

> For example, if A includes the union axiom, then for every element x of M there must be an element y of M such that zEy if and only if there exists w such that zEw and wEx.

### D5. if与only if

- **英文术语:** if and only if
- **证据位置:** PDF p.643-644; confidence `medium`

**中文结构化表述：** if与only if 的充要条件为：the m th digit (counting from right to left) in the binary expansion of n is 1。

**原文严谨表述：**

> For example, take the pair ⟨ N, E ⟩, where mEn if and only if the m th digit (counting from right to left) in the binary expansion of n is 1.

### D6. 是 ordinal与

- **英文术语:** is an ordinal and
- **证据位置:** PDF p.643-644; confidence `high`

**中文结构化表述：** 是 ordinal与 的充要条件为：x is an ordinal and y = V x 。

**原文严谨表述：**

> To see this, consider the function defined by F(x) = y if and only if x is an ordinal and y = V x.

### D7. Definition 7

- **英文术语:** Definition 7
- **证据位置:** PDF p.643-644; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The range of F restricted to λ then consists of all V β with β < λ.

### D8. rank

- **英文术语:** rank
- **证据位置:** PDF p.643-644; confidence `high`

**中文结构化表述：** 原文将该对象命名为“rank”；严格条件见英文陈述。

**原文严谨表述：**

> This α is called the rank of X and it marks the stage of the cumulative hierarchy where X was formed.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.643 · `medium`

$$
{A, B}
$$

- **原始转写:** `{A, B}`
- **英文上下文:** the set {A, B} exists. In particular, {A} exists. Apply-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.643 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y = {\phi (u) :
```

- **原始转写:** `y = {φ(u) :`
- **英文上下文:** class1restricted to x, then there is a set y = {φ(u) :
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.643 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u \in x}.
```

- **原始转写:** `u ∈x}.`
- **英文上下文:** (iv) Replacement. If x is a set and φ is a functionclass1restricted to x, then there is a set y = {φ(u) : " (v) Union. For every set x, there is a set
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F4. mathematical-expression · PDF p.644 · `high`

$$
\langle V_{\omega}, \in \rangle
$$

- **原始转写:** `⟨Vω, ∈⟩`
- **英文上下文:** The set ⟨Vω, ∈⟩is a model of all the axioms of ZFC
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.644 · `high`

$$
\langle V_{\omega + \omega}, \in \rangle
$$

- **原始转写:** `⟨Vω+ω, ∈⟩`
- **英文上下文:** except infinity, and ⟨Vω+ω, ∈⟩is a model of ZFC except
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.644 · `high`

$$
V_{\omega + \omega + 1}
$$

- **原始转写:** `Vω+ω+1`
- **英文上下文:** equal ω+n. The range of φ belongs to Vω+ω+1 but not
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.644 · `high`

$$
V_{\omega + \omega}
$$

- **原始转写:** `Vω+ω`
- **英文上下文:** to Vω+ω because the ordinal ω + ω does not belong to
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.644 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
V_{\omega + n} .)
```

- **原始转写:** `Vω+n.)`
- **英文上下文:** any set Vω+n and Vω+ω is the union of the sets Vω+n.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.644 · `high`

$$
V_{\omega + n}
$$

- **原始转写:** `Vω+n`
- **英文上下文:** any set Vω+n and Vω+ω is the union of the sets Vω+n.)
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.644 · `medium`

$$
\neg \varphi, (\varphi \land \psi ), (\varphi \lor \psi ),
$$

- **原始转写:** `¬ϕ, (ϕ ∧ψ), (ϕ ∨ψ),`
- **英文上下文:** and ψ are formulas, then so are ¬ϕ, (ϕ ∧ψ), (ϕ ∨ψ),
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.644 · `high`

$$
(\varphi \to \psi ), (\varphi \leftrightarrow \psi ), \forall x\varphi, \text{and} \exists x\varphi
$$

- **原始转写:** `(ϕ →ψ), (ϕ ↔ψ), ∀xϕ, and ∃xϕ`
- **英文上下文:** and ψ are formulas, then so are ¬ϕ, (ϕ ∧ψ), (ϕ ∨ψ), The other way of thinking of the ZFC axioms is that they tell us how to build up the hierarchy of the Vαs. are the formal counterpart of sentences in English (or
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.644 · `high`

$$
V_{\alpha + 1}
$$

- **原始转写:** `Vα+1`
- **英文上下文:** set axiom is what we use to get from Vα to Vα+1. The
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.644 · `high`

$$
F(x) = y
$$

- **原始转写:** `F(x) = y`
- **英文上下文:** sider the function defined by F(x) = y if and only if
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.644 · `high`

$$
y = V_{x}
$$

- **原始转写:** `y = Vx`
- **英文上下文:** x is an ordinal and y = Vx. The range of F restricted
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.644 · `high`

$$
\forall x\exists y x \in y
$$

- **原始转写:** `∀x∃y x ∈y`
- **英文上下文:** For example, the formula ∀x∃y x ∈y is true in all
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.644 · `high`

$$
\exists x\forall y y \in x
$$

- **原始转写:** `∃x∀y y ∈x`
- **英文上下文:** models ⟨M, E⟩of ZFC, while the formula ∃x∀y y ∈x is
- **转写说明:** clean mathematical typography

### F17. definition · PDF p.644 · `high`

$$
X \in V_{\alpha + 1}
$$

- **原始转写:** `X ∈Vα+1`
- **英文上下文:** there is a first α such that X ∈Vα+1. This α is called the
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.644 · `high`

$$
y = {x}
$$

- **原始转写:** `y = {x}`
- **英文上下文:** depends on the fact that the statement y = {x} can
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.644 · `high`

$$
\forall z(z \in y \leftrightarrow z = x)
$$

- **原始转写:** `∀z(z ∈y ↔z = x)`
- **英文上下文:** be expressed by the formula ∀z(z ∈y ↔z = x). It is
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Usually a further axiom appears on this list, called the pairing axiom.

### T2. 理论陈述 · PDF p.643-644 · `medium`

**中文导读：** 这是“The Axioms of ZFC”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It asserts that for any two sets A and B the set {A, B} exists.

### T3. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Applying the union axiom to the set {A, B} one then gets the union A ∪ B of A and B.

### T4. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Another important axiom that appeared in Zermelo’s original list, one that is both natural and very useful, is the axiom of separation.

### T5. 理论陈述 · PDF p.643-644 · `medium`

**中文导读：** 这是“The Axioms of ZFC”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It states that for every set A and every definable property P, the set of elements of A that have the property P is also a set.

### T6. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But this axiom is a consequence of the axiom of replacement, so there is no need to include it in the list.

### T7. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Using the axiom of separation one can easily prove the existence of the empty set ∅, as well as the intersection A ∩ B and difference A - B of any two sets A and B.

### T8. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The axiom of regularity is also known as the axiom of foundation and it is usually stated as follows: every nonempty set X has an ∈ -minimal element, i.e., an element that no element of X belongs to.

### T9. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We chose the formulation in terms of the V α s to stress the fact that this is a natural axiom based on the construction of the universe of all sets.

### T10. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since, for reasons to be explained below, models of ZFC are x whose not easy to come by, one is also interested in models of fragments of ZFC: that is, of axiom systems A that consist of just some of the axioms of ZFC.

### T11. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, if A includes the union axiom, then for every element x of M there must be an element y of M such that zEy if and only if there exists w such that zEw and wEx.

### T12. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (If we replaced E by ∈ and “element of M ” by “set” in the last sentence, then we would recover the usual union axiom.) The set ⟨ V ω, ∈⟩ is a model of all the axioms of ZFC except infinity, and ⟨ V ω + ω, ∈⟩ is a model of ZFC except replacement.

### T13. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is a model of ZFC without the axiom of infinity, as the reader may care to check.

### T14. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Axiom (i), the axiom of extensionality, states that a set is something entirely determined by its elements.

### T15. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The powerset axiom is what we use to get from V α to V α + 1.

### T16. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The axiom of infinity allows the construction to go into the transfinite.

### T17. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, in the context of the other ZFC axioms, this axiom is equivalent to the assertion that ω exists.

### T18. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The axiom of replacement is used to continue the construction of V at limit stages λ.

### T19. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By the axiom of replacement these sets form a set.

### T20. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Now, by an application of the union axiom to this set one obtains V λ.

### T21. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Finally, the axiom of regularity states that all sets are obtained in this way: that is, the universe of all sets is precisely V.

### T22. 公理 · PDF p.643-644 · `high`

**中文导读：** 这是“The Axioms of ZFC”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The axiom of choice is equivalent, in the context of the other ZFC axioms, to the well-ordering principle.


## 数学概念清单

- **函数 — function-** · PDF p.643
- **class — class** · PDF p.643
- **pairing axiom — pairing axiom** · PDF p.643
- **separation的axiom — axiom of separation** · PDF p.643
- **definable 性质 — definable property** · PDF p.643
- **公理 — axiom** · PDF p.643
- **foundation — of foundation** · PDF p.643
- **ZFC的模型 — models of ZFC** · PDF p.643
- **集合的first-order 逻辑 — first-order logic for sets** · PDF p.644
- **变量 — variables** · PDF p.644
- **量词 — quantifiers** · PDF p.644
- **逻辑 connec — logical connec-** · PDF p.644
- **tives — tives** · PDF p.644
- **集合 — for sets** · PDF p.644
- **公式 — formula** · PDF p.644
- **atomic 公式 — atomic formulas** · PDF p.644
- **if与only if — if and only if** · PDF p.644
- **是 ordinal与 — is an ordinal and** · PDF p.644
- **rank — rank** · PDF p.644
- **function-class — function-class** · PDF p.644
- **pair ⟨ M — a pair ⟨ M** · PDF p.643

## 展开的原书交叉引用

### R1. Groups (I.3 §2.1)

- **对应英文:** Groups
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **出现次数:** 1
- **证据 PDF 页:** 643
> 原文在 PDF 第 643 页显式引用“Groups（I.3 §2.1）”。

### R2. Fields (I.3 §2.2)

- **对应英文:** Fields
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f`
- **出现次数:** 1
- **证据 PDF 页:** 643
> 原文在 PDF 第 643 页显式引用“Fields（I.3 §2.2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
