---
id: concept-knot-polynomials
lang: cn
name: 结多项式
name_other: Knot Polynomials
name_cn: 结多项式
name_en: Knot Polynomials
kind: concept
kind_label: 数学概念
branch: topology
branch_name: 拓扑
summary: 赋予结或链环多项式不变量，用于区分不同的打结方式。
summary_cn: 赋予结或链环多项式不变量，用于区分不同的打结方式。
summary_en: Knot Polynomials is presented as a central concept associated with Topology. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- W. B. R. Lickorish
- knot
- link
- skein 关系
- positive
- negative
- proves
- except
- 纽结与物理
- 引言 Knot 理论
- Scientific Papers
- 群
- Bott periodicity
- 非
- 定理
- distinct
- See
- 格
key_ideas: []
questions:
- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？
section: III.44
book_page: 225
book_page_end: 227
pdf_page: 248
pdf_page_end: 250
author: W. B. R. Lickorish
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#2dd4bf'
keywords:
- 结多项式
- Knot Polynomials
- III.44
- 拓扑
- Topology
- W. B. R. Lickorish
- knot
- link
- skein 关系
- positive
- negative
- proves
- except
- 纽结与物理
- 引言 Knot 理论
- Scientific Papers
- 群
- Bott periodicity
- 非
- 定理
- distinct
- See
- 格
source_synopsis_en: Knot Polynomials is presented as a central concept associated with Topology. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: Knots and Links
  title_cn: 纽结与链环
  pdf_page: 248
  book_page: 225
- number: '1.1'
  title_en: The HOMFLY Polynomial
  title_cn: HOMFLY 多项式
  pdf_page: 248
  book_page: 225
- number: '1.2'
  title_en: HOMFLY Calculations
  title_cn: HOMFLY 计算
  pdf_page: 249
  book_page: 226
- number: '2'
  title_en: Other Polynomial Invariants
  title_cn: 其他多项式不变量
  pdf_page: 249
  book_page: 226
- number: '2.1'
  title_en: Application to Alternating Knots
  title_cn: 在交替纽结上的应用
  pdf_page: 250
  book_page: 227
- number: '2.2'
  title_en: Physics
  title_cn: 物理学
  pdf_page: 250
  book_page: 227
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: f1a7f9f5de5a4260e16ff1d1efabda86b953773e0a36d9164f60828a0a590283
source_character_count: null
content_path: cn/topology/concept-knot-polynomials.md
relations:
- target: branch-topology
  type: belongs_to
  label: 归属
  note: 结多项式在本图中主要归入拓扑。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-algebraic-topology
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“结多项式”显式引用“代数拓扑（IV.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 248
  count: 1
  evidence_en:
  - ant derived from distinguishing such groups. Although rooted in algebraic topology [IV.6], the Alexander polynomial has
    long been known to satisfy a skein rela-
- target: section-field-algebraic-topology-2-homotopy-groups-5b70090
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“结多项式”显式引用“同伦群（IV.6 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 248
  count: 1
  evidence_en:
  - complement of a link in three-dimensional space. The fundamental group [IV.6 §2] of this complement is an excellent invariant,
    but algebraic techniques are then
math_content_version: 0.5.0
source_catalog_id: concept-knot-polynomials
definition_count: 5
theory_statement_count: 6
formula_count: 27
concept_marker_count: 18
expanded_reference_count: 2
formula_confidence:
  high: 22
  medium: 3
  low: 2
---

# 结多项式

> English: **Knot Polynomials**

## 概览

赋予结或链环多项式不变量，用于区分不同的打结方式。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**拓扑**
- 原书位置：**III.44**
- 书中页码：**225**
- PDF 页码：**248**
- 作者：**W. B. R. Lickorish**

## 核心问题

- 两个空间是否可连续变形为彼此？
- 怎样构造可计算的不变量？

## 原文章节结构

