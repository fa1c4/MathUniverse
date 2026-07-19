---
id: concept-braid-groups
lang: cn
name: 辫群
name_other: Braid Groups
name_cn: 辫群
name_en: Braid Groups
kind: concept
kind_label: 数学概念
branch: algebra
branch_name: 代数
summary: 把若干股线的编织按连续变形分类所得的群，连接群论、拓扑与量子理论。
summary_cn: 把若干股线的编织按连续变形分类所得的群，连接群论、拓扑与量子理论。
summary_en: Braid Groups is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- F. E. . Johnson
- braid
- braid isotopy
- trivial
- 一般线性群
- 非
- 经典群
- 线性群
- 李群
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: III.4
book_page: 160
book_page_end: 161
pdf_page: 183
pdf_page_end: 184
author: F. E. A. Johnson
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 辫群
- Braid Groups
- III.4
- 代数
- Algebra
- F. E. . Johnson
- braid
- braid isotopy
- trivial
- 一般线性群
- 非
- 经典群
- 线性群
- 李群
source_synopsis_en: Braid Groups is presented as a central concept associated with Algebra. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 2b8eba3e7577179383d67c3fdeaa96f25bb88b120bd207e565611b7491005bdc
source_character_count: null
content_path: cn/algebra/concept-braid-groups.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 辫群在本图中主要归入代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-geometric-group-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辫群”显式引用“几何与组合群论（IV.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 184
  count: 1
  evidence_en:
  - (see geometric and combinatorial group theory [IV.10]). For B n , Artin solved this problem geometrically, by “combing
    the braid.” An alternative algebraic
- target: concept-knot-polynomials
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辫群”显式引用“结多项式（III.44）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 183
  count: 1
  evidence_en:
  - in two-dimensional projection in a similar manner to knot diagrams [III.44], are given in figure 1. As the diagrams suggest,
    we insist that the strings
- target: concept-permutation-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辫群”显式引用“置换群（III.68）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 184
  count: 1
  evidence_en:
  - Figure 4 The generator σ i . permutations [III.68] of { 1 , . . . , n } . Indeed, any braid determines a permutation by
    the rule
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“辫群”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 183
  count: 1
  evidence_en:
  - 'the “same” braid. This notion of “sameness” is an equivalence relation [I.2 §2.3] called braid isotopy . Braids may be
    composed as follows: arrange a pair of'
math_content_version: 0.5.0
source_catalog_id: concept-braid-groups
definition_count: 1
theory_statement_count: 3
formula_count: 9
concept_marker_count: 9
expanded_reference_count: 4
formula_confidence:
  high: 7
  medium: 1
  low: 1
---

# 辫群

> English: **Braid Groups**

## 概览

把若干股线的编织按连续变形分类所得的群，连接群论、拓扑与量子理论。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**代数**
- 原书位置：**III.4**
- 书中页码：**160**
- PDF 页码：**183**
- 作者：**F. E. A. Johnson**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 直接联系

- **归属** → **代数**：辫群在本图中主要归入代数。
- **书内交叉引用** → **几何与组合群论**：原书在“辫群”中显式指向“几何与组合群论”（聚合 1 次）。
- **书内交叉引用** → **结多项式**：原书在“辫群”中显式指向“结多项式”（聚合 1 次）。
- **书内交叉引用** → **置换群**：原书在“辫群”中显式指向“置换群”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“辫群”中显式指向“关系”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 辫群：完整数学理论卡

> English: **Braid Groups**

## 来源与覆盖

- **原书位置:** III.4
- **数学分支:** algebra
- **定义陈述:** 1
- **理论陈述:** 3
- **公式:** 9
- **概念标记:** 9
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.183-184; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These relations have subsequently acquired importance in statistical physics, where they are known as the Yang-Baxter equations.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.183 · `high`

$$
(\sigma _{i})_{1 \le i \le n - 1},
$$

- **原始转写:** `(σi)1⩽i⩽n-1,`
- **英文上下文:** Figure 2 Braid composition. Figure 3 The trivial braid. where σi is formed from the trivial braid by crossing the ith string over the (i + 1)st as in figure 4. The
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.183 · `high`

$$
Y = X^{- 1}
$$

