---
id: concept-choice-axiom
lang: cn
name: 选择公理
name_other: Axiom of Choice
name_cn: 选择公理
name_en: Axiom of Choice
kind: concept
kind_label: 数学概念
branch: foundations
branch_name: 基础、逻辑与集合
summary: 断言可从任意非空集合族的每个集合中同时选出一个元素；它等价于多种重要存在原理。
summary_cn: 断言可从任意非空集合族的每个集合中同时选出一个元素；它等价于多种重要存在原理。
summary_en: Axiom of Choice is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- power-set axiom
- compre的axiom
- hension
- nonconstructive
- without specifying choice
- we had made
- 为什么
- bipar
- tite
- choice 函数
- 所有
- well-ordering 原理
- Zorn’s lemma
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
section: III.1
book_page: 157
book_page_end: 159
pdf_page: 180
pdf_page_end: 182
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#a78bfa'
keywords:
- 选择公理
- Axiom of Choice
- III.1
- 基础、逻辑与集合
- Foundations, Logic & Set Theory
- power-set axiom
- compre的axiom
- hension
- nonconstructive
- without specifying choice
- we had made
- 为什么
- bipar
- tite
- choice 函数
- 所有
- well-ordering 原理
- Zorn’s lemma
source_synopsis_en: Axiom of Choice is presented as a central concept associated with Foundations, Logic & Set Theory. The
  knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 8d6751e89fc97a4d17693b5c43675ede55ccd1cd79653a40c5b0cfd2f8c9441c
source_character_count: null
content_path: cn/foundations/concept-choice-axiom.md
relations:
- target: branch-foundations
  type: belongs_to
  label: 归属
  note: 选择公理在本图中主要归入基础、逻辑与集合。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: result-banach-tarski
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“选择公理”显式引用“巴拿赫–塔斯基悖论（V.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 181
  count: 1
  evidence_en:
  - Mathematical Concepts [V.3]. This says that there is a way of dividing up a solid unit sphere into a finite number of
    subsets
- target: concept-countability
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“选择公理”显式引用“可数集与不可数集（III.11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 180
  count: 1
  evidence_en:
  - proof that the union of a countable family of countable sets [III.11] is countable. The fact that the family is countable
    allows us to write out the sets in a
- target: concept-graphs
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“选择公理”显式引用“图（III.34）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 180
  count: 1
  evidence_en:
  - is countable.) Here is another example. A graph [III.34] is bipartite if its vertices can be split into two classes X
    and
- target: concept-measures
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“选择公理”显式引用“测度（III.55）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 181
  count: 1
  evidence_en:
  - to a very wide class of sets, called the measurable sets [III.55], but there is no reason at all to believe that all sets
    should be measurable, and indeed it can be shown,
- target: concept-ordinals
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“选择公理”显式引用“序数（III.66）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 181
  count: 1
  evidence_en:
  - well-ordering principle , which states that every set can be well-ordered [III.66]. The other is Zorn’s lemma , which
    states that under certain circumstances “maxi-
- target: field-set-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“选择公理”显式引用“集合论（IV.22）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 181
  count: 1
  evidence_en:
  - about its relationship to the other axioms of formal set theory, see set theory [IV.22].
math_content_version: 0.5.0
source_catalog_id: concept-choice-axiom
definition_count: 6
theory_statement_count: 21
formula_count: 6
concept_marker_count: 13
expanded_reference_count: 6
formula_confidence:
  low: 3
  high: 3
---

# 选择公理

> English: **Axiom of Choice**

## 概览

断言可从任意非空集合族的每个集合中同时选出一个元素；它等价于多种重要存在原理。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**基础、逻辑与集合**
- 原书位置：**III.1**
- 书中页码：**157**
- PDF 页码：**180**

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？

## 直接联系

- **归属** → **基础、逻辑与集合**：选择公理在本图中主要归入基础、逻辑与集合。
- **书内交叉引用** → **巴拿赫–塔斯基悖论**：原书在“选择公理”中显式指向“巴拿赫–塔斯基悖论”（聚合 1 次）。
- **书内交叉引用** → **可数集与不可数集**：原书在“选择公理”中显式指向“可数集与不可数集”（聚合 1 次）。
- **书内交叉引用** → **图**：原书在“选择公理”中显式指向“图”（聚合 1 次）。
- **书内交叉引用** → **测度**：原书在“选择公理”中显式指向“测度”（聚合 1 次）。
- **书内交叉引用** → **序数**：原书在“选择公理”中显式指向“序数”（聚合 1 次）。
- **书内交叉引用** → **集合论**：原书在“选择公理”中显式指向“集合论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 选择公理：完整数学理论卡

> English: **The Axiom of Choice**

## 来源与覆盖

