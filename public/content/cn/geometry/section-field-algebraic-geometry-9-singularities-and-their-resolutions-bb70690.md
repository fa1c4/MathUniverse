---
id: section-field-algebraic-geometry-9-singularities-and-their-resolutions-bb70690
lang: cn
name: 奇点及其消解
name_other: Singularities and Their Resolutions
name_cn: 奇点及其消解
name_en: Singularities and Their Resolutions
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“奇点及其消解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_cn: 本节围绕“奇点及其消解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_en: Within “Algebraic Geometry,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Singularities and Their Resolutions.” It is indexed as part of Geometry and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- implicit
- 函数定理
- smooth
- singular
- 临界点
- equivalent
- Du Val 奇点
- rational double 点
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: IV.4 §9
book_page: 367
book_page_end: 369
pdf_page: 390
pdf_page_end: 392
author: János Kollár
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- 奇点及其消解
- Singularities and Their Resolutions
- IV.4 §9
- 代数几何
- Algebraic Geometry
- implicit
- 函数定理
- smooth
- singular
- 临界点
- equivalent
- Du Val 奇点
- rational double 点
source_synopsis_en: ''
outline: []
parent: field-algebraic-geometry
parent_article: field-algebraic-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1edab44402ba5e0719a94a0045e91f2c36042c0d1b7fcd360894a2c40abe7ca6
source_character_count: 7792
content_path: cn/geometry/section-field-algebraic-geometry-9-singularities-and-their-resolutions-bb70690.md
relations:
- target: field-algebraic-geometry
  type: belongs_to
  label: 归属
  note: “奇点及其消解”是“代数几何”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-lie-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“奇点及其消解”显式引用“李理论（III.48）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 392
  count: 1
  evidence_en:
  - The names should bring to mind the classification of lie groups [III.48]. The connections are numerous but not easy to
    explain. When n = 3, these are also
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-geometry-9-singularities-and-their-resolutions-bb70690
definition_count: 2
theory_statement_count: 2
formula_count: 40
concept_marker_count: 8
expanded_reference_count: 1
formula_confidence:
  high: 30
  low: 9
  medium: 1
---

# 奇点及其消解

> English: **Singularities and Their Resolutions**

## 概览

本节围绕“奇点及其消解”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**IV.4 §9**
- 书中页码：**367**
- PDF 页码：**390**
- 作者：**János Kollár**
- 所属文章：**代数几何** / Algebraic Geometry

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **代数几何**：“奇点及其消解”是“代数几何”之下的原文章节节点。
- **书内交叉引用** → **李理论**：原书在“奇点及其消解”中显式指向“李理论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Singularities and Their Resolutions：完整数学理论卡

> English: **Singularities and Their Resolutions**

## 来源与覆盖

- **原书位置:** IV.4 §9
- **数学分支:** geometry
- **定义陈述:** 2
- **理论陈述:** 2
- **公式:** 40
- **概念标记:** 8
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. smooth

- **英文术语:** smooth
- **证据位置:** PDF p.390-392; confidence `medium`

**中文结构化表述：** “smooth”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Such points are called smooth.

### D2. singular

- **英文术语:** singular
- **证据位置:** PDF p.390-392; confidence `medium`

**中文结构化表述：** “singular”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Points that are not smooth are called singular.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.391 · `high`

$$
f(x_{1},..., x_{n})
$$

- **原始转写:** `f(x1,..., xn)`
- **英文上下文:** is, functions f(x1,..., xn) that can be written as “poly-
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.391 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(0) =
```

- **原始转写:** `f(0) =`
- **英文上下文:** we shall assume that f(0) = 0. Two functions f, g
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.391 · `high`

$$
x_{i} \mapsto \phi _{i}(x)
$$

- **原始转写:** `xi ↦φi(x)`
- **英文上下文:** change xi ↦φi(x), where each φi is given by a power
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.391 · `high`

$$
f(\phi _{1}(x),..., \phi _{n}(x)) = g(x).
$$

- **原始转写:** `f(φ1(x),..., φn(x)) = g(x).`
- **英文上下文:** are considered to be equivalent if there is a coordinate change xi ↦φi(x), where each φi is given by a power In the one-variable case, any f can be written as f = xm(am + am+1x + · · ·),
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.391 · `high`

$$
f = x^{m} (a_{m} + a_{m + 1} x + \cdot \cdot \cdot ),
$$

- **原始转写:** `f = xm(am + am+1x + · · ·),`
- **英文上下文:** series, such that f(φ1(x),..., φn(x)) = g(x). In the one-variable case, any f can be written as where am ≠0. The (inverse of the) substitution x ↦xm√am + am+1x + · · ·
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.391 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x \mapsto x^{m}\sqrt{}a_{m} + a_{m + 1} x + \cdot \cdot \cdot
```

- **原始转写:** `x ↦xm√am + am+1x + · · ·`
- **英文上下文:** f = xm(am + am+1x + · · ·), where am ≠0. The (inverse of the) substitution then shows that f is equivalent to xm. The functions xmare inequivalent for different values of m, so in this
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.391 · `high`

