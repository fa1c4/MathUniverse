---
id: section-result-weil-2-zeta-functions-of-curves-61ee5ee
lang: cn
name: 曲线的 zeta 函数
name_other: Zeta Functions of Curves
name_cn: 曲线的 zeta 函数
name_en: Zeta Functions of Curves
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“曲线的 zeta 函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“Weil 猜想”以及几何知识体系中的位置。
summary_cn: 本节围绕“曲线的 zeta 函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“Weil 猜想”以及几何知识体系中的位置。
summary_en: Within “The Weil Conjectures,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Zeta Functions of Curves.” It is indexed as part of Geometry and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
- 曲线
- 环
- 多项式函数
- 射影
- smoothness
- 代数几何的Foundations
- 抽象
- Frobenius 映射
- Bul
- American 数学 Society的letin
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: V.35 §2
book_page: 730
book_page_end: 731
pdf_page: 753
pdf_page_end: 754
author: Brian Osserman
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- 曲线的 zeta 函数
- Zeta Functions of Curves
- V.35 §2
- Weil 猜想
- The Weil Conjectures
- 曲线
- 环
- 多项式函数
- 射影
- smoothness
- 代数几何的Foundations
- 抽象
- Frobenius 映射
- Bul
- American 数学 Society的letin
source_synopsis_en: ''
outline: []
parent: result-weil
parent_article: result-weil
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: b52c911ff51469cb77726dd3ec538c13b3b28d6dce507421eabad116d88472d0
source_character_count: 5591
content_path: cn/geometry/section-result-weil-2-zeta-functions-of-curves-61ee5ee.md
relations:
- target: result-weil
  type: belongs_to
  label: 归属
  note: “曲线的 zeta 函数”是“Weil 猜想”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-algebraic-geometry-10-classification-of-curves-3ce7026
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曲线的 zeta 函数”显式引用“Classification of Curves（IV.4 §10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 753
  count: 1
  evidence_en:
  - In order to state Schmidt’s result, recall that there is a notion of the genus [IV.4 §10] of a smooth projective
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曲线的 zeta 函数”显式引用“Manifolds and Differential Geometry（I.3 §6.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 753
  count: 1
  evidence_en:
  - smoothness on C , which is analogous to asking that C be a manifold [I.3 §6.9]. In order to state Schmidt’s result, recall
    that there is
- target: concept-modular-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曲线的 zeta 函数”显式引用“模算术（III.58）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 754
  count: 1
  evidence_en:
  - 'a point (x, y) ∈ F 2 to the point (x q m , y q m ) . It is a simple extension of fermat’s little theorem [III.58] that
    if t ∈ F q m , then t q m = t . Moreover, the converse holds:'
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曲线的 zeta 函数”显式引用“Quotients（I.3 §3.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 753
  count: 1
  evidence_en:
  - on C should be considered the same. Formally, O C is simply the quotient [I.3 §3.3] ring F q [x, y]/(f(x, y)) . Artin’s
    basic observation was that the definition of the
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“曲线的 zeta 函数”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 753
  count: 1
  evidence_en:
  - two variables), modulo the equivalence relation [I.2 §2.3] that two functions taking the same values on C should be considered
    the same. Formally, O C is
math_content_version: 0.5.0
source_catalog_id: section-result-weil-2-zeta-functions-of-curves-61ee5ee
definition_count: 2
theory_statement_count: 3
formula_count: 33
concept_marker_count: 10
expanded_reference_count: 5
formula_confidence:
  low: 2
  high: 27
  medium: 4
---

# 曲线的 zeta 函数

> English: **Zeta Functions of Curves**

## 概览

