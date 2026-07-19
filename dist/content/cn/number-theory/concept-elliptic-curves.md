---
id: concept-elliptic-curves
lang: cn
name: 椭圆曲线
name_other: Elliptic Curves
name_cn: 椭圆曲线
name_en: Elliptic Curves
kind: concept
kind_label: 数学概念
branch: number-theory
branch_name: 数论
summary: 通常由非奇异三次方程定义、带有群结构的代数曲线，贯穿数论与密码学。
summary_cn: 通常由非奇异三次方程定义、带有群结构的代数曲线，贯穿数论与密码学。
summary_en: Elliptic Curves is presented as a central concept associated with Number Theory. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Jordan S. Ellenberg
- Abelian 簇
- 有限生成地生成
- Mordell-Weil
- 群
- 代数 stack
- 模曲线
- Galois repre
- sentations
- Langlands
- 纲领
- automorphic
- forms
- periods
- Hodge
- 理论
- Hodge conjec
- ture
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
section: III.21
book_page: 190
book_page_end: 191
pdf_page: 213
pdf_page_end: 214
author: Jordan S. Ellenberg
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#facc15'
keywords:
- 椭圆曲线
- Elliptic Curves
- III.21
- 数论
- Number Theory
- Jordan S. Ellenberg
- Abelian 簇
- 有限生成地生成
- Mordell-Weil
- 群
- 代数 stack
- 模曲线
- Galois repre
- sentations
- Langlands
- 纲领
- automorphic
- forms
- periods
- Hodge
- 理论
- Hodge conjec
- ture
source_synopsis_en: Elliptic Curves is presented as a central concept associated with Number Theory. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: d2aa812c430d1fdd9c701175c0e08f6e1fe0742c2f81f114b653b4171da4c1cb
source_character_count: null
content_path: cn/number-theory/concept-elliptic-curves.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: 椭圆曲线在本图中主要归入数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: result-bsd
  type: central_to
  label: 核心对象
  note: BSD 猜想直接研究椭圆曲线的有理点与 L 函数。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-modular-forms
  type: connected_to
  label: 深刻连接
  note: 模性把椭圆曲线与模形式连接起来。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: result-fermat-last
  type: used_in_proof
  label: 用于证明
  note: 费马大定理的证明通过椭圆曲线与模形式的联系完成。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: field-arithmetic-geometry
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“算术几何（IV.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - of rational points on elliptic curves, see arithmetic geometry [IV.5]. Since E(K) forms an Abelian group, given any prime
- target: result-bsd
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“Birch–Swinnerton-Dyer 猜想（V.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 213
  count: 1
  evidence_en:
  - do not know, though the birch-swinnerton-dyer conjecture [V.4] offers a conjectural formula for the
- target: result-fermat-last
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“费马大定理（V.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - number theory. Indeed, the proof of fermat’s last theorem [V.10] by Andrew Wiles is in the end a theorem about the Galois
    representations that arise from
- target: result-quintic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“五次方程不可根式求解（V.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - interesting? Because it turns out that the galois group [V.21] Gal ( K/K) ¯ permutes the set E( K)[p] ¯ . In fact, the
    action of Gal ( K/K) ¯ on the group ( Z /p Z ) 2 gives rise to
- target: concept-modular-forms
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“模形式（III.59）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - forms , which are generalized versions of the classical analytic functions called modular forms [III.59]. In another direction,
    if E is an elliptic curve over
- target: field-moduli-spaces-field
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“模空间理论（IV.8）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - Yet another point of view is presented by the moduli space [IV.8] of elliptic curves, denoted M 1 , 1 . This is itself
    a curve, but not an elliptic one. (In fact, if I am
- target: concept-number-fields
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“数域（III.63）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - look at E( K)[p] ¯ . It turns out that, when K is a number field [III.63] (or, for that matter, any field of characteristic
    not equal to p ), this group is isomorphic to
- target: result-mordell
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“曲线上的有理点与 Mordell 猜想（V.29）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 213
  count: 1
  evidence_en:
  - points on curves and the mordell conjecture [V.29]). Even when A is an elliptic curve, in which case we would call it
    E instead, there is a great deal that we
- target: concept-representations
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“表示（III.77）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - action of Gal ( K/K) ¯ on the group ( Z /p Z ) 2 gives rise to a representation [III.77] of the Galois group. This is
    a foundational example in the theory of Galois repre-
