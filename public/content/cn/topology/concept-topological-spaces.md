---
id: concept-topological-spaces
lang: cn
name: 拓扑空间
name_other: Topological Spaces
name_cn: 拓扑空间
name_en: Topological Spaces
kind: concept
kind_label: 数学概念
branch: topology
branch_name: 拓扑
summary: 用开集体系抽象连续、邻域和收敛，而不必先给出距离。
summary_cn: 用开集体系抽象连续、邻域和收敛，而不必先给出距离。
summary_en: Topological Spaces is presented as a central concept associated with Topology. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- open 集合
- open
- topological
- 空间
- 拓扑
- closed
- too
- Hausdorff
- homeomorphism
- basis
- open balls
- convolution
- con
- nected
- compact
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
section: III.90
book_page: 301
book_page_end: 303
pdf_page: 324
pdf_page_end: 326
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#2dd4bf'
keywords:
- 拓扑空间
- Topological Spaces
- III.90
- 拓扑
- Topology
- Ben Green
- open 集合
- open
- topological
- 空间
- closed
- too
- Hausdorff
- homeomorphism
- basis
- open balls
- convolution
- con
- nected
- compact
source_synopsis_en: Topological Spaces is presented as a central concept associated with Topology. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: eef8a9a582d50e060340dd9fc063e440d44f1043ef4997535ae66bc8538fdffc
source_character_count: null
content_path: cn/topology/concept-topological-spaces.md
relations:
- target: branch-topology
  type: belongs_to
  label: 归属
  note: 拓扑空间在本图中主要归入拓扑。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-homology-cohomology
  type: prerequisite
  label: 先修
  note: 理解后者通常需要先掌握前者的核心思想。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-homotopy-groups
  type: prerequisite
  label: 先修
  note: 理解后者通常需要先掌握前者的核心思想。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-universal-covers
  type: prerequisite
  label: 先修
  note: 理解后者通常需要先掌握前者的核心思想。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: field-algebraic-geometry
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拓扑空间”显式引用“代数几何（IV.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 326
  count: 1
  evidence_en:
  - The Zariski topology. geometry [IV.4]. It is specified by giving its closed sets (and hence, by complementation, its open
    sets)—these
- target: concept-compactness
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拓扑空间”显式引用“紧致性与紧化（III.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 326
  count: 1
  evidence_en:
  - topology) if and only if it is closed and bounded. See compactness and compactification [III.9] for more information.
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拓扑空间”显式引用“连续性（I.3 §5.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 324
  count: 1
  evidence_en:
  - one can understand the notion of a continuous function [I.3 §5.2]. Let us recall a standard definition of what it means
- target: concept-metric-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“拓扑空间”显式引用“度量空间（III.56）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 325
  count: 1
  evidence_en:
  - 'ture is added one has the notion of a metric space [III.56]: metric spaces are less general than topological spaces.)'
math_content_version: 0.5.0
source_catalog_id: concept-topological-spaces
definition_count: 14
theory_statement_count: 1
formula_count: 23
concept_marker_count: 16
expanded_reference_count: 4
formula_confidence:
  high: 17
  low: 6
---

# 拓扑空间

> English: **Topological Spaces**

## 概览

用开集体系抽象连续、邻域和收敛，而不必先给出距离。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**拓扑**
- 原书位置：**III.90**
- 书中页码：**301**
- PDF 页码：**324**
- 作者：**Ben Green**

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？

## 直接联系

- **归属** → **拓扑**：拓扑空间在本图中主要归入拓扑。
- **先修** → **同调与上同调**：理解后者通常需要先掌握前者的核心思想。
- **先修** → **同伦群**：理解后者通常需要先掌握前者的核心思想。
- **先修** → **万有覆盖**：理解后者通常需要先掌握前者的核心思想。
- **书内交叉引用** → **代数几何**：原书在“拓扑空间”中显式指向“代数几何”（聚合 1 次）。
- **书内交叉引用** → **紧致性与紧化**：原书在“拓扑空间”中显式指向“紧致性与紧化”（聚合 1 次）。
- **书内交叉引用** → **连续性**：原书在“拓扑空间”中显式指向“连续性”（聚合 1 次）。
- **书内交叉引用** → **度量空间**：原书在“拓扑空间”中显式指向“度量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 拓扑空间：完整数学理论卡

