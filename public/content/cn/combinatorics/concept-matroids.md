---
id: concept-matroids
lang: cn
name: 拟阵
name_other: Matroids
name_cn: 拟阵
name_en: Matroids
kind: concept
kind_label: 数学概念
branch: combinatorics
branch_name: 组合数学
summary: 抽象线性独立和图中无环结构的组合对象。
summary_cn: 抽象线性独立和图中无环结构的组合对象。
summary_en: Matroids is presented as a central concept associated with Combinatorics. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Dominic Welsh
- matroid
- independent 集合
- exchange axiom
- cycle
- span
- ning tree
- rank
- basis
- minimum connector 问题
- isomorphic
- greedy 算法
- greedy 算法 works
- 所有 weight
- 函数
- if与only if
- indepen的是 collection
- matroid的dent 集合
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
section: III.54
book_page: 244
book_page_end: 246
pdf_page: 267
pdf_page_end: 269
author: Dominic Welsh
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#34d399'
keywords:
- 拟阵
- Matroids
- III.54
- 组合数学
- Combinatorics
- Dominic Welsh
- matroid
- independent 集合
- exchange axiom
- cycle
- span
- ning tree
- rank
- basis
- minimum connector 问题
- isomorphic
- greedy 算法
- greedy 算法 works
- 所有 weight
- 函数
- if与only if
- indepen的是 collection
- matroid的dent 集合
source_synopsis_en: Matroids is presented as a central concept associated with Combinatorics. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 8be9761946095e5f56d58172e3eae2139578f73e9244ed3751e1299d7f057ab9
source_character_count: null
content_path: cn/combinatorics/concept-matroids.md
relations:
- target: branch-combinatorics
  type: belongs_to
  label: 归属
  note: 拟阵在本图中主要归入组合数学。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-graphs
  type: generalizes
  label: 推广/特例
  note: 图的无环边集给出拟阵的基本例子。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-modular-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拟阵”显式引用“模算术（III.58）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 268
  count: 1
  evidence_en:
  - the field F 2 of integers mod 2 (see modular arithmetic [III.58]). If G has n vertices and one associates with each vertex
    a basis element of F n
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拟阵”显式引用“Vector Spaces（I.3 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 267
  count: 1
  evidence_en:
  - dients of the structure of a set of vectors in a vector space [I.3 §2.3], while avoiding any explicit mention of linear
    independence.
math_content_version: 0.5.0
source_catalog_id: concept-matroids
definition_count: 9
theory_statement_count: 2
formula_count: 9
concept_marker_count: 18
expanded_reference_count: 2
formula_confidence:
  medium: 5
  high: 3
  low: 1
---

# 拟阵

> English: **Matroids**

## 概览

抽象线性独立和图中无环结构的组合对象。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**组合数学**
- 原书位置：**III.54**
- 书中页码：**244**
- PDF 页码：**267**
- 作者：**Dominic Welsh**

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？

## 直接联系

- **归属** → **组合数学**：拟阵在本图中主要归入组合数学。
- **推广/特例** → **图**：图的无环边集给出拟阵的基本例子。
- **书内交叉引用** → **模算术**：原书在“拟阵”中显式指向“模算术”（聚合 1 次）。
- **书内交叉引用** → **向量空间**：原书在“拟阵”中显式指向“向量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 拟阵：完整数学理论卡

> English: **Matroids**

## 来源与覆盖

- **原书位置:** III.54
- **数学分支:** combinatorics
- **定义陈述:** 9
- **理论陈述:** 2
- **公式:** 9
- **概念标记:** 18
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. independent 集合

- **英文术语:** independent sets
- **证据位置:** PDF p.267-269; confidence `high`

**中文结构化表述：** “independent 集合”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Thus, formally, a matroid is defined to be a finite set E together with a family of subsets of E which are called the independent sets and which satisfy the following axioms.

### D2. exchange axiom

- **英文术语:** exchange axiom
- **证据位置:** PDF p.267-269; confidence `high`

**中文结构化表述：** 原文将该对象命名为“exchange axiom”；严格条件见英文陈述。

**原文严谨表述：**

> Property (iii) is called the exchange axiom.

### D3. independent 集合

- **英文术语:** independent sets
- **证据位置:** PDF p.267-269; confidence `medium`

**中文结构化表述：** “independent 集合”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Matroids b b G : H : a c a c d d Figure 1 Two graphs giving rise to the same matroid. in a vector space with the “independent sets” being the usual linearly independent ones: in this case the exchange axiom is known as Steinitz’s exchange lemma.

### D4. if与only if

- **英文术语:** if and only if
- **证据位置:** PDF p.267-269; confidence `medium`

**中文结构化表述：** if与only if 的充要条件为：the corresponding vectors in F n 2 are linearly independent。

**原文严谨表述：**

> A set of edges will then be independent if and only if the corresponding vectors in F n 2 are linearly independent.

### D5. independent 集合

- **英文术语:** independent sets
- **证据位置:** PDF p.267-269; confidence `medium`

**中文结构化表述：** “independent 集合”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Note that the collection of the independent sets (in a graph) conveys part of the information present in the graph, but by no means all of it.

### D6. ning tree

- **英文术语:** ning tree
- **证据位置:** PDF p.267-269; confidence `high`