- target: result-riemann-roch
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“黎曼–罗赫定理（V.31）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - sion of E( C ) as a quotient is carried out with the help of elliptic functions [V.31].) Each elliptic curve gives rise
    in this way to a subset—indeed, a subgroup—of
- target: section-concept-symplectic-manifolds-3-symplectic-manifolds-895a6bf
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“辛流形（III.88 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - ates, which we denote E( C ) , is a complex manifold [III.88 §3]. It turns out that this manifold can always be expressed
    as the quotient of the complex plane by a cer-
- target: concept-varieties
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“代数簇（III.95）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 213
  count: 1
  evidence_en:
  - which we call E(K) . The connected projective varieties [III.95] that admit a group law of this kind are called Abelian
    varieties ; and elliptic curves are just
- target: section-field-algebraic-geometry-7-varieties-schemes-orbifolds-and-stacks-004e613
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“椭圆曲线”显式引用“Varieties, Schemes, Orbifolds, and Stacks（IV.4 §7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 214
  count: 1
  evidence_en:
  - curve at all—it is an object called, depending on whom you ask, an orbifold [IV.4 §7] or an algebraic stack — you can
    think of it as a curve from which someone has
math_content_version: 0.5.0
source_catalog_id: concept-elliptic-curves
definition_count: 4
theory_statement_count: 5
formula_count: 7
concept_marker_count: 18
expanded_reference_count: 13
formula_confidence:
  high: 6
  medium: 1
---

# 椭圆曲线

> English: **Elliptic Curves**

## 概览

通常由非奇异三次方程定义、带有群结构的代数曲线，贯穿数论与密码学。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**数论**
- 原书位置：**III.21**
- 书中页码：**190**
- PDF 页码：**213**
- 作者：**Jordan S. Ellenberg**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 直接联系

- **归属** → **数论**：椭圆曲线在本图中主要归入数论。
- **核心对象** → **Birch–Swinnerton-Dyer 猜想**：BSD 猜想直接研究椭圆曲线的有理点与 L 函数。
- **深刻连接** → **模形式**：模性把椭圆曲线与模形式连接起来。
- **用于证明** → **费马大定理**：费马大定理的证明通过椭圆曲线与模形式的联系完成。
- **书内交叉引用** → **算术几何**：原书在“椭圆曲线”中显式指向“算术几何”（聚合 1 次）。
- **书内交叉引用** → **Birch–Swinnerton-Dyer 猜想**：原书在“椭圆曲线”中显式指向“Birch–Swinnerton-Dyer 猜想”（聚合 1 次）。
- **书内交叉引用** → **费马大定理**：原书在“椭圆曲线”中显式指向“费马大定理”（聚合 1 次）。
- **书内交叉引用** → **五次方程不可根式求解**：原书在“椭圆曲线”中显式指向“五次方程不可根式求解”（聚合 1 次）。
- **书内交叉引用** → **模形式**：原书在“椭圆曲线”中显式指向“模形式”（聚合 1 次）。
- **书内交叉引用** → **模空间理论**：原书在“椭圆曲线”中显式指向“模空间理论”（聚合 1 次）。
- **书内交叉引用** → **数域**：原书在“椭圆曲线”中显式指向“数域”（聚合 1 次）。
- **书内交叉引用** → **曲线上的有理点与 Mordell 猜想**：原书在“椭圆曲线”中显式指向“曲线上的有理点与 Mordell 猜想”（聚合 1 次）。
- **书内交叉引用** → **表示**：原书在“椭圆曲线”中显式指向“表示”（聚合 1 次）。
- **书内交叉引用** → **黎曼–罗赫定理**：原书在“椭圆曲线”中显式指向“黎曼–罗赫定理”（聚合 1 次）。
- **书内交叉引用** → **辛流形**：原书在“椭圆曲线”中显式指向“辛流形”（聚合 1 次）。
- **书内交叉引用** → **代数簇**：原书在“椭圆曲线”中显式指向“代数簇”（聚合 1 次）。
- **书内交叉引用** → **簇、概形、轨形与栈**：原书在“椭圆曲线”中显式指向“簇、概形、轨形与栈”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 椭圆曲线：完整数学理论卡

> English: **Elliptic Curves**

## 来源与覆盖

- **原书位置:** III.21
- **数学分支:** number-theory
- **定义陈述:** 4
- **理论陈述:** 5
- **公式:** 7
- **概念标记:** 18
- **显式引用:** 13