$$
y^{2} = x^{3}.
$$

- **原始转写:** `y2= x3.`
- **英文上下文:** Figure 3 Singular cubics: (a) y2= x3+ x2and (b) y2= x3.
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.391 · `high`

$$
y^{2} = x^{3} + x^{2}
$$

- **原始转写:** `y2= x3+ x2`
- **英文上下文:** Figure 3 Singular cubics: (a) y2= x3+ x2and (b) y2= x3.
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.391 · `high`

$$
ax + by = 0,
$$

- **原始转写:** `ax + by = 0,`
- **英文上下文:** dominate. If we have only linear terms ax + by = 0,
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.391 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
ax+by +cx^{2}+gxy +ey^{2}+\cdot \cdot \cdot =
```

- **原始转写:** `ax+by +cx2+gxy +ey2+· · · =`
- **英文上下文:** dominate. If we have only linear terms ax + by = 0, we get a line through the origin, and an algebraic curve ax + by = 0, at least for very small values of x and y. The study of a curve near another point with coordin-
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.391 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
ax + by =
```

- **原始转写:** `ax + by =`
- **英文上下文:** ax + by = 0, at least for very small values of x and y.
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.391 · `high`

$$
(p, q) = (0, 0)
$$

- **原始转写:** `(p, q) = (0, 0)`
- **英文上下文:** ates (p, q) can be reduced to the case (p, q) = (0, 0) via
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.391 · `medium`

$$
(x, y) \mapsto (x -p, y -q).
$$

- **原始转写:** `(x, y) ↦(x -p, y -q).`
- **英文上下文:** The study of a curve near another point with coordinates (p, q) can be reduced to the case (p, q) = (0, 0) via In general, if f(0) = 0 and f has a (nonzero) linear term L(f), the hypersurface f = 0 is very close to
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.391 · `high`

$$
(f = 0)
$$

- **原始转写:** `(f = 0)`
- **英文上下文:** (f = 0), then f is equivalent to f⩽N for sufficiently
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.391 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(f) =
```

- **原始转写:** `L(f) =`
- **英文上下文:** the hyperplane L(f) = 0. This is the so-called implicit
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.391 · `high`

$$
-z^{3}
$$

- **原始转写:** `-z3`
- **英文上下文:** take x g(x, y, z) = y +
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.391 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= (yy + + x1 + - xx^{2}+ x^{3} + \cdot \cdot \cdot )^{2} -z^{3}.
```

- **原始转写:** `= (yy + + x1 + - xx2+ x3+ · · ·)2-z3.`
- **英文上下文:** -z3 g(x, y, z) = It has singular points not just at 0, but everywhere along the curve y + (x/(1 -x)) = z = 0. On the other
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.391 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
g(x, y, z) =
```

- **原始转写:** `g(x, y, z) =`
- **英文上下文:** x -z3 y + 1 -x
- **转写说明:** expression appears truncated

### F19. equation-or-identity · PDF p.391 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y + (x/(1 -x)) = z =
```

- **原始转写:** `y + (x/(1 -x)) = z =`
- **英文上下文:** along the curve y + (x/(1 -x)) = z = 0. On the other
- **转写说明:** expression appears truncated

### F20. mathematical-expression · PDF p.391 · `high`

$$
f + ϵg
$$

- **原始转写:** `f + ϵg`
- **英文上下文:** functions of the form f + ϵg as perturbations of f.
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.392 · `high`

$$
x^{m} + ϵx^{r}
$$

- **原始转写:** `xm+ ϵxr`
- **英文上下文:** xmcan be perturbed as xm+ ϵxr, which is equivalent
- **转写说明:** clean mathematical typography

### F22. inequality · PDF p.392 · `high`

$$
{x^{r} : r \le m}.
$$

- **原始转写:** `{xr: r ⩽m}.`
- **英文上下文:** possible perturbations of xmis {xr: r ⩽m}.
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.392 · `high`

$$
xy(x^{2}-y^{2})+ϵy^{2}(x^{2}-y^{2})
$$