- **1 纽结与链环** （PDF p.248）
- **1.1 HOMFLY 多项式** （PDF p.248）
- **1.2 HOMFLY 计算** （PDF p.249）
- **2 其他多项式不变量** （PDF p.249）
- **2.1 在交替纽结上的应用** （PDF p.250）
- **2.2 物理学** （PDF p.250）

## 直接联系

- **归属** → **拓扑**：结多项式在本图中主要归入拓扑。
- **书内交叉引用** → **代数拓扑**：原书在“结多项式”中显式指向“代数拓扑”（聚合 1 次）。
- **书内交叉引用** → **同伦群**：原书在“结多项式”中显式指向“同伦群”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 结多项式：完整数学理论卡

> English: **Knot Polynomials**

## 来源与覆盖

- **原书位置:** III.44
- **数学分支:** topology
- **定义陈述:** 5
- **理论陈述:** 6
- **公式:** 27
- **概念标记:** 18
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. link

- **英文术语:** link
- **证据位置:** PDF p.248-250; confidence `medium`

**中文结构化表述：** “link”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> A link is several such curves, all disjoint from one another, which are called the components of the link.

### D2. except

- **英文术语:** except
- **证据位置:** PDF p.248-250; confidence `medium`

**中文结构化表述：** “except”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that equation (2) holds whenever three links have identical diagrams except near one crossing where they are as follows L - L 0 L + then this equation holds.

### D3. knot

- **英文术语:** knot
- **证据位置:** PDF p.248-250; confidence `high`

**中文结构化表述：** “knot”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> 2.1 Application to Alternating Knots For the Jones polynomial there is a particularly simple formulation, by means of “Kauffman’s bracket polynomial,” that leads to an easy proof that the Jones (but not the HOMFLY) polynomial is coherently defined.

### D4. knot

- **英文术语:** knot
- **证据位置:** PDF p.248-250; confidence `medium`

**中文结构化表述：** “knot”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Here “alternating” means that in going along the knot the crossings go: … over, under, over, under, over, ….

### D5. distinct

- **英文术语:** distinct
- **证据位置:** PDF p.248-250; confidence `medium`

**中文结构化表述：** “distinct”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> “Reduced” means that there are, adjacent to each crossing, four distinct regions of the diagram’s planar complement.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.249 · `high`

$$
v^{- 1} P -vP = zP
$$

- **原始转写:** `v-1P-vP= zP`
- **英文上下文:** Mathematical Concepts second usage of the skein relation is. (1)
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.249 · `high`

$$
P(unknot) = 1
$$

- **原始转写:** `P(unknot) = 1`
- **英文上下文:** ables v and z (allowing both positive and negative powers of v and z). The polynomials are such that and there is a linear skein relation v-1P(L+) -vP(L-) = zP(L0).
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.249 · `high`

$$
z^{- 1} (v^{- 3} -v^{- 1} ) -zv^{- 1}
$$

- **原始转写:** `z-1(v-3-v-1) -zv-1`
- **英文上下文:** z-1(v-3-v-1) -zv-1. Finally, consider the following
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.249 · `high`

$$
v^{- 1} P(L_{+}) -vP(L_{-}) = zP(L_{0}).
$$

- **原始转写:** `v-1P(L+) -vP(L-) = zP(L0).`
- **英文上下文:** P(unknot) = 1 and there is a linear skein relation This means that equation (2) holds whenever three links have identical diagrams except near one crossing
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.249 · `high`

$$
v^{- 1} P
$$

- **原始转写:** `v-1P`
- **英文上下文:** (2) instance of the skein relation: -vP = zP
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.249 · `medium`

$$
-vP
$$

