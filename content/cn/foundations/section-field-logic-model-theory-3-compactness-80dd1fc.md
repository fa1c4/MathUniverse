---
id: section-field-logic-model-theory-3-compactness-80dd1fc
lang: cn
name: 紧致性
name_other: Compactness
name_cn: 紧致性
name_en: Compactness
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“紧致性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“紧致性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Logic and Model Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Compactness.” It is indexed as part of Foundations, Logic & Set Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- satisfiable
- consistent
- infinitesimal
- 有限的理论
- 域
- characteristic
- characteristic zero
- algebraically closed
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: IV.23 §3
book_page: 639
book_page_end: 640
pdf_page: 662
pdf_page_end: 663
author: David Marker
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#a78bfa'
keywords:
- 紧致性
- Compactness
- IV.23 §3
- 逻辑与模型论
- Logic and Model Theory
- satisfiable
- consistent
- infinitesimal
- 有限的理论
- 域
- characteristic
- characteristic zero
- algebraically closed
source_synopsis_en: ''
outline: []
parent: field-logic-model-theory
parent_article: field-logic-model-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 66b359accd95ebacb625907e5064435004b3619cfc38b7ee069934b1049b0199
source_character_count: 6835
content_path: cn/foundations/section-field-logic-model-theory-3-compactness-80dd1fc.md
relations:
- target: field-logic-model-theory
  type: belongs_to
  label: 归属
  note: “紧致性”是“逻辑与模型论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-algebraic-geometry
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“紧致性”显式引用“代数几何（IV.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 663
  count: 1
  evidence_en:
  - exist. However, good explicit bounds were recently discovered—see algebraic geometry [IV.4] for more details.
- target: result-fundamental-algebra
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“紧致性”显式引用“代数基本定理（V.13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 663
  count: 1
  evidence_en:
  - polynomial with coefficients in the field has a root in the field. ( the fundamental theorem of algebra [V.13] is the
    assertion that C is an algebraically closed field.)
- target: result-nullstellensatz
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“紧致性”显式引用“希尔伯特零点定理（V.17）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 663
  count: 1
  evidence_en:
  - next result allows us to deduce from hilbert’s nullstellensatz [V.17] a stronger “quantitative version.” It is our first
    example of a statement that does not appear
math_content_version: 0.5.0
source_catalog_id: section-field-logic-model-theory-3-compactness-80dd1fc
definition_count: 8
theory_statement_count: 12
formula_count: 11
concept_marker_count: 8
expanded_reference_count: 3
formula_confidence:
  high: 5
  low: 6
---

# 紧致性

> English: **Compactness**

## 概览

本节围绕“紧致性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“逻辑与模型论”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**IV.23 §3**
- 书中页码：**639**
- PDF 页码：**662**
- 作者：**David Marker**
- 所属文章：**逻辑与模型论** / Logic and Model Theory

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **逻辑与模型论**：“紧致性”是“逻辑与模型论”之下的原文章节节点。
- **书内交叉引用** → **代数几何**：原书在“紧致性”中显式指向“代数几何”（聚合 1 次）。
- **书内交叉引用** → **代数基本定理**：原书在“紧致性”中显式指向“代数基本定理”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特零点定理**：原书在“紧致性”中显式指向“希尔伯特零点定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Compactness：完整数学理论卡

> English: **Compactness**

## 来源与覆盖

- **原书位置:** IV.23 §3
- **数学分支:** foundations
- **定义陈述:** 8
- **理论陈述:** 12
- **公式:** 11
- **概念标记:** 8
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. satisfiable

- **英文术语:** satisfiable
- **证据位置:** PDF p.662-663; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“satisfiable”： there are structures that satisfy all of the sentences in T (that is, if T has a model), and we call T consistent if we cannot derive a contradiction from T 。

**原文严谨表述：**

> Compactness A theory T is called satisfiable if there are structures that satisfy all of the sentences in T (that is, if T has a model), and we call T consistent if we cannot derive a contradiction from T.

### D2. satisfiable

- **英文术语:** satisfiable
- **证据位置:** PDF p.662-663; confidence `medium`