- **原始转写:** `Y = X-1`
- **英文上下文:** group Bn. In our example, Y = X-1, since “pulling all
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.183 · `high`

$$
(i + 1)
$$

- **原始转写:** `(i + 1)`
- **英文上下文:** the ith string over the (i + 1)st as in figure 4. The
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.184 · `medium`

$$
{1,..., n}
$$

- **原始转写:** `{1,..., n}`
- **英文上下文:** permutations [III.68] of {1,..., n}. Indeed, any braid
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. matrix · PDF p.184 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\to S_{n}
```

- **原始转写:** `→Sn`
- **英文上下文:** can be written as an n × n matrix whose determinant gives a surjective homomorphism Bn [III.15] is nonzero. This group and its subgroups are of maps σi to the transposition (i, i+1). This is not an iso-
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.184 · `high`

$$
(i, i+1)
$$

- **原始转写:** `(i, i+1)`
- **英文上下文:** maps σi to the transposition (i, i+1). This is not an iso-
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.184 · `high`

$$
\sigma _{i}\sigma _{i + 1} \sigma _{i} = \sigma _{i + 1} \sigma _{i}\sigma (|_{i}i_{+} -_{1}.j| \ge 2),
$$

- **原始转写:** `σiσi+1σi = σi+1σiσ(|ii+ -1.j| ⩾2),`
- **英文上下文:** of projective space are the one-dimensional subspaces σiσj = σjσi planes are the three-dimensional subspaces, and so on. These relations have subsequently acquired impor-
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.184 · `high`

$$
\sigma _{i}\sigma _{j} = \sigma _{j}\sigma _{i}
$$

- **原始转写:** `σiσj = σjσi`
- **英文上下文:** Bn is completely described by the relations of projective space are the one-dimensional subspaces (|i -j| ⩾2), of V, the lines are the two-dimensional subspaces, the
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.184 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
⟨\alpha v, \alpha w⟩=
```

- **原始转写:** `⟨αv, αw⟩=`
- **英文上下文:** sional real inner-product space such that ⟨αv, αw⟩=
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.183-184 · `medium`

**中文导读：** 这是“辫群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In our example, Y = X - 1, since “pulling all the strings tight” shows that XY is isotopic to the trivial braid (figure 3), which acts as the identity.

### T2. 公式性陈述 · PDF p.183-184 · `medium`

**中文导读：** 这是“辫群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, σ i has infinite order, whereas the transposition (i, i + 1) squares to the identity.

### T3. 公式性陈述 · PDF p.183-184 · `medium`

**中文导读：** 这是“辫群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In groups defined by generators and relations it is usually difficult (there being no method that works uniformly in all cases) to decide whether an arbitrary word in the generators represents the identity element (see geometric and combinatorial group theory [IV.10]).


## 数学概念清单

- **F. E.. Johnson — F. E. A. Johnson** · PDF p.183
- **braid — braid** · PDF p.183
- **braid isotopy — braid isotopy** · PDF p.183
- **trivial — trivial** · PDF p.183
- **一般线性群 — general linear group** · PDF p.184
- **非 — not** · PDF p.184
- **经典群 — classical groups** · PDF p.184
- **线性群 — linear groups** · PDF p.184
- **李群 — Lie groups** · PDF p.184

## 展开的原书交叉引用

### R1. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 183
> 原文在 PDF 第 183 页显式引用“Relations（I.2 §2.3）”。

### R2. 结多项式 (III.44)

- **对应英文:** Knot Polynomials
- **图谱节点:** `concept-knot-polynomials`
- **出现次数:** 1
- **证据 PDF 页:** 183
> 原文在 PDF 第 183 页显式引用“结多项式（III.44）”。

### R3. 置换群 (III.68)

- **对应英文:** Permutation Groups
- **图谱节点:** `concept-permutation-groups`
- **出现次数:** 1
- **证据 PDF 页:** 184
> 原文在 PDF 第 184 页显式引用“置换群（III.68）”。

### R4. 几何与组合群论 (IV.10)

- **对应英文:** Geometric and Combinatorial Group Theory
- **图谱节点:** `field-geometric-group-theory`
- **出现次数:** 1
- **证据 PDF 页:** 184
> 原文在 PDF 第 184 页显式引用“几何与组合群论（IV.10）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