- **原书位置:** III.1
- **数学分支:** foundations
- **定义陈述:** 6
- **理论陈述:** 21
- **公式:** 6
- **概念标记:** 13
- **显式引用:** 6

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.180-182; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To get an idea of what it means, let us look at the well-known proof that the union of a countable family of countable sets [III.11] is countable.

### D2. choice 函数

- **英文术语:** choice function
- **证据位置:** PDF p.180-182; confidence `high`

**中文结构化表述：** 原文将该对象命名为“choice 函数”；严格条件见英文陈述。

**原文严谨表述：**

> Such a function f is called a choice function for the family.

### D3. choice 函数

- **英文术语:** choice function
- **证据位置:** PDF p.180-182; confidence `medium`

**中文结构化表述：** “choice 函数”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (More formally, we might say that the function f that takes 1 to x 1 is a choice function for the “family” that consists of the single set X 1.) For two sets, and indeed for any finite collection of sets, one can prove the existence of a choice function by induction on the number of sets.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.180-182; confidence `high`

**中文结构化表述：** 的充要条件为：it is an element of X or of Y or of both)。

**原文严谨表述：**

> For the other rules that we use, such as “one may take the union of two sets,” the set whose existence is being asserted is uniquely defined by its properties (u is an element of X ∪ Y if and only if it is an element of X or of Y or of both).

### D5. 所有

- **英文术语:** all
- **证据位置:** PDF p.180-182; confidence `medium`

**中文结构化表述：** “所有”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> But that is not a paradox at all: we can say what we mean by the volume of a nice set such as a polyhedron, but there is no reason to suppose that we can give a sensible definition of volume for all subsets of the sphere.

### D6. 所有

- **英文术语:** all
- **证据位置:** PDF p.180-182; confidence `medium`

**中文结构化表述：** “所有”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These two statements are called forms of the axiom of choice because they are equivalent to it, in the sense that each one both implies the axiom of choice and may be deduced from it, in the presence of the other rules for building sets.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.180 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a = 2 and b = -
```

- **原始转写:** `a =2 and b = -`
- **英文上下文:** 2), but is it possible for abto be called the power-set axiom and the axiom of comprehension, respectively). Roughly speaking, the axiom of rational? Here is an elegant proof that the answer is yes.
- **转写说明:** expression appears truncated

### F2. equation-or-identity · PDF p.180 · `high`

$$
x =^{2} = 2 is rational, so \text{if} x
$$

- **原始转写:** `x =2 = 2 is rational, so if x`
- **英文上下文:** 2. If x is rational then we have our example. choice says that we are allowed to make an arbitrary 2 = number of unspecified choices when we wish to form
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.180 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a = b =
```

- **原始转写:** `a = b =`
- **英文上下文:** Instead, it tells us that either we can take a = b =
- **转写说明:** expression appears truncated