**中文结构化表述：** “satisfiable”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The reason this is true is that if T is not satisfiable then it is inconsistent (as we have just seen), which means that a contradiction can be proved from T.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.662-663; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> We also extend our earlier notation M 2 φ from single formulas to collections of formulas, so if M is an L -structure and T is an L -theory, then M 2 T means that every sentence of T is true in M, or in other words that M is a model of T.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.662-663; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> There exists an L exp -structure M containing an infinite element a (which means that a > 1, a > 1 + 1, a > 1 + 1 + 1, etc.), such that M 2 Th (R exp).

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.662-663; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To prove this, we add one more constant symbol c to our language and consider the theory T that consists of all the statements of Th (R exp) (that is, all true statements about R exp), together with the infinite sequence of statements c > 1, c > 1 + 1, c > 1 + 1 + 1, and so on.

### D6. infinitesimal

- **英文术语:** infinitesimal
- **证据位置:** PDF p.662-663; confidence `medium`

**中文结构化表述：** “infinitesimal”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The element 1 /a will be an infinitesimal element of M (which means that it satisfies statements that effectively say that it is smaller than 1 /n for every positive integer n).

### D7. 有限的理论

- **英文术语:** theory of finite
- **证据位置:** PDF p.662-663; confidence `medium`

**中文结构化表述：** “有限的理论”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call T the theory of finite fields.

### D8. Definition 8

- **英文术语:** Definition 8
- **证据位置:** PDF p.662-663; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To prove it, we look at the theory T ′ that consists of T together with the statements 1 + 1 ̸= 0, 1 + 1 + 1 ̸= 0, and so on.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.662 · `high`

$$
c > 1, c > 1 + 1,
$$

- **原始转写:** `c > 1, c > 1 + 1,`
- **英文上下文:** the infinite sequence of statements c > 1, c > 1 + 1,
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.662 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
c > 1 + 1 +
```

- **原始转写:** `c > 1 + 1 +`
- **英文上下文:** c > 1 + 1 + 1, and so on. If Δ is any finite subset of T,
- **转写说明:** expression appears truncated

### F3. inequality · PDF p.663 · `high`

$$
c > 1+1+\cdot \cdot \cdot +1
$$

- **原始转写:** `c > 1+1+· · ·+1`
- **英文上下文:** satisfy all the statements of the form c > 1+1+· · ·+1
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.663 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n = d =
```

- **原始转写:** `n = d =`
- **英文上下文:** our attention to the case n = d = 2. This is just for
- **转写说明:** expression appears truncated

### F5. equation-or-identity · PDF p.663 · `high`

$$
F_{i} = a_{i}X^{2} + b_{i}Y^{2} + c_{i}XY + d_{i}X + e_{i}Y + f_{i}.
$$

- **原始转写:** `Fi = aiX2+ biY2+ ciXY + diX + eiY + fi.`
- **英文上下文:** notational simplicity: the proof is almost identical in larger cases. For each i between 1 and m let For each k write down a formula φk that asserts that there are no polynomials G1,..., Gm with degree at
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.663 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= L(+, \cdot , 0, 1)
```

- **原始转写:** `= L(+, ·, 0, 1)`
- **英文上下文:** For another example, let Lrng = L(+, ·, 0, 1) be the
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.663 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+ 1 + \cdot \cdot \cdot + 1 =
```

- **原始转写:** `+ 1 + · · · + 1 =`
- **英文上下文:** prime) such that 1 + 1 + · · · + 1 = 0 in the field, where
- **转写说明:** expression appears truncated