**中文结构化表述：** 原文将该对象命名为“ning tree”；严格条件见英文陈述。

**原文严谨表述：**

> Such a tree is called a spanning tree of G.

### D7. matroid

- **英文术语:** matroid
- **证据位置:** PDF p.267-269; confidence `high`

**中文结构化表述：** 原文将该对象命名为“matroid”；严格条件见英文陈述。

**原文严谨表述：**

> This common size is called the rank of the matroid and, by analogy with vector spaces, a maximal independent set in a matroid is called a basis.

### D8. greedy 算法

- **英文术语:** greedy algorithm
- **证据位置:** PDF p.267-269; confidence `medium`

**中文结构化表述：** “greedy 算法”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Because of the way it works, the algorithm is known as a greedy algorithm.

### D9. greedy 算法 works

- **英文术语:** the greedy algorithm works on
- **证据位置:** PDF p.267-269; confidence `medium`

**中文结构化表述：** greedy 算法 works 的充要条件为：I is the collection of independent sets of a matroid 。

**原文严谨表述：**

> It turns out that the following is true: the greedy algorithm works on I for all weight functions w if and only if I is the collection of independent sets of a matroid.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.267 · `medium`

$$
A \cup {x}
$$

- **原始转写:** `A ∪{x}`
- **英文上下文:** not in A such that A ∪{x} is also independent.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.268 · `high`

$$
(v_{1}, v_{2}), (v_{2}, v_{3}),...,
$$

- **原始转写:** `(v1, v2), (v2, v3),...,`
- **英文上下文:** collection of edges of the form (v1, v2), (v2, v3),...,
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.268 · `high`

$$
(v_{k - 1}, v_{k}), (v_{k}, v_{1})
$$

- **原始转写:** `(vk-1, vk), (vk, v1)`
- **英文上下文:** (vk-1, vk), (vk, v1), where the vi are distinct vertices.
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.268 · `medium`

$$
(a, b), (b, c),
$$

- **原始转写:** `(a, b), (b, c),`
- **英文上下文:** rithm would successively select the edges (a, b), (b, c),
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.268 · `medium`

$$
(d, f ), (e, f ), (c, d)
$$

- **原始转写:** `(d, f), (e, f), (c, d)`
- **英文上下文:** rithm would successively select the edges (a, b), (b, c), graph, but by no means all of it. For example, consider the graphs G and H in figure 1. As graphs, G and H weight 1 + 2 + 3 + 5 + 7 = 18. Because of the way it
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.268 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+ 2 + 3 + 5 + 7 =
```

- **原始转写:** `+ 2 + 3 + 5 + 7 =`
- **英文上下文:** weight 1 + 2 + 3 + 5 + 7 = 18. Because of the way it
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.268 · `medium`

$$
{a, b, c, d}
$$

- **原始转写:** `{a, b, c, d}`
- **英文上下文:** {a, b, c, d} (the independent sets are all subsets of size
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.268 · `medium`

$$
{a, b, c}
$$

- **原始转写:** `{a, b, c}`
- **英文上下文:** less than or equal to 3, except for {a, b, c}). Note that
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.269 · `high`

$$
B \in I.
$$

- **原始转写:** `B ∈I.`
- **英文上下文:** E with the property that if A ∈I and B ⊆A, then B ∈I.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公理 · PDF p.267-269 · `high`

**中文导读：** 这是“拟阵”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Property (iii) is called the exchange axiom.

### T2. 引理 · PDF p.267-269 · `high`

**中文导读：** 这是“拟阵”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Matroids b b G : H : a c a c d d Figure 1 Two graphs giving rise to the same matroid. in a vector space with the “independent sets” being the usual linearly independent ones: in this case the exchange axiom is known as Steinitz’s exchange lemma.


## 数学概念清单

- **Dominic Welsh — Dominic Welsh** · PDF p.267
- **matroid — matroid** · PDF p.267
- **independent 集合 — independent sets** · PDF p.267
- **exchange axiom — exchange axiom** · PDF p.267
- **cycle — cycle** · PDF p.268
- **span — span-** · PDF p.268
- **ning tree — ning tree** · PDF p.268
- **rank — rank** · PDF p.268
- **basis — basis** · PDF p.268
- **minimum connector 问题 — minimum connector problem** · PDF p.268
- **isomorphic — isomorphic** · PDF p.268
- **greedy 算法 — greedy algorithm** · PDF p.268
- **greedy 算法 works — the greedy algorithm works on** · PDF p.269
- **所有 weight — for all weight** · PDF p.269
- **函数 — functions** · PDF p.269
- **if与only if — if and only if** · PDF p.269
- **indepen的是 collection — is the collection of indepen-** · PDF p.269
- **matroid的dent 集合 — dent sets of a matroid** · PDF p.269

## 展开的原书交叉引用

### R1. Vector Spaces (I.3 §2.3)

- **对应英文:** Vector Spaces
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **出现次数:** 1
- **证据 PDF 页:** 267
> 原文在 PDF 第 267 页显式引用“Vector Spaces（I.3 §2.3）”。

### R2. 模算术 (III.58)

- **对应英文:** Modular Arithmetic
- **图谱节点:** `concept-modular-arithmetic`
- **出现次数:** 1
- **证据 PDF 页:** 268
> 原文在 PDF 第 268 页显式引用“模算术（III.58）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