## 严谨定义与定义性陈述

### D1. 群

- **英文术语:** group
- **证据位置:** PDF p.213-214; confidence `medium`

**中文结构化表述：** “群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This is in part because there are many values of “ X ” for which it is the case that “the simplest interesting example of X is an elliptic curve.” For instance, the points of an elliptic curve E with coordinates in K naturally form an Abelian group, which we call E(K).

### D2. Abelian 簇

- **英文术语:** Abelian varieties
- **证据位置:** PDF p.213-214; confidence `medium`

**中文结构化表述：** “Abelian 簇”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The connected projective varieties [III.95] that admit a group law of this kind are called Abelian varieties; and elliptic curves are just the Abelian varieties that are one dimensional.

### D3. 群

- **英文术语:** group
- **证据位置:** PDF p.213-214; confidence `high`

**中文结构化表述：** 原文将该对象命名为“群”；严格条件见英文陈述。

**原文严谨表述：**

> This subgroup is called E(K)[p].

### D4. periods

- **英文术语:** periods
- **证据位置:** PDF p.213-214; confidence `medium`

**中文结构化表述：** “periods”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (This expression of E(C) as a quotient is carried out with the help of elliptic functions [V.31].) Each elliptic curve gives rise in this way to a subset—indeed, a subgroup—of the complex numbers; the elements of this subgroup are called periods of the elliptic curve.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.213 · `high`

$$
y^{2} + a_{1}xy + a_{3}y = x^{3} + a_{2}x^{2} + a_{4}x + a_{6}.
$$

- **原始转写:** `y2+ a1xy + a3y = x3+ a2x2+ a4x + a6.`
- **英文上下文:** elliptic curve is a curve in the plane determined by an equation of the form (1) When the characteristic of K is not 2, we can trans-
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.213 · `high`

$$
y^{2} = f (x),
$$

- **原始转写:** `y2= f (x),`
- **英文上下文:** form this equation into the simpler form y2= f (x),
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.214 · `high`

$$
(\mathbb{Z}/p\mathbb{Z})^{2}
$$

- **原始转写:** `(Z/pZ)2`
- **英文上下文:** (Z/pZ)2, no matter what choice of E we started with.
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.214 · `high`

$$
am+bn
$$