本节围绕“曲线的 zeta 函数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“Weil 猜想”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**V.35 §2**
- 书中页码：**730**
- PDF 页码：**753**
- 作者：**Brian Osserman**
- 所属文章：**Weil 猜想** / Weil Conjectures

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **Weil 猜想**：“曲线的 zeta 函数”是“Weil 猜想”之下的原文章节节点。
- **书内交叉引用** → **曲线的分类**：原书在“曲线的 zeta 函数”中显式指向“曲线的分类”（聚合 1 次）。
- **书内交叉引用** → **流形与微分几何**：原书在“曲线的 zeta 函数”中显式指向“流形与微分几何”（聚合 1 次）。
- **书内交叉引用** → **模算术**：原书在“曲线的 zeta 函数”中显式指向“模算术”（聚合 1 次）。
- **书内交叉引用** → **商**：原书在“曲线的 zeta 函数”中显式指向“商”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“曲线的 zeta 函数”中显式指向“关系”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Zeta Functions of Curves：完整数学理论卡

> English: **Zeta Functions of Curves**

## 来源与覆盖

- **原书位置:** V.35 §2
- **数学分支:** geometry
- **定义陈述:** 2
- **理论陈述:** 3
- **公式:** 33
- **概念标记:** 10
- **显式引用:** 5

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.753-754; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Here, “plane” means F 2 q, that is, the set of all pairs (x, y) with x and y in F q.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.753-754; confidence `medium`

**中文结构化表述：** 的充要条件为：(x, y) ∈ F 2 q m 。

**原文严谨表述：**

> It immediately follows that a point (x, y) ∈ F 2 is a fixed point of Φ q m if and only if (x, y) ∈ F 2 q m.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.753 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x, y) =
```

- **原始转写:** `f(x, y) =`
- **英文上下文:** “plane” F2defined by the same equation f(x, y) = 0. If
- **转写说明:** expression appears truncated

### F2. definition · PDF p.753 · `high`

$$
N_{m} (C)
$$

- **原始转写:** `Nm(C)`
- **英文上下文:** Fqm for m ⩾1. For each m ⩾1 let us define Nm(C) to
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.753 · `high`

$$
C(\mathbb{F}_{q m} ).
$$

- **原始转写:** `C(Fqm).`
- **英文上下文:** be the number of points belonging to the curve C(Fqm).
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.753 · `high`

$$
N_{1}(C), N_{2}(C), N_{3}(C),...
$$

- **原始转写:** `N1(C), N2(C), N3(C),...`
- **英文上下文:** Fqm for m ⩾1. For each m ⩾1 let us define Nm(C) to be the number of points belonging to the curve C(Fqm). try to understand. Given our plane curve C, we can define the ring
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.753 · `high`

$$
\mathbb{F}_{q}[x, y]/(f(x, y)).
$$

- **原始转写:** `Fq[x, y]/(f(x, y)).`
- **英文上下文:** [I.2 §2.3] that two functions taking the same values on C should be considered the same. Formally, OC is Artin’s basic observation was that the definition of the Dedekind zeta function could be applied equally well
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.753 · `high`

$$
Z_{C}(t)
$$

- **原始转写:** `ZC(t)`
- **英文上下文:** to the ring OC, yielding a zeta function ZC(t) associ-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.753 · `high`

$$
N_{m} (C)t^{m}
$$

- **原始转写:** `Nm(C)tm`
- **英文上下文:** ∞ \sum. (1)
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.753 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Z_{C}(t) =
```

- **原始转写:** `ZC(t) =`
- **英文上下文:**. (1) m m=1
- **转写说明:** expression appears truncated

### F9. definition · PDF p.753 · `high`

$$
m=1
$$

- **原始转写:** `m=1`
- **英文上下文:** ZC(t) = exp m Schmidt generalized Artin’s definition to all curves over finite fields, and gave an elegant description of
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.753 · `high`

$$
q = p^{r}
$$

- **原始转写:** `q = pr`
- **英文上下文:** where q = prfor some prime number p and some pos-
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.754 · `medium`

$$
(1 -t)(P(t)1 -qt),
$$

- **原始转写:** `(1 -t)(P(t)1 -qt),`
- **英文上下文:** curve C over Fq of genus g, we have complex numbers, but which had not been proved rig- (2) ZC(t) =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.754 · `medium`

$$
t \mapsto 1/qt
$$

- **原始转写:** `t ↦1/qt`
- **英文上下文:** tion in terms of the substitution t ↦1/qt. If we set
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.754 · `high`

$$
t = q^{- s}
$$

- **原始转写:** `t = q-s`
- **英文上下文:** t = q-s, this gives a functional equation for the substi-
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.754 · `medium`

