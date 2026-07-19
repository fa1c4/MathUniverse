---
id: section-field-logic-model-theory-6-the-random-graph-65902ba
lang: cn
name: 随机图
name_other: The Random Graph
name_cn: 随机图
name_en: The Random Graph
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“随机图”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“随机图”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Random Graph.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 同构
- 非
- every
- count
- able
- zero
- 一个law
- 模型论与代数 Geom
- Geo的etry. 引言 E. Hrushovski’s 证明
- metric Mordell-Lang 猜想
- 模型论
- 模型论：引言
- 域
- 模型论. 引言中的Course
- 当代数理逻辑
- 数理逻辑
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.23 §6
book_page: 645
book_page_end: 647
pdf_page: 668
pdf_page_end: 670
author: David Marker
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 随机图
- The Random Graph
- IV.23 §6
- 逻辑与模型论
- Logic and Model Theory
- 同构
- 非
- every
- count
- able
- zero
- 一个law
- 模型论与代数 Geom
- Geo的etry. 引言 E. Hrushovski’s 证明
- metric Mordell-Lang 猜想
- 模型论
- 模型论：引言
- 域
- 模型论. 引言中的Course
- 当代数理逻辑
- 数理逻辑
source_synopsis_en: ''
outline: []
parent: field-logic-model-theory
parent_article: field-logic-model-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 7213e78273329486c2ab54da7e8de48e465be0e1481613f71008ec2aa06c0ead
source_character_count: 9211
content_path: cn/foundations/section-field-logic-model-theory-6-the-random-graph-65902ba.md
relations:
- target: field-logic-model-theory
  type: belongs_to
  label: 归属
  note: “随机图”是“逻辑与模型论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“随机图”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 668
  count: 1
  evidence_en:
  - Model-theoretic methods give interesting information about random graphs [III.34]. Suppose we construct a graph as follows.
    The vertex set is the set N of all natu-
math_content_version: 0.5.0
source_catalog_id: section-field-logic-model-theory-6-the-random-graph-65902ba
definition_count: 4
theory_statement_count: 12
formula_count: 16
concept_marker_count: 16
expanded_reference_count: 1
formula_confidence:
  high: 14
  low: 1
  medium: 1
---

# 随机图

> English: **The Random Graph**

## 概览

本节围绕“随机图”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.23 §6**
- 书中页码：**645**
- PDF 页码：**668**
- 作者：**David Marker**
- 所属文章：**逻辑与模型论** / Logic and Model Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **逻辑与模型论**：“随机图”是“逻辑与模型论”之下的原文章节节点。
- **书内交叉引用** → **图**：原书在“随机图”中显式指向“图”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Random Graph：完整数学理论卡

> English: **The Random Graph**

## 来源与覆盖

- **原书位置:** IV.23 §6
- **数学分支:** foundations
- **定义陈述:** 4
- **理论陈述:** 12
- **公式:** 16
- **概念标记:** 16
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.668-670; confidence `medium`

**中文结构化表述：** 的充要条件为：we get heads。

**原文严谨表述：**

> To decide whether we will have an edge between x and y (with x ̸= y) we flip a coin, putting an edge there if and only if we get heads.

### D2. 同构

- **英文术语:** isomorphism
- **证据位置:** PDF p.668-670; confidence `high`

**中文结构化表述：** 同构 的充要条件为：f(x) is joined to f(y) in G 2 。

**原文严谨表述：**

> Recall that an isomorphism between G 1 and G 2 means a bijection f from the vertex set of G 1 to the vertex set of G 2 such that x is joined to y in G 1 if and only if f(x) is joined to f(y) in G 2.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.668-670; confidence `medium`

**中文结构化表述：** 的充要条件为：the original vertices are。

**原文严谨表述：**

> (The particular cases we use here are Φ 1, 0 and Φ 0, 1.) It is tempting to continue finding images for a 2, a 3, and so on, in each case using the extension property to make sure that the images are joined to each other if and only if the original vertices are.

### D4. 一个law