> English: **Topological Spaces**

## 来源与覆盖

- **原书位置:** III.90
- **数学分支:** topology
- **定义陈述:** 14
- **理论陈述:** 1
- **公式:** 23
- **概念标记:** 16
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Let us recall a standard definition of what it means for a function f : R → R to be continuous.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that f is continuous at x if an appropriate δ can be found, regardless of how small ε was chosen to be (δ is allowed, of course, to depend on ε).

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“”： it is continuous at every point x on the real line。

**原文严谨表述：**

> And f is said to be continuous if it is continuous at every point x on the real line.

### D4. open

- **英文术语:** open
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“open”： for any point x in U there is an interval (a, b) that contains x (that is, a < x < b) and is contained in U 。

**原文严谨表述：**

> A set U ⊂ R is said to be open if for any point x in U there is an interval (a, b) that contains x (that is, a < x < b) and is contained in U.

### D5. 拓扑

- **英文术语:** topology
- **证据位置:** PDF p.324-326; confidence `high`

**中文结构化表述：** 原文将该对象命名为“拓扑”；严格条件见英文陈述。

**原文严谨表述：**

> The collection U is called a topology on X.

### D6. topological

- **英文术语:** topological
- **证据位置:** PDF p.324-326; confidence `high`

**中文结构化表述：** topological 的充要条件为：its complement is open。

**原文严谨表述：**

> A subset of a topological space is called closed if and only if its complement is open.

### D7. closed

- **英文术语:** closed
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** “closed”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Note that “closed” does not mean “not open”: for example, in the space R, the half-open interval [0, 1) is neither open nor closed, and the empty set is both open and closed.

### D8. topological

- **英文术语:** topological
- **证据位置:** PDF p.324-326; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“topological”：, for any two distinct points x 1 and x 2 in X, there are disjoint open sets U 1 and U 2 that III。

**原文严谨表述：**

> For instance, a topological space X is called Hausdorff if, for any two distinct points x 1 and x 2 in X, there are disjoint open sets U 1 and U 2 that III.

### D9. topological

- **英文术语:** topological
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** “topological”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that we can define continuity for functions between topological spaces: if X and Y are two topological spaces and if f : X → Y is a function between them, then we simply define f to be continuous if f - 1 (U) is open for every open set U ⊂ Y.

### D10. homeomorphism

- **英文术语:** homeomorphism
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** “homeomorphism”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> A continuous map that has a continuous inverse is known as a homeomorphism.

### D11. 拓扑

- **英文术语:** topology
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** “拓扑”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For example, is the space S = ((Q × R) ∪ (R × Q)) \ (Q × Q), which consists of all points with exactly one rational coordinate, connected or not (with the subspace topology)?

### D12. open 集合

- **英文术语:** open set
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** “open 集合”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that a space X is connected if there is no decomposition X = U 1 ∪ U 2 of X into two disjoint, nonempty, open sets.

### D13. open 集合

- **英文术语:** open set
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** “open 集合”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We say that X is compact if, given any collection C of open sets U that cover X (i.e., whose union is X), we may find a finite subcollection {U 1,..., U k} ⊆C that still covers X.

### D14. 拓扑

- **英文术语:** topology
- **证据位置:** PDF p.324-326; confidence `medium`

**中文结构化表述：** 拓扑 的充要条件为：it is closed and bounded。

**原文严谨表述：**

> Specializing this definition to R 2 with the usual topology, it can indeed be proved that a set S ⊆ R 2 is compact (in the subspace topology) if and only if it is closed and bounded.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.325 · `high`

$$
x, x^{\\text{prime}}\in X
$$

- **原始转写:** `x, x′∈X`
- **英文上下文:** sense only if we can decide when two points x, x′∈X
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.325 · `high`