$$
s \mapsto 1-s
$$

- **原始转写:** `s ↦1-s`
- **英文上下文:** tution s ↦1-s, as in Riemann’s original work. The Rie-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. definition · PDF p.754 · `high`

$$
(s) =^{1}
$$

- **原始转写:** `(s) =1`
- **英文上下文:** mann hypothesis for C is then the statement that the was always a global object, in that it was defined by 2, or, equivalently, a single collection of polynomial equations, in either
- **转写说明:** clean mathematical typography

### F16. definition · PDF p.754 · `high`

$$
Z_{C}(q^{- s} )
$$

- **原始转写:** `ZC(q-s)`
- **英文上下文:** mann hypothesis for C is then the statement that the was always a global object, in that it was defined by 2, or, equivalently, a single collection of polynomial equations, in either
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.754 · `high`

$$
q^{- 1 / 2}
$$

- **原始转写:** `q-1/2`
- **英文上下文:** that the roots of P(t) all have norm equal to q-1/2. It
- **转写说明:** clean mathematical typography

### F18. inequality · PDF p.754 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|N_{m} (C) -q^{m} + 1| \le 2g\intq^{m}
```

- **原始转写:** `|Nm(C) -qm+ 1| ⩽2g\intqm`
- **英文上下文:** affine or projective space. Weil realized that it would is an elementary observation that this is equivalent to which are obtained by gluing together affine algebraic The next step in exploiting the geometric nature of
- **转写说明:** clean mathematical typography

### F19. inequality · PDF p.754 · `high`

$$
m \ge 1.
$$

- **原始转写:** `m ⩾1.`
- **英文上下文:** affine or projective space. Weil realized that it would is an elementary observation that this is equivalent to which are obtained by gluing together affine algebraic The next step in exploiting the geometric nature of
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.754 · `high`

$$
(x^{q m}, y^{q m} )
$$

- **原始转写:** `(xqm, yqm)`
- **英文上下文:** the Frobenius map, which is the map Φqm that sends was also an important precursor to Grothendieck’s immensely successful theory of schemes [IV.5 §3]. ple extension of fermat’s little theorem [III.58] that
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.754 · `high`

$$
(x, y) \in F^{2}
$$

- **原始转写:** `(x, y) ∈F2`
- **英文上下文:** the Frobenius map, which is the map Φqm that sends was also an important precursor to Grothendieck’s immensely successful theory of schemes [IV.5 §3]. ple extension of fermat’s little theorem [III.58] that
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.754 · `high`

$$
t^{q m} = t
$$

- **原始转写:** `tqm= t`
- **英文上下文:** if t ∈Fqm, then tqm= t. Moreover, the converse holds:
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.754 · `high`

$$
t \in \mathbb{F}_{q}m
$$

- **原始转写:** `t ∈Fqm`
- **英文上下文:** if t ∈Fqm, then tqm= t. Moreover, the converse holds:
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.754 · `high`

$$
t^{q m} = t,
$$

- **原始转写:** `tqm= t,`
- **英文上下文:** if F is a field containing Fqm, and t ∈F satisfies tqm= t,
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.754 · `high`

$$
Z_{V} (t)
$$

- **原始转写:** `ZV (t)`
- **英文上下文:** further, studying zeta functions ZV (t) associated with
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.754 · `high`

$$
t^{q m} -t
$$

- **原始转写:** `tqm-t`
- **英文上下文:** particular in F, the polynomial tqm-t can have at most
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.754 · `high`

$$
(x, y) \in \mathbb{F}^{2}
$$

- **原始转写:** `(x, y) ∈F2`
- **英文上下文:** fixed point of Φqm if and only if (x, y) ∈F2
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.754 · `high`

$$
(s + t)^{q m} = s^{q m} + t^{q m}, \text{if} s, t
$$

- **原始转写:** `(s + t)qm= sqm+ tqm, if s, t`
- **英文上下文:** qm. Moreover, an utterly natural extension of the case of curves: in any field containing Fqn. Because the coefficients of (i) ZV (t) is a rational function of t;
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.754 · `high`

$$
(i) Z_{V} (t)
$$

- **原始转写:** `(i) ZV (t)`
- **英文上下文:** (i) ZV (t) is a rational function of t;
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.754 · `high`

$$
f (\Phi _{q m} (x, y)) = f(x^{q m}, y^{q m} ) = (f(x, y)) f(x, y) =^{q m} 0, \text{then}= 0,
$$

- **原始转写:** `f (Φqm(x, y)) = f(xqm, yqm) = (f(x, y)) f(x, y) =qm 0, then= 0,`
- **英文上下文:** in any field containing Fqn. Because the coefficients of (i) ZV (t) is a rational function of t; so we see that Φqm gives a map from C to itself. Thus, one might hope to study C(Fqm) by analyzing more gen-
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.754 · `medium`

$$
f (x, y)
$$

- **原始转写:** `f (x, y)`
- **英文上下文:** in any field containing Fqn. Because the coefficients of (i) ZV (t) is a rational function of t; so we see that Φqm gives a map from C to itself. Thus, one might hope to study C(Fqm) by analyzing more gen-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F32. mathematical-expression · PDF p.754 · `high`

$$
C(\mathbb{F}_{q m} )
$$

- **原始转写:** `C(Fqm)`
- **英文上下文:** one might hope to study C(Fqm) by analyzing more gen-
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.754 · `high`

$$
P_{i}(t)
$$

- **原始转写:** `Pi(t)`
- **英文上下文:** (iii) the roots of Pi(t) are interchanged with the roots
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.753-754 · `medium`

**中文导读：** 这是“Zeta Functions of Curves”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, in our geometric context we have the following equivalent and more elementary formula, which explicitly relates Z C (t) to the number of points over finite fields: ∞ ∑ N m (C) t m.

### T2. 定理 · PDF p.753-754 · `high`

**中文导读：** 这是“Zeta Functions of Curves”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The nicest form of Schmidt’s theorem applies to curves that satisfy two additional conditions.

### T3. 定理 · PDF p.753-754 · `high`

**中文导读：** 这是“Zeta Functions of Curves”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is a simple extension of fermat’s little theorem [III.58] that if t ∈ F q m, then t q m = t.


## 数学概念清单

- **曲线 — curve** · PDF p.753
- **环 — ring** · PDF p.753
- **多项式函数 — of polynomial functions** · PDF p.753
- **射影 — projective** · PDF p.753
- **smoothness — smoothness** · PDF p.753
- **代数几何的Foundations — Foundations of Algebraic Geometry** · PDF p.754
- **抽象 — abstract** · PDF p.754
- **Frobenius 映射 — Frobenius map** · PDF p.754
- **Bul — Bul-** · PDF p.754
- **American 数学 Society的letin — letin of the American Mathematical Society** · PDF p.754

## 展开的原书交叉引用

### R1. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 753
> 原文在 PDF 第 753 页显式引用“Relations（I.2 §2.3）”。

### R2. Quotients (I.3 §3.3)

- **对应英文:** Quotients
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b`
- **出现次数:** 1
- **证据 PDF 页:** 753
> 原文在 PDF 第 753 页显式引用“Quotients（I.3 §3.3）”。

### R3. Manifolds and Differential Geometry (I.3 §6.9)

- **对应英文:** Manifolds and Differential Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5`
- **出现次数:** 1
- **证据 PDF 页:** 753
> 原文在 PDF 第 753 页显式引用“Manifolds and Differential Geometry（I.3 §6.9）”。

### R4. 模算术 (III.58)

- **对应英文:** Modular Arithmetic
- **图谱节点:** `concept-modular-arithmetic`
- **出现次数:** 1
- **证据 PDF 页:** 754
> 原文在 PDF 第 754 页显式引用“模算术（III.58）”。

### R5. Classification of Curves (IV.4 §10)

- **对应英文:** Classification of Curves
- **图谱节点:** `section-field-algebraic-geometry-10-classification-of-curves-3ce7026`
- **出现次数:** 1
- **证据 PDF 页:** 753
> 原文在 PDF 第 753 页显式引用“Classification of Curves（IV.4 §10）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