- **英文术语:** one law
- **证据位置:** PDF p.668-670; confidence `high`

**中文结构化表述：** 原文将该对象命名为“一个law”；严格条件见英文陈述。

**原文严谨表述：**

> The following result is called a zeroone law.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.668 · `high`

$$
x \ne y
$$

- **原始转写:** `x ̸= y`
- **英文上下文:** between x and y (with x ̸= y) we flip a coin, putting an
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.668 · `high`

$$
f(a_{0})
$$

- **原始转写:** `f(a0)`
- **英文上下文:** G2. Let us set f(a0) to be b0. Next, we choose an image
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.668 · `high`

$$
p = 1 -2^{- (n + m)}
$$

- **原始转写:** `p = 1 -2-(n+m)`
- **英文上下文:** desired property is p = 1 -2-(n+m). Therefore, if we
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.668 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Phi _{0 , 1} .)
```

- **原始转写:** `Φ0,1.)`
- **英文上下文:** we use here are Φ1,0 and Φ0,1.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. equation-or-identity · PDF p.668 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= L(∼)
```

- **原始转写:** `= L(∼)`
- **英文上下文:** retic way. Let Lg = L(∼), where “∼” is a binary relation
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.668 · `high`

$$
(iii)(ii) \forall \forall \Phi _{n,m}xx \neg \forall fory x(x ∼ n, m ∼x)y; \to \ge y0. ∼x;
$$

- **原始转写:** `(iii)(ii) ∀ ∀ Φn,mxx ¬∀ fory x(x ∼ n, m ∼x)y; → ⩾y0. ∼x;`
- **英文上下文:** way we build the desired isomorphism. It was not essential to use model theory to prove the Corollary. For any Lg-sentence φ either φ is true in Here Φn,m is the sentence
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.668 · `high`

$$
\forall x_{1} \cdot \cdot \cdot \forall x_{n}\forall y_{1} \cdot \cdot \cdot \forall y_{m}
$$

- **原始转写:** `∀x1 · · · ∀xn∀y1 · · · ∀ym`
- **英文上下文:** every model of T or ¬φ is true in every model of T. Moreover, there is an algorithm that will tell us which of φ or ¬φ is true in every model of T. n
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.668 · `high`

$$
x_{i} \ne y_{j} \to \exists z
$$

- **原始转写:** `xi ̸= yj →∃z`
- **英文上下文:** m n xi ∼z ¬(yi ∼z)
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.668 · `high`

$$
\neg (y_{i} ∼z)
$$

- **原始转写:** `¬(yi ∼z)`
- **英文上下文:** xi ̸= yj →∃z xi ∼z. ∧
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.668 · `high`

$$
i=1
$$

- **原始转写:** `i=1`
- **英文上下文:** i=1 j=1 ing of the compactness theorem, which allows one to
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.668 · `high`

$$
i=1j=1
$$

- **原始转写:** `i=1j=1`
- **英文上下文:** ∧ To prove this, one first applies a slight strengtheni=1
- **转写说明:** clean mathematical typography

### F12. probability · PDF p.669 · `medium`

$$
{1, 2,..., N}
$$

- **原始转写:** `{1, 2,..., N}`
- **英文上下文:** tices {1, 2,..., N}. We consider the probability measure
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. probability · PDF p.669 · `high`

$$
p_{N} (\phi )
$$

- **原始转写:** `pN(φ)`
- **英文上下文:** sentence φ, let us write pN(φ) for the probability that
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.669 · `high`

$$
p_{N} (\Phi _{n,m} )
$$