$$
f : X \to Y
$$

- **原始转写:** `f : X →Y`
- **英文上下文:** and Y are two topological spaces and if f : X →Y
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.325 · `high`

$$
f^{- 1} (U)
$$

- **原始转写:** `f-1(U)`
- **英文上下文:** to be continuous if f-1(U) is open for every open set
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.325 · `high`

$$
a < x < b
$$

- **原始转写:** `a < x < b`
- **英文上下文:** contains x (that is, a < x < b) and is contained in U.
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.325 · `high`

$$
f :\mathbb{R} \to \mathbb{R}
$$

- **原始转写:** `f : R →R`
- **英文上下文:** It is an amusing exercise to check that if f : R →R
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.325 · `high`

$$
{(a, b) : a < b}
$$

- **原始转写:** `{(a, b) : a < b}`
- **英文上下文:** is the collection of open intervals {(a, b) : a < b}, and
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.325 · `high`

$$
(U_{i})_{i \in I}
$$

- **原始转写:** `(Ui)i∈I`
- **英文上下文:** (Ui)i∈I is a collection of open sets, then so is
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.325 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
U_{i \in I i}).
```

- **原始转写:** `i∈IUi).`
- **英文上下文:** (Ui)i∈I is a collection of open sets, then so is " • U is closed under taking finite intersections (so if U1,..., Uk are open sets, then so is U1 ∩· · · ∩Uk).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. inequality · PDF p.325 · `high`

$$
{B_{\delta}(x) = {y : |x -y| < \delta }}.
$$

- **原始转写:** `{Bδ(x) = {y : |x -y| < δ}}.`
- **英文上下文:** is the collection of open intervals {(a, b) : a < b}, and a basis for R2is the collection of open balls: that is, sets Let us give some examples. The discrete topology.
- **转写说明:** clean mathematical typography

### F10. definition · PDF p.325 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
U_{1} \cap \cdot \cdot \cdot \cap U_{k}).
```

- **原始转写:** `U1 ∩· · · ∩Uk).`
- **英文上下文:** i∈IUi). • U is closed under taking finite intersections (so if The collection U is called a topology on X. It is easy to verify that the usual open subsets of R satisfy the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.325 · `high`

$$
X =\mathbb{R}^{d}
$$

- **原始转写:** `X = Rd`
- **英文上下文:** Let X = Rd, and let U contain all
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.325 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0, 1)
```

- **原始转写:** `[0, 1)`
- **英文上下文:** half-open interval [0, 1) is neither open nor closed, and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.325 · `high`

$$
B_{\delta}(u)
$$

- **原始转写:** `Bδ(u)`
- **英文上下文:** Bδ(u) is contained in U. It is only slightly more taxing
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.326 · `high`

$$
{U_{1},..., U_{k}} \subseteq C
$$

- **原始转写:** `{U1,..., Uk} ⊆C`
- **英文上下文:** {U1,..., Uk} ⊆C that still covers X. Specializing this
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.326 · `high`

$$
S \subseteq \mathbb{R}^{2}
$$

- **原始转写:** `S ⊆R2`
- **英文上下文:** be proved that a set S ⊆R2is compact (in the subspace
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.326 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{(z_{1}, z_{2}) : f_{1}(z_{1}, z_{2}) = f_{2}(z_{1}, z_{2})
```

