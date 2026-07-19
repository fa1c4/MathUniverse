---
id: section-field-arithmetic-geometry-3-2-coordinate-rings-8d197d3
lang: cn
name: 坐标环
name_other: Coordinate Rings
name_cn: 坐标环
name_en: Coordinate Rings
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“坐标环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算术几何”以及数论知识体系中的位置。
summary_cn: 本节围绕“坐标环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算术几何”以及数论知识体系中的位置。
summary_en: Within “Arithmetic Geometry,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Coordinate Rings.” It is indexed as part of Number Theory and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- 复 affine variety
- coordinate 环
- every
- irreducibility
- reducible
- irreducible
- integral domain
- 代数的历史
- 几何
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.5 §3.2
book_page: 376
book_page_end: 377
pdf_page: 399
pdf_page_end: 400
author: Jordan S. Ellenberg
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#facc15'
keywords:
- 坐标环
- Coordinate Rings
- IV.5 §3.2
- 算术几何
- Arithmetic Geometry
- 复 affine variety
- coordinate 环
- every
- irreducibility
- reducible
- irreducible
- integral domain
- 代数的历史
- 几何
source_synopsis_en: ''
outline: []
parent: section-field-arithmetic-geometry-3-from-varieties-to-rings-to-schemes-b75024c
parent_article: field-arithmetic-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4331a3cd0ad95f783318e72df438579debf6f8df47c29b1ba694fe5ed0bfc305
source_character_count: 7383
content_path: cn/number-theory/section-field-arithmetic-geometry-3-2-coordinate-rings-8d197d3.md
relations:
- target: section-field-arithmetic-geometry-3-from-varieties-to-rings-to-schemes-b75024c
  type: belongs_to
  label: 归属
  note: “坐标环”是“从簇到环再到概形”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-algebraic-numbers
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“坐标环”显式引用“代数数论（IV.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 399
  count: 1
  evidence_en:
  - discussion after reading rings, ideals, and modules [III.81] (see also algebraic numbers [IV.1]). Let us recall that a
    complex affine variety (from now
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“坐标环”显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 399
  count: 1
  evidence_en:
  - two varieties, and if their coordinate rings Γ (X) and Γ (Y) are isomorphic [I.3 §4.1], then X and Y are in a sense the
    “same” variety. It is a short step from this
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“坐标环”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 399
  count: 1
  evidence_en:
  - value at every point of V . (More formally, we are defining an equivalence relation [I.2 §2.3] on the set of complex polynomials
    in two variables.) It turns out that
- target: concept-rings-ideals-modules
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“坐标环”显式引用“环、理想与模（III.81）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 399
  count: 1
  evidence_en:
  - discussion after reading rings, ideals, and modules [III.81] (see also algebraic numbers [IV.1]). Let us recall that a
    complex affine variety (from now
math_content_version: 0.5.0
source_catalog_id: section-field-arithmetic-geometry-3-2-coordinate-rings-8d197d3
definition_count: 6
theory_statement_count: 1
formula_count: 27
concept_marker_count: 9
expanded_reference_count: 4
formula_confidence:
  high: 16
  low: 6
  medium: 5
---

# 坐标环

> English: **Coordinate Rings**

## 概览

本节围绕“坐标环”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算术几何”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.5 §3.2**
- 书中页码：**376**
- PDF 页码：**399**
- 作者：**Jordan S. Ellenberg**
- 所属文章：**算术几何** / Arithmetic Geometry

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **从簇到环再到概形**：“坐标环”是“从簇到环再到概形”之下的原文章节节点。
- **书内交叉引用** → **代数数论**：原书在“坐标环”中显式指向“代数数论”（聚合 1 次）。
- **书内交叉引用** → **同态、同构与自同构**：原书在“坐标环”中显式指向“同态、同构与自同构”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“坐标环”中显式指向“关系”（聚合 1 次）。
- **书内交叉引用** → **环、理想与模**：原书在“坐标环”中显式指向“环、理想与模”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Coordinate Rings：完整数学理论卡

> English: **Coordinate Rings**

## 来源与覆盖

- **原书位置:** IV.5 §3.2
- **数学分支:** number-theory
- **定义陈述:** 6
- **理论陈述:** 1
- **公式:** 27
- **概念标记:** 9
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. coordinate 环

- **英文术语:** coordinate ring
- **证据位置:** PDF p.399-400; confidence `high`

**中文结构化表述：** 原文将该对象命名为“coordinate 环”；严格条件见英文陈述。

**原文严谨表述：**

> This ring is called the coordinate ring of X, and is denoted Γ (X).

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.399-400; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> This ring is denoted by C [x, y]/(x 2 + y 2 - 1).

### D3. irreducible

- **英文术语:** irreducible
- **证据位置:** PDF p.399-400; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“irreducible”： it is not reducible。

**原文严谨表述：**

> A variety is called irreducible if it is not reducible.

### D4. integral domain

- **英文术语:** integral domain
- **证据位置:** PDF p.399-400; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“integral domain”：, whenever f, g are nonzero elements of R, their product fg is also nonzero; the ring C [x, y] is a good example。

**原文严谨表述：**

> Moving from geometry to algebra, we recall that a ring R is called an integral domain if, whenever f, g are nonzero elements of R, their product fg is also nonzero; the ring C [x, y] is a good example.

### D5. integral domain

- **英文术语:** integral domain
- **证据位置:** PDF p.399-400; confidence `medium`

**中文结构化表述：** integral domain 的充要条件为：Γ (X) is an integral domain。

**原文严谨表述：**

> A variety X is irreducible if and only if Γ (X) is an integral domain.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.399-400; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> This function on V 1 is denoted by G ∗ (f).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.399 · `high`

$$
f(0, 1) = 7, f(f(1,1 0/) =2 7, 1,/ 2) = 7, f(i, 2) = 7,...,
$$

- **原始转写:** `f(0, 1) = 7, f(f(1,1 0/) =2 7, 1,/2) = 7, f(i,2) = 7,...,`
- **英文上下文:** Branches of Mathematics at various points on V, we notice that f keeps taking the same value; indeed, since x2+ y2= 1 for all (x, y) ∈V, we see that f =
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.399 · `high`

$$
x^{2} + y^{2} = 1 \text{for} all (x, y) \in V
$$

- **原始转写:** `x2+ y2= 1 for all (x, y) ∈V`
- **英文上下文:** 2) = 7,..., we notice that f keeps taking the same value; indeed, 2(x2+ y2) + 5 takes the value 7 at every point on V. So 2x2+ 2y2+ 5 and 7 are just different names for the
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.399 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2(x^{2} + y^{2}) +
```

- **原始转写:** `2(x2+ y2) +`
- **英文上下文:** 2(x2+ y2) + 5 takes the value 7 at every point on V.
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.399 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + 2y^{2} +
```

- **原始转写:** `x2+ 2y2+`
- **英文上下文:** So 2x2+ 2y2+ 5 and 7 are just different names for the
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.399 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2}+y^{2} -
```

- **原始转写:** `x2+y2-`
- **英文上下文:** ence is a multiple of x2+y2-1. Thus, the ring of poly-
- **转写说明:** expression appears truncated

### F6. mathematical-expression · PDF p.399 · `high`

$$
\mathbb{C}[x, y]/(x^{2} + y^{2} -1).
$$

- **原始转写:** `C[x, y]/(x2+ y2-1).`
- **英文上下文:** nomial functions on V is the quotient of C[x, y] by the ideal generated by x2+ y2-1. This ring is denoted by We have shown how to attach a ring of functions to any variety. It is not hard to show that, if X and Y are
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.399 · `high`

$$
x^{2} + y^{2} = 1.
$$

- **原始转写:** `x2+ y2= 1.`
- **英文上下文:** variety V we could define is the set of points (x, y) in C2satisfying our favorite equation Then V is what we called in the previous section “the unit circle,” though in fact the shape of the set of
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.399 · `high`

$$
x^{2} = y^{2}
$$

- **原始转写:** `x2= y2`
- **英文上下文:** neither of which is the whole of X. For example, the variety (9) in C2is the union of the lines x = y and x = -y. A vari-
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.399 · `high`

$$
x = -y
$$

- **原始转写:** `x = -y`
- **英文上下文:** in C2is the union of the lines x = y and x = -y. A vari-
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.399 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f = 2x^{2}+2y^{2} +
```