### F8. equation-or-identity · PDF p.663 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G_{i}F_{i} =
```

- **原始转写:** `GiFi =`
- **英文上下文:** no common zero, but it is impossible to find polynomials G1,..., Gm such that Hilbert’s Nullstellensatz. Notice that in the above argument we did not say
- **转写说明:** expression appears truncated

### F9. equation-or-identity · PDF p.663 · `low`

$$
+ 1 \ne
$$

- **原始转写:** `+ 1 ̸=`
- **英文上下文:** with the statements 1 + 1 ̸= 0, 1 + 1 + 1 ̸= 0, and so on.
- **转写说明:** expression appears truncated

### F10. equation-or-identity · PDF p.663 · `low`

$$
+ 1 + 1 \ne
$$

- **原始转写:** `+ 1 + 1 ̸=`
- **英文上下文:** with the statements 1 + 1 ̸= 0, 1 + 1 + 1 ̸= 0, and so on.
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.663 · `high`

$$
g_{i}f_{i} = 1.
$$

- **原始转写:** `gifi = 1.`
- **英文上下文:** d and no common zero, then there are polynomials g1,..., gm of degree at most l such that IV. Branches of Mathematics
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.662-663 · `high`

**中文导读：** 这是“Compactness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But the completeness theorem then tells us that T ⊢ φ for every φ.

### T2. 定理 · PDF p.662-663 · `high`

**中文导读：** 这是“Compactness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This way of reformulating the completeness theorem has the following simple consequence, called the compactness theorem, which turns out to be surprisingly important, as we shall see.

### T3. 定理 · PDF p.662-663 · `high`

**中文导读：** 这是“Compactness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Although the compactness theorem is an easy consequence of the completeness theorem, it has many immediate intriguing consequences and lies at the heart of many constructions in model theory.

### T4. 定理 · PDF p.662-663 · `high`

**中文导读：** 这是“Compactness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since we can model every finite subset Δ of T, the compactness theorem tells us that we can model T itself.

### T5. 定理 · PDF p.662-663 · `high`

**中文导读：** 这是“Compactness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By the compactness theorem T ′ is satisfiable, but a model of T clearly has to have characteristic zero.

### T6. 定理 · PDF p.662-663 · `high`

**中文导读：** 这是“Compactness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The compactness theorem can sometimes be used to show the existence of interesting algebraic bounds.

### T7. 定理 · PDF p.662-663 · `high`

**中文导读：** 这是“Compactness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (the fundamental theorem of algebra [V.13] is the assertion that C is an algebraically closed field.) Proposition.

### T8. 理论陈述 · PDF p.662-663 · `medium`

**中文导读：** 这是“Compactness”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To see how the proposition is proved, we will restrict our attention to the case n = d = 2.

### T9. 公式性陈述 · PDF p.662-663 · `medium`

**中文导读：** 这是“Compactness”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For each k write down a formula φ k that asserts that there are no polynomials G 1,..., G m with degree at F i G i.

### T10. 理论陈述 · PDF p.662-663 · `medium`

**中文导读：** 这是“Compactness”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If there is no positive integer l satisfying the conclusion of the proposition, then every finite subset of T is satisfiable.

### T11. 定理 · PDF p.662-663 · `high`

**中文导读：** 这是“Compactness”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Hence, by the compactness theorem, T is satisfiable.

### T12. 理论陈述 · PDF p.662-663 · `medium`

**中文导读：** 这是“Compactness”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is because the proof does not actually find a bound: it merely shows that some sort of bound must exist.


## 数学概念清单

- **satisfiable — satisfiable** · PDF p.662
- **consistent — consistent** · PDF p.662
- **infinitesimal — infinitesimal** · PDF p.663
- **有限的理论 — theory of finite** · PDF p.663
- **域 — fields** · PDF p.663
- **characteristic — characteristic** · PDF p.663
- **characteristic zero — characteristic zero** · PDF p.663
- **algebraically closed — algebraically closed** · PDF p.663

## 展开的原书交叉引用

### R1. 代数几何 (IV.4)

- **对应英文:** Algebraic Geometry
- **图谱节点:** `field-algebraic-geometry`
- **出现次数:** 1
- **证据 PDF 页:** 663
> 原文在 PDF 第 663 页显式引用“代数几何（IV.4）”。

### R2. 代数基本定理 (V.13)

- **对应英文:** The Fundamental Theorem of Algebra
- **图谱节点:** `result-fundamental-algebra`
- **出现次数:** 1
- **证据 PDF 页:** 663
> 原文在 PDF 第 663 页显式引用“代数基本定理（V.13）”。

### R3. 希尔伯特零点定理 (V.17)

- **对应英文:** Hilbert’s Nullstellensatz
- **图谱节点:** `result-nullstellensatz`
- **出现次数:** 1
- **证据 PDF 页:** 663
> 原文在 PDF 第 663 页显式引用“希尔伯特零点定理（V.17）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