### F4. equation-or-identity · PDF p.180 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
and^{2} b =
```

- **原始转写:** `2 and b =`
- **英文上下文:** √ able sets [III.11] is countable. The fact that the fam- 2. Not only does it
- **转写说明:** expression appears truncated

### F5. definition · PDF p.181 · `high`

$$
f(i) \in X_{i}
$$

- **原始转写:** `f(i) ∈Xi`
- **英文上下文:** such that f(i) ∈Xi for all i. Such a function f is called
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.181 · `high`

$$
x_{1} \in X_{1}
$$

- **原始转写:** `x1 ∈X1`
- **英文上下文:** exactly the statement that there exists x1 ∈X1. (More
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Formally, we have appealed to the “law of the excluded middle.” We have shown that the negation of the statement cannot be true, and deduced that the statement itself must be true.

### T2. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Part III The axiom of choice is one of several rules that we use for building sets out of other sets.

### T3. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Typical examples of such rules are the statement that for any set A we can form the set of all its subsets, and the statement that for any set A and any property p we can form the set of all elements of A that satisfy p (these are usually called the power-set axiom and the axiom of comprehension, respectively).

### T4. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Roughly speaking, the axiom of choice says that we are allowed to make an arbitrary number of unspecified choices when we wish to form a set.

### T5. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Like the other axioms, the axiom of choice can seem so natural that one may not even notice that one is using it, and indeed it was applied by many mathematicians before it was first formalized.

### T6. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Again, we cannot actually specify how we do this, so we are using the axiom of choice (even if we do not explicitly say so).

### T7. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In general, the axiom of choice states that if we are given a family of nonempty sets X i, then we may select an element x i from each one.

### T8. 理论陈述 · PDF p.180-182 · `medium`

**中文导读：** 这是“选择公理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More precisely, it states that if the X i are nonempty sets, where i ranges over some index set I, then there is a function f defined on I such that f(i) ∈ X i for all i.

### T9. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Why do people make a fuss about the axiom of choice?

### T10. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is reflected in the very statement of the axiom.

### T11. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But this is not the case with the axiom of choice: the object whose existence is asserted (a choice function) is not uniquely specified by its properties, and there will typically be many choice functions.

### T12. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For this reason, the general view in mainstream mathematics is that, although there is nothing wrong with using the axiom of choice, it is a good idea to signal that one has used it, to draw attention to the fact that one’s proof is not constructive.

### T13. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> An example of a statement whose proof involves the axiom of choice is the banach-tarski paradox III.

### T14. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is sometimes claimed that the axiom of choice has “undesirable” or “highly counterintuitive” consequences, but in almost all cases a little thought reveals that the consequence under consideration is actually not counterintuitive at all.

### T15. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The subject called measure theory can be used to give a volume to a very wide class of sets, called the measurable sets [III.55], but there is no reason at all to believe that all sets should be measurable, and indeed it can be shown, again by a use of the axiom of choice, that there are sets that are not measurable.) There are two forms of the axiom of choice that are more often used in daily mathematical life than the basic form we have been discussing.

### T16. 理论陈述 · PDF p.180-182 · `medium`

**中文导读：** 这是“选择公理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One is the well-ordering principle, which states that every set can be well-ordered [III.66].

### T17. 引理 · PDF p.180-182 · `medium`

**中文导读：** 这是“选择公理”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The other is Zorn’s lemma, which states that under certain circumstances “maximal” elements exist.

### T18. 引理 · PDF p.180-182 · `medium`

**中文导读：** 这是“选择公理”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, a basis for a vector space is precisely a maximal linearly independent set, and it turns out that Zorn’s lemma applies to the collection of linearly independent sets in a vector space, which shows that every vector space has a basis.

### T19. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> These two statements are called forms of the axiom of choice because they are equivalent to it, in the sense that each one both implies the axiom of choice and may be deduced from it, in the presence of the other rules for building sets.

### T20. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A good way of seeing why these two other forms of the axiom have a nonconstructive feel to them is to spend a few minutes trying to find a wellordering of the reals, or a basis for the vector space of all sequences of real numbers.

### T21. 公理 · PDF p.180-182 · `high`

**中文导读：** 这是“选择公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For more about the axiom of choice, and especially about its relationship to the other axioms of formal set theory, see set theory [IV.22].


## 数学概念清单

- **power-set axiom — power-set axiom** · PDF p.180
- **compre的axiom — axiom of compre-** · PDF p.180
- **hension — hension** · PDF p.180
- **nonconstructive — nonconstructive** · PDF p.180
- **without specifying choice — without specifying the choice** · PDF p.180
- **we had made — we had made** · PDF p.180
- **为什么 — why** · PDF p.180
- **bipar — bipar-** · PDF p.180
- **tite — tite** · PDF p.180
- **choice 函数 — choice function** · PDF p.181
- **所有 — all** · PDF p.181
- **well-ordering 原理 — well-ordering principle** · PDF p.181
- **Zorn’s lemma — Zorn’s lemma** · PDF p.181

## 展开的原书交叉引用

### R1. 可数集与不可数集 (III.11)

- **对应英文:** Countable and Uncountable Sets
- **图谱节点:** `concept-countability`
- **出现次数:** 1
- **证据 PDF 页:** 180
> 原文在 PDF 第 180 页显式引用“可数集与不可数集（III.11）”。

### R2. 图 (III.34)

- **对应英文:** Graphs
- **图谱节点:** `concept-graphs`
- **出现次数:** 1
- **证据 PDF 页:** 180
> 原文在 PDF 第 180 页显式引用“图（III.34）”。

### R3. 测度 (III.55)

- **对应英文:** Measures
- **图谱节点:** `concept-measures`
- **出现次数:** 1
- **证据 PDF 页:** 181
> 原文在 PDF 第 181 页显式引用“测度（III.55）”。

### R4. 序数 (III.66)

- **对应英文:** Ordinals
- **图谱节点:** `concept-ordinals`
- **出现次数:** 1
- **证据 PDF 页:** 181
> 原文在 PDF 第 181 页显式引用“序数（III.66）”。

### R5. 集合论 (IV.22)

- **对应英文:** Set Theory
- **图谱节点:** `field-set-theory`
- **出现次数:** 1
- **证据 PDF 页:** 181
> 原文在 PDF 第 181 页显式引用“集合论（IV.22）”。

### R6. 巴拿赫-塔斯基悖论 (V.3)

- **对应英文:** The Banach-Tarski Paradox
- **图谱节点:** `result-banach-tarski`
- **出现次数:** 1
- **证据 PDF 页:** 181
> 原文在 PDF 第 181 页显式引用“巴拿赫-塔斯基悖论（V.3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