- **原始转写:** `f = 2x2+2y2+`
- **英文上下文:** function f = 2x2+2y2+5. If we evaluate this function
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.400 · `high`

$$
f = x -y
$$

- **原始转写:** `f = x -y`
- **英文上下文:** ple is illustrative: consider the two functions f = x -y
- **转写说明:** clean mathematical typography

### F12. definition · PDF p.400 · `high`

$$
g = x + y
$$

- **原始转写:** `g = x + y`
- **英文上下文:** and g = x + y on the variety X defined by (9). Nei-
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.400 · `medium`

$$
g(1, 1)
$$

- **原始转写:** `g(1, 1)`
- **英文上下文:** instance, that f (1, -1) is nonzero, as is g(1, 1). Their
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.400 · `medium`

$$
f (1, -1)
$$

- **原始转写:** `f (1, -1)`
- **英文上下文:** instance, that f (1, -1) is nonzero, as is g(1, 1). Their
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.400 · `high`

$$
x^{2} -y^{2}
$$

- **原始转写:** `x2-y2`
- **英文上下文:** product, however, is x2-y2, which is equal to zero
- **转写说明:** clean mathematical typography

### F16. definition · PDF p.400 · `high`

$$
F :\mathbb{C}^{3} \to \mathbb{C}^{2}
$$