- **原始转写:** `xy(x2-y2)+ϵy2(x2-y2)`
- **英文上下文:** On the other hand, it is not hard to see that for any given ϵ, there are only twenty-four different values of η and xy(x2-y2)+ηy2(x2-y2) are equivalent. (Indeed, both polynomials describe four lines through the ori-
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.392 · `high`

$$
xy(x^{2}-y^{2})+\eta y^{2}(x^{2}-y^{2})
$$

- **原始转写:** `xy(x2-y2)+ηy2(x2-y2)`
- **英文上下文:** and xy(x2-y2)+ηy2(x2-y2) are equivalent. (Indeed,
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.392 · `high`

$$
y = 0, x = y, x = -y,
$$

- **原始转写:** `y = 0, x = y, x = -y,`
- **英文上下文:** gin. The first one gives the lines y = 0, x = y, x = -y,
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.392 · `high`

$$
x = -ϵy
$$

- **原始转写:** `x = -ϵy`
- **英文上下文:** and x = -ϵy, and the second gives the same lines
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.392 · `high`

$$
xy(x^{2} -y^{2})
$$

- **原始转写:** `xy(x2-y2)`
- **英文上下文:** line.) Thus xy(x2-y2) has a continuous family of
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.392 · `high`

$$
x^{m + 1} + x\frac{2}{2}+ \cdot \cdot \cdot + x^{2}
$$

- **原始转写:** `xm+1+ x22+ · · · + x2`
- **英文上下文:** of the following normal forms: (The corresponding result is still unknown for the finite Am (m ⩾1),
- **转写说明:** clean mathematical typography

### F29. inequality · PDF p.392 · `high`

$$
(m \ge 1),
$$

- **原始转写:** `(m ⩾1),`
- **英文上下文:** 2+ · · · + x2 Am geometries considered earlier.) n
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.392 · `high`

$$
x_{1 2} + x^{m - 1} + x\frac{2}{3}+ \cdot \cdot \cdot + x^{2}
$$

- **原始转写:** `1x2 + xm-1+ x32+ · · · + x2`
- **英文上下文:** geometries considered earlier.) n (m ⩾4), Dm
- **转写说明:** clean mathematical typography

### F31. inequality · PDF p.392 · `high`

$$
(m \ge 4),
$$

- **原始转写:** `(m ⩾4),`
- **英文上下文:** + x2 3+ · · · + x2 Dm n
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.392 · `high`

$$
\frac{1}{1}_{1}+++ x x x\frac{4}{2}_{2}\frac{1}{5}x++\frac{3}{2} x x+\frac{2}{3}\frac{2}{3} x+ \cdot \cdot \cdot ++ \cdot \cdot \cdot +\frac{2}{3}+ \cdot \cdot \cdot + x x_{2}^{2} x^{2}
$$

- **原始转写:** `111+++ x x x22145x++23 x x+3322 x+ · · · ++ · · · +32+ · · · + x x22 x2`
- **英文上下文:** Resolution of singularities (Hironaka). For any variety x3 E8 n.
- **转写说明:** clean mathematical typography

### F33. definition · PDF p.392 · `high`

$$
\pi : Y \to X
$$

- **原始转写:** `π : Y →X`
- **英文上下文:** ally defined surjective map π : Y →X such that π is
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.392 · `high`

$$
x_{i} \in X
$$

- **原始转写:** `xi ∈X`
- **英文上下文:** strong sense: if a sequence of smooth points xi ∈X
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.392 · `high`

$$
z^{2} = x^{2} + y^{2}
$$

- **原始转写:** `z2= x2+ y2`
- **英文上下文:** Consider again the cone z2= x2+ y2. Earlier, we
- **转写说明:** clean mathematical typography

### F36. limit · PDF p.392 · `high`

$$
\pi ^{- 1} (x_{i})
$$

- **原始转写:** `π-1(xi)`
- **英文上下文:** preimages π-1(xi) converges to a limit in Y.)
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.392 · `high`

$$
u^{2} + v^{2} = 1. The map (u, v, w) \mapsto (uw, vw, w)
$$

- **原始转写:** `u2+ v2= 1. The map (u, v, w) ↦(uw, vw, w)`
- **英文上下文:** tion over the real numbers. In the (u, v, w)-space consider the smooth cylinder In order to get an idea of how the classification of algethe cylinder onto the cone (see figure 4). The map is one-
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.392 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u^{2} + v^{2} =
```

- **原始转写:** `u2+ v2=`
- **英文上下文:** the circle u2+ v2= 1 in the (w = 0)-plane.
- **转写说明:** expression appears truncated

### F39. equation-or-identity · PDF p.392 · `high`

$$
(w = 0)
$$

- **原始转写:** `(w = 0)`
- **英文上下文:** the circle u2+ v2= 1 in the (w = 0)-plane.
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.392 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x_{1}, . . . , x_{n}) =
```

- **原始转写:** `f(x1,..., xn) =`
- **英文上下文:** a degree-d polynomial f(x1,..., xn) = 0. The set of
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 定理 · PDF p.390-392 · `high`

**中文导读：** 这是“Singularities and Their Resolutions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is the so-called implicit function theorem.

### T2. 理论陈述 · PDF p.390-392 · `medium`

**中文导读：** 这是“Singularities and Their Resolutions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The (inverse of the) substitution x ↦ x m √ a m + a m + 1 x + · · · then shows that f is equivalent to x m.


## 数学概念清单

- **implicit — implicit** · PDF p.391
- **函数定理 — function theorem** · PDF p.391
- **smooth — smooth** · PDF p.391
- **singular — singular** · PDF p.391
- **临界点 — critical points** · PDF p.391
- **equivalent — equivalent** · PDF p.391
- **Du Val 奇点 — Du Val singularities** · PDF p.392
- **rational double 点 — rational double points** · PDF p.392

## 展开的原书交叉引用

### R1. 李理论 (III.48)

- **对应英文:** Lie Theory
- **图谱节点:** `concept-lie-theory`
- **出现次数:** 1
- **证据 PDF 页:** 392
> 原文在 PDF 第 392 页显式引用“李理论（III.48）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