- **原始转写:** `pN(Φn,m)`
- **英文上下文:** bility pN(Φn,m) tends to 1. Therefore, for any fixed M,
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.669 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Phi _{n,m} with n, m \le M.
```

- **原始转写:** `Φn,m with n, m ⩽M.`
- **英文上下文:** if N is sufficiently large, then with very high probability a random graph on N vertices satisfies all the axioms This observation allows us to use the theory T to get a good understanding of the asymptotic properties of
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.669 · `high`

$$
p_{N} (\neg \phi )
$$

- **原始转写:** `pN(¬φ)`
- **英文上下文:** and shows that pN(¬φ) tends to 1, which implies that
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.668-670 · `medium`

**中文导读：** 这是“The Random Graph”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The argument above shows that with probability 1 the random graphs we constructed are models of T.

### T2. 定理 · PDF p.668-670 · `high`

**中文导读：** 这是“The Random Graph”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This will be an immediate consequence of the following theorem.

### T3. 定理 · PDF p.668-670 · `high`

**中文导读：** 这是“The Random Graph”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To prove this, one first applies a slight strengthening of the compactness theorem, which allows one to conclude that if the result is false then there are countable models G 1 and G 2 of T such that φ is true in G 1 and ¬ φ is true in G 2.

### T4. 定理 · PDF p.668-670 · `high`

**中文导读：** 这是“The Random Graph”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But this shows that G 1 and G 2 are not isomorphic, and therefore directly contradicts the previous theorem.

### T5. 定理 · PDF p.668-670 · `high`

**中文导读：** 这是“The Random Graph”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By the completeness theorem, one or other of the statements has a proof, so we will eventually find either a proof of φ or a proof of ¬ φ.

### T6. 公理 · PDF p.668-670 · `high`

**中文导读：** 这是“The Random Graph”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An easy variant of the argument for infinite graphs shows that for each extension axiom Φ n,m, the probability p N (Φ n,m) tends to 1.

### T7. 理论陈述 · PDF p.668-670 · `high`

**中文导读：** 这是“The Random Graph”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The following result is called a zeroone law.

### T8. 定理 · PDF p.668-670 · `high`

**中文导读：** 这是“The Random Graph”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In the first case, by the completeness theorem there must be a proof of φ from T.

### T9. 理论陈述 · PDF p.668-670 · `medium`

**中文导读：** 这是“The Random Graph”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The same argument holds if ¬ φ is true in every model of T and shows that p N (¬ φ) tends to 1, which implies that p N (φ) tends to 0.

### T10. 定理 · PDF p.668-670 · `high`

**中文导读：** 这是“The Random Graph”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Combining this simple observation with the theorem we can deduce that the property “contains at least as many edges as nonedges” cannot be expressed by a first-order formula in L g.

### T11. 猜想 · PDF p.668-670 · `high`

**中文导读：** 这是“The Random Graph”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Hrushovski used these ideas to give a model-theoretic proof of the Mordell-Lang conjecture for function fields in Diophantine geometry.

### T12. 猜想 · PDF p.668-670 · `high`

**中文导读：** 这是“The Random Graph”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Hrushovski’s Proof of the Geometric Mordell-Lang Conjecture.


## 数学概念清单

- **同构 — isomorphism** · PDF p.668
- **非 — not** · PDF p.668
- **every — every** · PDF p.668
- **count — count-** · PDF p.669
- **able — able** · PDF p.669
- **zero — zero-** · PDF p.669
- **一个law — one law** · PDF p.669
- **模型论与代数 Geom — Model Theory and Algebraic Geom-** · PDF p.669
- **Geo的etry. 引言 E. Hrushovski’s 证明 — etry. An Introduction to E. Hrushovski’s Proof of the Geo-** · PDF p.669
- **metric Mordell-Lang 猜想 — metric Mordell-Lang Conjecture** · PDF p.669
- **模型论 — Model Theory** · PDF p.669
- **模型论：引言 — Model Theory: An Introduction** · PDF p.669
- **域 — of Fields** · PDF p.669
- **模型论. 引言中的Course — A Course in Model Theory. An Introduction** · PDF p.669
- **当代数理逻辑 — to Contemporary Mathematical Logic** · PDF p.669
- **数理逻辑 — Mathematical Logic** · PDF p.669

## 展开的原书交叉引用

### R1. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 668
> 原文在 PDF 第 668 页显式引用“图（III.34）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