- **原始转写:** `F : C3→C2`
- **英文上下文:** equation xyz = 1. Then the map F : C3→C2defined
- **转写说明:** clean mathematical typography

### F17. definition · PDF p.400 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
xyz =
```

- **原始转写:** `xyz =`
- **英文上下文:** equation xyz = 1. Then the map F : C3→C2defined
- **转写说明:** expression appears truncated

### F18. mathematical-expression · PDF p.400 · `high`

$$
2(x + yz), 1
$$

- **原始转写:** `2(x + yz), 1`
- **英文上下文:** by 3.3 2i(x -yz) F(x, y, z) =
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.400 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(x, y, z) =
```

- **原始转写:** `F(x, y, z) =`
- **英文上下文:** 2(x + yz), 1 2i(x -yz) We have seen that each variety X gives rise to a ring Γ (X), and furthermore that the algebraic study of these
- **转写说明:** expression appears truncated

### F20. mathematical-expression · PDF p.400 · `medium`

$$
(x -yz)
$$

- **原始转写:** `(x -yz)`
- **英文上下文:** 3.3 2(x + yz), 1 F(x, y, z) = We have seen that each variety X gives rise to a ring
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.400 · `high`

$$
G : V_{1} \to V_{2}
$$

- **原始转写:** `G : V1 →V2`
- **英文上下文:** varieties. We merely observe that if G : V1 →V2 is a
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.400 · `high`

$$
G^{\ast}(f)
$$

- **原始转写:** `G∗(f)`
- **英文上下文:** function on V1 is denoted by G∗(f). For example, if f
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.400 · `medium`

$$
\mathbb{C} \subset Γ (V)
$$

- **原始转写:** `C ⊂Γ (V)`
- **英文上下文:** V, and therefore C ⊂Γ (V) for every variety V. Since Z
- **转写说明:** fragment, residual prose, or long multi-line expression

### F24. equation-or-identity · PDF p.400 · `high`

$$
F^{\ast} (f) =\frac{1}{2}(x + yz) +\frac{1}{2i}(x -yz)
$$

- **原始转写:** `F∗(f) =12(x + yz) + 12i(x -yz)`
- **英文上下文:** is the function x + y on V, and F is the map above, does not contain C as a subring, it is not the coordinate ring of any variety. that G∗is a C-algebra homomorphism (that is, a homo-
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.400 · `high`

$$
Γ (V_{2})
$$

- **原始转写:** `Γ (V2)`
- **英文上下文:** itself) from Γ (V2) to Γ (V1). What is more, one has the
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.400 · `high`

$$
Γ (V_{1})
$$

- **原始转写:** `Γ (V1)`
- **英文上下文:** itself) from Γ (V2) to Γ (V1). What is more, one has the
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.400 · `medium`

$$
Γ (V) to Γ (W).
$$

- **原始转写:** `Γ (V) to Γ (W).`
- **英文上下文:** nomial functions sending W to V and the C-algebra object” whose geometry is determined by algebraic properties of R? The grammarian needed to invent a Schemes
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 定理 · PDF p.399-400 · `high`

**中文导读：** 这是“Coordinate Rings”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> What is more, one has the following theorem.


## 数学概念清单

- **复 affine variety — complex affine variety** · PDF p.399
- **coordinate 环 — coordinate ring** · PDF p.399
- **every — every** · PDF p.399
- **irreducibility — irreducibility** · PDF p.399
- **reducible — reducible** · PDF p.399
- **irreducible — irreducible** · PDF p.399
- **integral domain — integral domain** · PDF p.400
- **代数的历史 — History of Algebraic** · PDF p.400
- **几何 — Geometry** · PDF p.400

## 展开的原书交叉引用

### R1. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 399
> 原文在 PDF 第 399 页显式引用“Relations（I.2 §2.3）”。

### R2. Homomorphisms, Isomorphisms, and Automorphisms (I.3 §4.1)

- **对应英文:** Homomorphisms, Isomorphisms, and Automorphisms
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91`
- **出现次数:** 1
- **证据 PDF 页:** 399
> 原文在 PDF 第 399 页显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”。

### R3. 环、理想与模 (III.81)

- **对应英文:** Rings, Ideals, and Modules
- **图谱节点:** `concept-rings-ideals-modules`
- **出现次数:** 1
- **证据 PDF 页:** 399
> 原文在 PDF 第 399 页显式引用“环、理想与模（III.81）”。

### R4. 代数数论 (IV.1)

- **对应英文:** Algebraic Numbers
- **图谱节点:** `field-algebraic-numbers`
- **出现次数:** 1
- **证据 PDF 页:** 399
> 原文在 PDF 第 399 页显式引用“代数数论（IV.1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