- **原始转写:** `-vP`
- **英文上下文:** instance of the skein relation: v-1P = zP.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.249 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= zP
```

- **原始转写:** `= zP`
- **英文上下文:** v-1P -vP. Substitution of the polynomial already calculated for
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.249 · `high`

$$
L_{+} L_{-}
$$

- **原始转写:** `L+L-`
- **英文上下文:** links have identical diagrams except near one crossing where they are as follows then this equation holds. This turns out to be good notation, although one
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.249 · `high`

$$
P(trefoil) = -v^{- 4} + 2v^{- 2} + z^{2}v^{- 2}.
$$

- **原始转写:** `P(trefoil) = -v-4+ 2v-2+ z2v-2.`
- **英文上下文:** the Hopf link and of course the value 1 for the unknot shows that A similar calculation shows that P(figure eight) = v2-1 + v-2-z2.
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.249 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) = v^{2} -1 + v^{- 2} -z^{2}.
```

- **原始转写:** `) = v2-1 + v-2-z2.`
- **英文上下文:** P(trefoil) = -v-4+ 2v-2+ z2v-2. A similar calculation shows that The trefoil and the figure eight thus have different polynomials; this proves they are different knots. Experi-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. mathematical-expression · PDF p.249 · `high`

$$
-v^{- 1}
$$

- **原始转写:** `-v-1`
- **英文上下文:** must be replaced by one of -v-1. Thus the trefoil and
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.249 · `high`

$$
-v^{4} + 2v^{2} + z^{2}v^{2}.
$$

- **原始转写:** `-v4+ 2v2+ z2v2.`
- **英文上下文:** have polynomials -v-4+ 2v-2+ z2v-2 and As these polynomials are not the same, the trefoil and
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.249 · `high`

$$
-v^{- 4} + 2v^{- 2} + z^{2}v^{- 2}
$$