- **原始转写:** `am+bn`
- **英文上下文:** am+bn for some pair of integers a, b (not necessarily
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.214 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 5 \times 17 -12 \times 7.
```

- **原始转写:** `= 5 × 17 -12 × 7.`
- **英文上下文:** 17 and 7 is 1, and sure enough we can express 1 as the analytic functions called modular forms [III.59]. In another direction, if E is an elliptic curve over The algorithm works as follows. Assume that m is
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.214 · `medium`

$$
E(\mathbb{C})
$$

- **原始转写:** `E(C)`
- **英文上下文:** ates, which we denote E(C), is a complex manifold
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. inequality · PDF p.214 · `high`

$$
r_{1} < n
$$

- **原始转写:** `r1 < n`
- **英文上下文:** Now since r1 < n we may divide n by r1 to obtain a
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.213-214 · `high`

**中文导读：** 这是“椭圆曲线”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The connected projective varieties [III.95] that admit a group law of this kind are called Abelian varieties; and elliptic curves are just the Abelian varieties that are one dimensional.

### T2. 猜想 · PDF p.213-214 · `high`

**中文导读：** 这是“椭圆曲线”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Mordell-Weil theorem tells us that, when K is a number field and A is an Abelian variety, A(K) is actually a finitely generated Abelian group, called a Mordell-Weil group; these Abelian groups are much studied but have retained much of their mystery (see rational points on curves and the mordell conjecture [V.29]).

### T3. 猜想 · PDF p.213-214 · `high`

**中文导读：** 这是“椭圆曲线”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Even when A is an elliptic curve, in which case we would call it E instead, there is a great deal that we do not know, though the birch-swinnerton-dyer conjecture [V.4] offers a conjectural formula for the III.22.

### T4. 定理 · PDF p.213-214 · `high`

**中文导读：** 这是“椭圆曲线”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, the proof of fermat’s last theorem [V.10] by Andrew Wiles is in the end a theorem about the Galois representations that arise from elliptic curves.

### T5. 猜想 · PDF p.213-214 · `high`

**中文导读：** 这是“椭圆曲线”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The Hodge conjecture, a central question in the theory, is one of the Clay Institute’s million-dollar-prize problems.) Yet another point of view is presented by the moduli space [IV.8] of elliptic curves, denoted M 1, 1.


## 数学概念清单

- **Jordan S. Ellenberg — Jordan S. Ellenberg** · PDF p.213
- **Abelian 簇 — Abelian varieties** · PDF p.213
- **有限生成地生成 — finitely generated** · PDF p.213
- **Mordell-Weil — Mordell-Weil** · PDF p.213
- **群 — group** · PDF p.213
- **代数 stack — algebraic stack** · PDF p.214
- **模曲线 — modular curve** · PDF p.214
- **Galois repre — Galois repre-** · PDF p.214
- **sentations — sentations** · PDF p.214
- **Langlands — Langlands** · PDF p.214
- **纲领 — program** · PDF p.214
- **automorphic — automorphic** · PDF p.214
- **forms — forms** · PDF p.214
- **periods — periods** · PDF p.214
- **Hodge — Hodge** · PDF p.214
- **理论 — theory** · PDF p.214
- **Hodge conjec — Hodge conjec-** · PDF p.214
- **ture — ture** · PDF p.214

## 展开的原书交叉引用

### R1. 模形式 (III.59)

- **对应英文:** Modular Forms
- **图谱节点:** `concept-modular-forms`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“模形式（III.59）”。

### R2. 数域 (III.63)

- **对应英文:** Number Fields
- **图谱节点:** `concept-number-fields`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“数域（III.63）”。

### R3. 表示 (III.77)

- **对应英文:** Representations
- **图谱节点:** `concept-representations`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“表示（III.77）”。

### R4. 辛流形 (III.88 §3)

- **对应英文:** Symplectic Manifolds
- **图谱节点:** `section-concept-symplectic-manifolds-3-symplectic-manifolds-895a6bf`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“辛流形（III.88 §3）”。

### R5. 代数簇 (III.95)

- **对应英文:** Varieties
- **图谱节点:** `concept-varieties`
- **出现次数:** 1
- **证据 PDF 页:** 213
> 原文在 PDF 第 213 页显式引用“代数簇（III.95）”。

### R6. Varieties, Schemes, Orbifolds, and Stacks (IV.4 §7)

- **对应英文:** Varieties, Schemes, Orbifolds, and Stacks
- **图谱节点:** `section-field-algebraic-geometry-7-varieties-schemes-orbifolds-and-stacks-004e613`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“Varieties, Schemes, Orbifolds, and Stacks（IV.4 §7）”。

### R7. 算术几何 (IV.5)

- **对应英文:** Arithmetic Geometry
- **图谱节点:** `field-arithmetic-geometry`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“算术几何（IV.5）”。

### R8. 模空间理论 (IV.8)

- **对应英文:** Moduli Spaces
- **图谱节点:** `field-moduli-spaces-field`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“模空间理论（IV.8）”。

### R9. 费马大定理 (V.10)

- **对应英文:** Fermat’s Last Theorem
- **图谱节点:** `result-fermat-last`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“费马大定理（V.10）”。

### R10. 五次方程不可根式求解 (V.21)

- **对应英文:** The Insolubility of the Quintic
- **图谱节点:** `result-quintic`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“五次方程不可根式求解（V.21）”。

### R11. 曲线上的有理点与 Mordell 猜想 (V.29)

- **对应英文:** Rational Points on Curves and the Mordell Conjecture
- **图谱节点:** `result-mordell`
- **出现次数:** 1
- **证据 PDF 页:** 213
> 原文在 PDF 第 213 页显式引用“曲线上的有理点与 Mordell 猜想（V.29）”。

### R12. 黎曼-罗赫定理 (V.31)

- **对应英文:** The Riemann-Roch Theorem
- **图谱节点:** `result-riemann-roch`
- **出现次数:** 1
- **证据 PDF 页:** 214
> 原文在 PDF 第 214 页显式引用“黎曼-罗赫定理（V.31）”。

### R13. Birch-Swinnerton-Dyer 猜想 (V.4)

- **对应英文:** The Birch-Swinnerton-Dyer Conjecture
- **图谱节点:** `result-bsd`
- **出现次数:** 1
- **证据 PDF 页:** 213
> 原文在 PDF 第 213 页显式引用“Birch-Swinnerton-Dyer 猜想（V.4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