- **原始转写:** `{(z1, z2) : f1(z1, z2) = f2(z1, z2)`
- **英文上下文:** sets of the form information. = · · · = fk(z1, z2) = 0}, III.91
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. equation-or-identity · PDF p.326 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= \cdot \cdot \cdot = f_{k}(z_{1}, z_{2}) = 0},
```

- **原始转写:** `= · · · = fk(z1, z2) = 0},`
- **英文上下文:** information. {(z1, z2) : f1(z1, z2) = f2(z1, z2) III.91 where f1,..., fk are polynomials. To show that this
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. equation-or-identity · PDF p.326 · `high`

$$
b_{k} = Q^{(k)} (0)/k
$$

- **原始转写:** `bk = Q(k)(0)/k`
- **英文上下文:** by, for example, taking bk = Q(k)(0)/k!.
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.326 · `high`

$$
a \ast b = c
$$

- **原始转写:** `a ∗b = c`
- **英文上下文:** say, and try to find an analogue of it in the world of general topological spaces. We give two examples. Connectedness. The rough idea of connectedness is
- **转写说明:** clean mathematical typography

### F20. definition · PDF p.326 · `high`

$$
S = ((\mathbb{Q} \times \mathbb{R}) \cup (\mathbb{R} \times \mathbb{Q})) \ (\mathbb{Q} \times \mathbb{Q}),
$$

- **原始转写:** `S = ((Q × R) ∪(R × Q)) \ (Q × Q),`
- **英文上下文:** connected or not? For example, is the space showing v. The probability that their sum is k is given by the number ck defined above. If we take both au and bu to be the probability of throwing u with an ordinary
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.326 · `high`

$$
X = U_{1} \cup U_{2}
$$

- **原始转写:** `X = U1 ∪U2`
- **英文上下文:** nected if there is no decomposition X = U1 ∪U2 of X
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.326 · `high`

$$
(t(t_{36} + 1)(t^{4} + t^{2} + 1))(t(t^{2} + t + 1)(t^{3} + 1))
$$

- **原始转写:** `36(t(t + 1)(t4 + t2 + 1))(t(t2 + t + 1)(t3 + 1))`
- **英文上下文:** into two disjoint, nonempty, open sets. We leave it to the reader to decide whether S is connected or not. Compactness. This is one of the most important con-
- **转写说明:** clean mathematical typography

### F23. transform · PDF p.326 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Aand^{1} = B A_{1} =^{4} = B_{3} = B_{4} = B_{5} = B_{6} = B_{8} =
```

- **原始转写:** `Aand1 = B A1 =4 = B3 = B4 = B5 = B6 = B8 =`
- **英文上下文:** notion of a closed and bounded set (in R2, say) to a where A and B are two different sequences, given by given any collection C of open sets U that cover X (i.e., Transforms
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 定理 · PDF p.324-326 · `high`

**中文导读：** 这是“拓扑空间”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is a consequence of Hilbert’s basis theorem.


## 数学概念清单

- **Ben Green — Ben Green** · PDF p.324
- **open 集合 — open set** · PDF p.325
- **open — open** · PDF p.325
- **topological — topological** · PDF p.325
- **空间 — space** · PDF p.325
- **拓扑 — topology** · PDF p.325
- **closed — closed** · PDF p.325
- **too — too** · PDF p.325
- **Hausdorff — Hausdorff** · PDF p.325
- **homeomorphism — homeomorphism** · PDF p.325
- **basis — basis** · PDF p.325
- **open balls — open balls** · PDF p.325
- **convolution — convolution** · PDF p.326
- **con — con-** · PDF p.326
- **nected — nected** · PDF p.326
- **compact — compact** · PDF p.326

## 展开的原书交叉引用

### R1. 连续性 (I.3 §5.2)

- **对应英文:** Continuity
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827`
- **出现次数:** 1
- **证据 PDF 页:** 324
> 原文在 PDF 第 324 页显式引用“连续性（I.3 §5.2）”。

### R2. 度量空间 (III.56)

- **对应英文:** Metric Spaces
- **图谱节点:** `concept-metric-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 325
> 原文在 PDF 第 325 页显式引用“度量空间（III.56）”。

### R3. 紧致性与紧化 (III.9)

- **对应英文:** Compactness and Compactification
- **图谱节点:** `concept-compactness`
- **出现次数:** 1
- **证据 PDF 页:** 326
> 原文在 PDF 第 326 页显式引用“紧致性与紧化（III.9）”。

### R4. 代数几何 (IV.4)

- **对应英文:** Algebraic Geometry
- **图谱节点:** `field-algebraic-geometry`
- **出现次数:** 1
- **证据 PDF 页:** 326
> 原文在 PDF 第 326 页显式引用“代数几何（IV.4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