- **原始转写:** `-v-4+ 2v-2+ z2v-2`
- **英文上下文:**, have polynomials -v4+ 2v2+ z2v2. and
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.249 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
v^{- 1} P( ) -vP( ) = zP(
```

- **原始转写:** `v-1P() -vP() = zP(`
- **英文上下文:** following is a calculation of P(trefoil). Firstly, consider the following instance of the skein relation:). Substituting the polynomial 1 for the polynomials of
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.249 · `high`

$$
v = t \text{and} z = t^{1 / 2} -t^{- 1 / 2}
$$

- **原始转写:** `v = t and z = t1/2-t-1/2`
- **英文上下文:** an oriented link L, the Jones polynomial V(L) has just one variable t (together with t-1). It is obtained from
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.249 · `high`

$$
z^{- 1} (v^{- 1} -v)
$$

- **原始转写:** `z-1(v-1-v)`
- **英文上下文:** mial of the two-component unlink is z-1(v-1-v). A
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.249 · `medium`

$$
P(L)
$$

- **原始转写:** `P(L)`
- **英文上下文:** an oriented link L, the Jones polynomial V(L) has just one variable t (together with t-1). It is obtained from
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.250 · `high`

$$
t^{1 / 2}
$$

- **原始转写:** `t1/2`
- **英文上下文:** t1/2is just a formal square root of t. The Alexan-
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.250 · `high`

$$
v = 1,
$$

- **原始转写:** `v = 1,`
- **英文上下文:** der polynomial is obtained by the substitution v = 1,
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.250 · `high`

$$
z = t^{- 1 / 2} -t^{1 / 2}
$$

- **原始转写:** `z = t-1/2-t1/2`
- **英文上下文:** z = t-1/2-t1/2. This latter polynomial is well under-
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.250 · `high`

$$
K^{0}(X)
$$

- **原始转写:** `K0(X)`
- **英文上下文:** called the K-groups of X. To form the group K0(X) one
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.250 · `medium`

$$
a -b.
$$

- **原始转写:** `a -b.`
- **英文上下文:** equivalence classes of expressions of the form a -b.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. mathematical-expression · PDF p.250 · `high`

$$
K^{- i} (X)
$$

- **原始转写:** `K-i(X)`
- **英文上下文:** of defining a group K-i(X): it is closely related to the
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.250 · `high`

$$
K^{0}(S^{i} \times X)
$$

- **原始转写:** `K0(Si× X)`
- **英文上下文:** group K0(Si× X). The very important Bott periodicity
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.250 · `high`

$$
K^{i}(X)
$$

- **原始转写:** `Ki(X)`
- **英文上下文:** theorem says that Ki(X) depends only on the parity of
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.250 · `high`

$$
K^{0}(X)
$$

- **原始转写:** `K0(X)`
- **英文上下文:** i, so there are in fact just two distinct K-groups, K0(X)
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.250 · `high`

$$
K^{1}(X)
$$

- **原始转写:** `K1(X)`
- **英文上下文:** and K1(X). See algebraic topology [IV.6 §6] for more
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.248-250 · `medium`

**中文导读：** 这是“结多项式”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This turns out to be good notation, although one could in principle use x and y in place of v - 1 and - v.

### T2. 定理 · PDF p.248-250 · `high`

**中文导读：** 这是“结多项式”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The theorem that underpins this theory, which is not at all obvious, is that it is possible to assign such polynomials to oriented links in a coherent fashion, uniquely, independent of any choice of a link’s diagram.

### T3. 理论陈述 · PDF p.248-250 · `medium`

**中文导读：** 这是“结多项式”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Firstly, consider the following instance of the skein relation: v - 1 P() - vP() = zP(Substituting the polynomial 1 for the polynomials of the two unknots, this shows that the HOMFLY polynomial of the two-component unlink is z - 1 (v - 1 - v).

### T4. 理论陈述 · PDF p.248-250 · `medium`

**中文导读：** 这是“结多项式”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (1) Substituting the previous answer for the unlink shows that the HOMFLY polynomial of the Hopf link is equal to z - 1 (v - 3 - v - 1) - zv - 1.

### T5. 理论陈述 · PDF p.248-250 · `medium`

**中文导读：** 这是“结多项式”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Substitution of the polynomial already calculated for the Hopf link and of course the value 1 for the unknot, shows that P(trefoil) = - v - 4 + 2 v - 2 + z 2 v - 2.

### T6. 理论陈述 · PDF p.248-250 · `medium`

**中文导读：** 这是“结多项式”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A similar calculation shows that P(figure eight) = v 2 - 1 + v - 2 - z 2.


## 数学概念清单

- **W. B. R. Lickorish — W. B. R. Lickorish** · PDF p.248
- **knot — knot** · PDF p.248
- **link — link** · PDF p.248
- **skein 关系 — skein relation** · PDF p.249
- **positive — positive** · PDF p.249
- **negative — negative** · PDF p.249
- **proves — proves** · PDF p.249
- **except — except** · PDF p.249
- **纽结与物理 — Knots and Physics** · PDF p.250
- **引言 Knot 理论 — An Introduction to Knot Theory** · PDF p.250
- **Scientific Papers — Scientific Papers** · PDF p.250
- **群 — -groups** · PDF p.250
- **Bott periodicity — Bott periodicity** · PDF p.250
- **非 — not** · PDF p.250
- **定理 — theorem** · PDF p.250
- **distinct — distinct** · PDF p.250
- **See — See** · PDF p.250
- **格 — lattice** · PDF p.250

## 展开的原书交叉引用

### R1. 代数拓扑 (IV.6)

- **对应英文:** Algebraic Topology
- **图谱节点:** `field-algebraic-topology`
- **出现次数:** 1
- **证据 PDF 页:** 248
> 原文在 PDF 第 248 页显式引用“代数拓扑（IV.6）”。

### R2. 同伦群 (IV.6 §2)

- **对应英文:** Homotopy Groups
- **图谱节点:** `section-field-algebraic-topology-2-homotopy-groups-5b70090`
- **出现次数:** 1
- **证据 PDF 页:** 248
> 原文在 PDF 第 248 页显式引用“同伦群（IV.6 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
