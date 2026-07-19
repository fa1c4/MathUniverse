---
id: concept-variational-methods
lang: cn
name: 变分方法
name_other: Variational Methods
name_cn: 变分方法
name_en: Variational Methods
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 通过极小化或驻值条件研究函数、曲线、曲面及微分方程解。
summary_cn: 通过极小化或驻值条件研究函数、曲线、曲面及微分方程解。
summary_en: Variational Methods is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Lawrence C. Evans
- variations的calculus
- functional
- Euler-Lagrange 方程
- motion的Newton’s second law
- 曲率
- Lagrangian
- 系统
- Christoffel symbols
- geodesics
- length
- minimizing 曲线是 geodesics
- partial
- minimal surface
- 方程
- 含义曲率
- minimal surface 具有
- zero 含义曲率 everywhere
- variational
- non
- 线性 Poisson 方程
- first
- variation
- second variation
- tangent plane
- rank的vector bundle
- 局部 triviality
- trivial bundle
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.94
book_page: 310
book_page_end: 313
pdf_page: 333
pdf_page_end: 336
author: Lawrence C. Evans
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 变分方法
- Variational Methods
- III.94
- 分析
- Analysis
- Lawrence C. Evans
- variations的calculus
- functional
- Euler-Lagrange 方程
- motion的Newton’s second law
- 曲率
- Lagrangian
- 系统
- Christoffel symbols
- geodesics
- length
- minimizing 曲线是 geodesics
- partial
- minimal surface
- 方程
- 含义曲率
- minimal surface 具有
- zero 含义曲率 everywhere
- variational
- non
- 线性 Poisson 方程
- first
- variation
- second variation
- tangent plane
- rank的vector bundle
- 局部 triviality
- trivial bundle
source_synopsis_en: Variational Methods is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: Critical Points
  title_cn: 临界点
  pdf_page: 333
  book_page: 310
- number: '2'
  title_en: One-Dimensional Problems
  title_cn: 一维问题
  pdf_page: 333
  book_page: 310
- number: '2.1'
  title_en: Shortest Distance
  title_cn: 最短距离
  pdf_page: 333
  book_page: 310
- number: '2.2'
  title_en: 'Generalization: The Euler-Lagrange Equations'
  title_cn: 推广：欧拉–拉格朗日方程
  pdf_page: 334
  book_page: 311
- number: '2.3'
  title_en: Systems
  title_cn: 系统
  pdf_page: 334
  book_page: 311
- number: '3'
  title_en: Higher-Dimensional Problems
  title_cn: 高维问题
  pdf_page: 335
  book_page: 312
- number: '3.1'
  title_en: Least Area
  title_cn: 最小面积
  pdf_page: 335
  book_page: 312
- number: '3.2'
  title_en: 'Generalization: The Euler-Lagrange Equations'
  title_cn: 推广：欧拉–拉格朗日方程
  pdf_page: 335
  book_page: 312
- number: '4'
  title_en: Further Issues in the Calculus of Variations
  title_cn: 变分法中的进一步问题
  pdf_page: 335
  book_page: 312
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 8c66d96ffbcb787d3d5f267473acdde30ad88b7ec9cb3c2ac7301076b71e5aa5
source_character_count: null
content_path: cn/analysis/concept-variational-methods.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 变分方法在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变分方法”显式引用“偏微分方程（I.3 §5.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 335
  count: 1
  evidence_en:
  - k = 1 u x k x k is the laplacian [I.3 §5.4] of u . We have shown that this important PDE is variational. This is a valuable
    insight, since
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“变分方法”显式引用“Riemannian Metrics（I.3 §6.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 334
  count: 1
  evidence_en:
  - so that F[ u ] is the length of the curve u in the riemannian metric [I.3 §6.10] determined by the g ij . When u 0 is
    a curve of constant unit speed, the Euler-Lagrange
math_content_version: 0.5.0
source_catalog_id: concept-variational-methods
definition_count: 5
theory_statement_count: 6
formula_count: 69
concept_marker_count: 28
expanded_reference_count: 2
formula_confidence:
  high: 41
  low: 24
  medium: 4
---

# 变分方法

> English: **Variational Methods**

## 概览

通过极小化或驻值条件研究函数、曲线、曲面及微分方程解。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.94**
- 书中页码：**310**
- PDF 页码：**333**
- 作者：**Lawrence C. Evans**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 原文章节结构

- **1 临界点** （PDF p.333）
- **2 一维问题** （PDF p.333）
- **2.1 最短距离** （PDF p.333）
- **2.2 推广：欧拉–拉格朗日方程** （PDF p.334）
- **2.3 系统** （PDF p.334）
- **3 高维问题** （PDF p.335）
- **3.1 最小面积** （PDF p.335）
- **3.2 推广：欧拉–拉格朗日方程** （PDF p.335）
- **4 变分法中的进一步问题** （PDF p.335）

## 直接联系

- **归属** → **分析**：变分方法在本图中主要归入分析。
- **书内交叉引用** → **偏微分方程**：原书在“变分方法”中显式指向“偏微分方程”（聚合 1 次）。
- **书内交叉引用** → **黎曼度量**：原书在“变分方法”中显式指向“黎曼度量”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 变分方法：完整数学理论卡

> English: **Variational Methods**

## 来源与覆盖

- **原书位置:** III.94
- **数学分支:** analysis
- **定义陈述:** 5
- **理论陈述:** 6
- **公式:** 69
- **概念标记:** 28
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Euler-Lagrange 方程

- **英文术语:** Euler-Lagrange equation
- **证据位置:** PDF p.333-336; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Euler-Lagrange 方程”；严格条件见英文陈述。

**原文严谨表述：**

> This nonlinear ordinary differential equation for the function u 0 is called the Euler-Lagrange equation.

### D2. geodesics

- **英文术语:** geodesics
- **证据位置:** PDF p.333-336; confidence `medium`

**中文结构化表述：** “geodesics”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Solutions of this system of ordinary differential equations are called geodesics.

### D3. 含义曲率

- **英文术语:** mean curvature
- **证据位置:** PDF p.333-336; confidence `medium`

**中文结构化表述：** “含义曲率”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The left-hand side turns out to be a formula for (twice) the mean curvature of the graph of u 0.

### D4. zero 含义曲率 everywhere

- **英文术语:** zero mean curvature everywhere
- **证据位置:** PDF p.333-336; confidence `medium`

**中文结构化表述：** “zero 含义曲率 everywhere”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Consequently, we have shown that a minimal surface has zero mean curvature everywhere.

### D5. variational

- **英文术语:** variational
- **证据位置:** PDF p.333-336; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“variational”： it has this form。

**原文严谨表述：**

> A given PDE is called variational if it has this form.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.333 · `high`

$$
(df/dt)(t_{0}) = 0.
$$

- **原始转写:** `(df/dt)(t0) = 0.`
- **英文上下文:** III. Mathematical Concepts has a local minimum (or maximum) at a point t0, then The calculus of variations vastly extends this insight. The basic object to be considered is a functional F,
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.333 · `high`

$$
F(u_{0}) \le F(u)
$$

- **原始转写:** `F(u0) ⩽F(u)`
- **英文上下文:** If u0 is a minimizer of F (that is, F(u0) ⩽F(u) for
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.333 · `high`

$$
I = [a, b]
$$

- **原始转写:** `I = [a, b]`
- **英文上下文:** on some interval I = [a, b], such that u(a) = P and
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.333 · `high`

$$
u(a) = P
$$

- **原始转写:** `u(a) = P`
- **英文上下文:** on some interval I = [a, b], such that u(a) = P and
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.333 · `high`

$$
u(b) = Q
$$

- **原始转写:** `u(b) = Q`
- **英文上下文:** u(b) = Q. The length of this curve is
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.333 · `high`

$$
F[u] = (1 + (u^{\\text{prime}})^{2})^{1 / 2} dx,
$$

- **原始转写:** `F[u] =(1 + (u′)2)1/2dx,`
- **英文上下文:** on some interval I = [a, b], such that u(a) = P and u(b) = Q. The length of this curve is I where u = u(x) and a prime denotes differentiation
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.333 · `high`

$$
u = u(x)
$$

- **原始转写:** `u = u(x)`
- **英文上下文:** where u = u(x) and a prime denotes differentiation
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.333 · `high`

$$
u_{0} + tw
$$

- **原始转写:** `u0 + tw`
- **英文上下文:** F[u0 + tw]. Since the graph of the function u0 + tw
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.333 · `high`

$$
F[u_{0} + tw]
$$

- **原始转写:** `F[u0 + tw]`
- **英文上下文:** F[u0 + tw]. Since the graph of the function u0 + tw
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.333 · `high`

$$
f = f(t)
$$

- **原始转写:** `f = f(t)`
- **英文上下文:** year calculus, where we learn that if f = f(t) is a
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t)(0) =
```

- **原始转写:** `t)(0) =`
- **英文上下文:** at t = 0. Therefore, (df/dt)(0) = 0. But we can explic-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t)(0)
```

- **原始转写:** `t)(0)`
- **英文上下文:** itly compute (df /dt)(0) by differentiating under the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-(L_{v}(u\frac{′}{0}, u_{0}, x))^{′} + L_{z}(u^{′}
```

- **原始转写:** `-(Lv(u′0, u0, x))′ + Lz(u′`
- **英文上下文:** that can be computed in terms of the gij. Solutions 0, u0, x). This expression 0, u0, x) = 0 (4)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, u_{0 0}, x) = 0
```

- **原始转写:** `0, u0, x) = 0`
- **英文上下文:** 0, u0, x))′ + Lz(u′ -(Lv(u′ (4) 2mv2 -W(z), which
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 + (u\frac{′}{0})^{2})^{1 / 2} dx = -
```

- **原始转写:** `(1 + (u′0)2)1/2 dx = -`
- **英文上下文:** 0w′ everywhere on the interval I. This nonlinear ordinary (1 + (u′ 0)2)1/2
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.334 · `high`

$$
(1 + (u\frac{\\text{prime} }{0})^{2})^{1 / 2}
$$

- **原始转写:** `(1 + (u′0)2)1/2`
- **英文上下文:** w dx. (1 + (u′ I
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{0}2)3/2 = 0
```

- **原始转写:** `0)2)3/2 = 0`
- **英文上下文:** u′′ differential equation, which often contains important (2) =
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. mathematical-expression · PDF p.334 · `high`

$$
)_{0}^{2})^{1 / 2} (1 + (u^{\\text{prime}}
$$

- **原始转写:** `0)2)1/2(1 + (u′`
- **英文上下文:** = (1 + (u′ geometrical or physical information. For example, take L(v, z, x) =1
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 + (u^{′}
```

- **原始转写:** `(1 + (u′`
- **英文上下文:** (2) = (1 + (u′ 0)2)1/2
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.334 · `high`

$$
mv_{2}^{2} -W(z)
$$

- **原始转写:** `2mv2 -W(z)`
- **英文上下文:** 0, u0, x) = 0 (4) mu′′ 0= -W ′(u0),
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.334 · `high`

$$
L(v, z, x) =^{1}
$$

- **原始转写:** `L(v, z, x) =1`
- **英文上下文:** 0)2)1/2 geometrical or physical information. everywhere on the interval I. we interpret as the difference between the kinetic
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.334 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -_{0}W ′(u_{0}),
```

- **原始转写:** `0= -W ′(u0),`
- **英文上下文:** 2mv2 -W(z), which mu′′ Systems L(u′, u, x) dx,
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.334 · `high`

$$
(1 + (u^{\\text{prime}})^{2})^{3 / 2},
$$

- **原始转写:** `(1 + (u′)2)3/2,`
- **英文上下文:** u′′ this fundamental law of physics. κ = 2.3
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.334 · `high`

$$
F[u] = L(u^{\\text{prime}}, u, x) dx,
$$

- **原始转写:** `F[u] =L(u′, u, x) dx,`
- **英文上下文:** 0= -W ′(u0), Systems (5) I
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-(L_{v k} (u\frac{′}{0}, u_{0}, x))^{′} + L_{z k} (u^{′}
```

- **原始转写:** `-(Lvk(u0′, u0, x))′ + Lzk(u′`
- **英文上下文:** (5) I 0, u0, x) = 0, (6)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,_{0} u_{0}, x) = 0,
```

- **原始转写:** `0, u0, x) = 0,`
- **英文上下文:** 0, u0, x))′ + Lzk(u′ -(Lvk(u′ (6) 0, u0, x). These equations form
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. equation-or-identity · PDF p.334 · `high`

$$
F[u] = L(u^{\\text{prime}}, u, x) dx,
$$

- **原始转写:** `F[u] =L(u′, u, x) dx,`
- **英文上下文:** those discussed above. We obtain the equations tional (1) by a more general functional of the form (3) one for each k. Here Lvk and Lzk represent the partial
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.334 · `high`

$$
L = L(v, z, x)
$$

- **原始转写:** `L = L(v, z, x)`
- **英文上下文:** where L = L(v, z, x) is a given function, sometimes
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(u^{′}
```

- **原始转写:** `(u′`
- **英文上下文:** derivatives of L with respect to the kth variables of u′ where L = L(v, z, x) is a given function, sometimes called the Lagrangian. Then F[u] can be interpreted as a system of coupled ordinary differential equations for
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F30. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,_{0} u_{0}, x)
```

- **原始转写:** `0, u0, x)`
- **英文上下文:** 0, u0, x) = 0, (6) 0,..., um 0).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F31. definition · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
u_{0} = (u^{1}
```

- **原始转写:** `u0 = (u1`
- **英文上下文:** a system of coupled ordinary differential equations for the “energy” (or “action”) of a given function u defined on the interval I. For a geometric example, put
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F32. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
g_{ij} (z)v^{i}v^{j})^{1 / 2} ,
```

- **原始转写:** `gij(z)vivj)1/2,`
- **英文上下文:** m \sum L(v, z, x) = (i,j=1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F33. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(v, z, x) = (_{i,j = 1}
```

- **原始转写:** `L(v, z, x) = (i,j=1`
- **英文上下文:** \sum gij(z)vivj)1/2, m
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F34. mathematical-expression · PDF p.334 · `medium`

$$
F[u]
$$

- **原始转写:** `F[u]`
- **英文上下文:** so that F[u] is the length of the curve u in the rieman-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F35. definition · PDF p.334 · `high`

$$
F[u_{0} + tw]
$$

- **原始转写:** `F[u0 + tw]`
- **英文上下文:** nian metric [I.3 §6.10] determined by the gij. When u0 define f (t) = is a curve of constant unit speed, the Euler-Lagrange
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.334 · `medium`

$$
f (t)
$$

- **原始转写:** `f (t)`
- **英文上下文:** first example. We select a smooth function w as above, nian metric [I.3 §6.10] determined by the gij. When u0 F[u0 + tw], observe that f has a =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F37. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t)(0) =
```

- **原始转写:** `t)(0) =`
- **英文上下文:** (df /dt)(0) = 0. As in the previous calculation, we then
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{0}^{′}(u\frac{j}{0})^{′} = 0
```

- **原始转写:** `0)′(uj0)′ = 0`
- **英文上下文:** \sum 0)′′ + (uk Γk
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{0}^{′′} +
```

- **原始转写:** `0)′′ +`
- **英文上下文:** m \sum 0)′ = 0 0)′(uj
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F40. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(u^{k}
```

- **原始转写:** `(uk`
- **英文上下文:** 0)′ = 0 0)′(uj Γk ij(ui
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F41. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(u_{ij}^{i}
```

- **原始转写:** `ij(ui`
- **英文上下文:** (uk Γk (k = 1,..., m) i,j=1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F42. equation-or-identity · PDF p.334 · `high`

$$
(k = 1,..., m)
$$

- **原始转写:** `(k = 1,..., m)`
- **英文上下文:** Γk ij(ui i,j=1 ij, called Christoffel symbols,
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.334 · `high`

$$
(-(L_{v})^{\\text{prime}}+ L_{z})w dx.
$$

- **原始转写:** `(-(Lv)′+ Lz)w dx.`
- **英文上下文:** df Lvw′+ Lzw dx = dt (0) = I
- **转写说明:** clean mathematical typography

### F44. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L_{v}w^{′}+ L_{z}w dx =
```

- **原始转写:** `Lvw′+ Lzw dx =`
- **英文上下文:** explicitly compute this derivative: df (-(Lv)′+ Lz)w dx. dt (0) =
- **转写说明:** expression appears truncated

### F45. equation-or-identity · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
t (0) =
```

- **原始转写:** `t (0) =`
- **英文上下文:** Lvw′+ Lzw dx = (-(Lv)′+ Lz)w dx. I
- **转写说明:** expression appears truncated

### F46. equation-or-identity · PDF p.334 · `high`

$$
i,j=1
$$

- **原始转写:** `i,j=1`
- **英文上下文:** ij(ui (k = 1,..., m) ij, called Christoffel symbols,
- **转写说明:** clean mathematical typography

### F47. mathematical-expression · PDF p.334 · `medium`

$$
\partial L/\partial z
$$

- **原始转写:** `∂L/∂z`
- **英文上下文:** for certain expressions Γk Here, Lv and Lz stand for the partial derivatives ∂L/∂v that can be computed in terms of the gij. Solutions 0, u0, x). This expression
- **转写说明:** fragment, residual prose, or long multi-line expression

### F48. mathematical-expression · PDF p.334 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, u_{0 0}, x)
```

- **原始转写:** `0, u0, x)`
- **英文上下文:** and ∂L/∂z, evaluated at (u′ that can be computed in terms of the gij. Solutions 0, u0, x))′ + Lz(u′ -(Lv(u′
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F49. mathematical-expression · PDF p.335 · `high`

$$
m_{2}|v|^{2} -W(z),
$$

- **原始转写:** `2m|v|2 -W(z),`
- **英文上下文:** called geodesics. Thus, we have deduced that lengthminimizing curves are geodesics. A physical example is L(v, z, x) =1 for which the Euler-Lagrange equation is
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.335 · `high`

$$
L(v, z, x) =^{1}
$$

- **原始转写:** `L(v, z, x) =1`
- **英文上下文:** minimizing curves are geodesics. 2m|v|2 -W(z), for which the Euler-Lagrange equation is mu′′
- **转写说明:** clean mathematical typography

### F51. equation-or-identity · PDF p.335 · `high`

$$
F[u] = L(\nabla u, u, x) dx,
$$

- **原始转写:** `F[u] =L(∇u, u, x) dx,`
- **英文上下文:** itable, to replace the area functional (7) by the general expression (9) U
- **转写说明:** clean mathematical typography

### F52. equation-or-identity · PDF p.335 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -\nabla _{0}W(u_{0}).
```

- **原始转写:** `0= -∇W(u0).`
- **英文上下文:** for which the Euler-Lagrange equation is mu′′ This is Newton’s second law of motion for a particle in Rmmoving under the influence of the potential
- **转写说明:** clean mathematical typography

### F53. equation-or-identity · PDF p.335 · `high`

$$
-div(\nabla _{v}L(\nabla u_{0}, u_{0}, x)) + L_{z}(\nabla u_{0}, u_{0}, x) = 0.
$$

- **原始转写:** `-div(∇vL(∇u0, u0, x)) + Lz(∇u0, u0, x) = 0.`
- **英文上下文:** ing that u0 is a minimizer, subject to given boundary conditions, we deduce the Euler-Lagrange equation (10) This is a nonlinear PDE that a minimizer must satisfy.
- **转写说明:** clean mathematical typography

### F54. definition · PDF p.335 · `high`

$$
|_{2}v|^{2} + G(z),
$$

- **原始转写:** `2|v|2 + G(z),`
- **英文上下文:** This is a nonlinear PDE that a minimizer must satisfy. A given PDE is called variational if it has this form. If, for example, we take L(v, z, x) = the corresponding Euler-Lagrange equation is the non-
- **转写说明:** clean mathematical typography

### F55. definition · PDF p.335 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(v, z, x) =
```

- **原始转写:** `L(v, z, x) =`
- **英文上下文:** A given PDE is called variational if it has this form. 2|v|2 + G(z), the corresponding Euler-Lagrange equation is the nonlinear Poisson equation
- **转写说明:** expression appears truncated

### F56. equation-or-identity · PDF p.335 · `high`

$$
\text{where} g = G^{\\text{prime}} \text{and} \Delta \Delta uu = = g(u),
$$

- **原始转写:** `where g = G′and ΔΔuu = = g(u),`
- **英文上下文:** the corresponding Euler-Lagrange equation is the nonlinear Poisson equation k=1uxkxkis the laplacian [I.3 §5.4] of u. We have shown that this impor-
- **转写说明:** clean mathematical typography

### F57. equation-or-identity · PDF p.335 · `high`

$$
u_{k = 1 x k x k}
$$

- **原始转写:** `k=1uxkxk`
- **英文上下文:** n where g = G′and Δu = cian [I.3 §5.4] of u. We have shown that this important PDE is variational. This is a valuable insight, since
- **转写说明:** clean mathematical typography

### F58. equation-or-identity · PDF p.335 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F[u] =
```

- **原始转写:** `F[u] =`
- **英文上下文:** ers (or other critical points) of the functional F[u] =
- **转写说明:** expression appears truncated

### F59. mathematical-expression · PDF p.335 · `high`

$$
|\nabla _{2}u|^{2} + G(u) dx.
$$

- **原始转写:** `2|∇u|2 + G(u) dx.`
- **英文上下文:** we can then find solutions by constructing minimizers (or other critical points) of the functional F[u] = U Further Issues in the Calculus of Variations
- **转写说明:** clean mathematical typography

### F60. equation-or-identity · PDF p.335 · `high`

$$
F[u] = (1 + |\nabla u|^{2})^{1 / 2} dx.
$$

- **原始转写:** `F[u] =(1 + |∇u|2)1/2dx.`
- **英文上下文:** dimensional curved surface with a boundary equal to the graph of g. The area of this surface is U Let us assume that a particular function u0 minimizes
- **转写说明:** clean mathematical typography

### F61. equation-or-identity · PDF p.335 · `high`

$$
f(t) = F[u_{0} + tw],
$$

- **原始转写:** `f(t) = F[u0 + tw],`
- **英文上下文:** Yet again we proceed by writing f(t) = F[u0 + tw],
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.335 · `high`

$$
(1 + |\nabla \nabla uu\frac{0}{0}|^{2})^{1 / 2}
$$

- **原始转写:** `(1 + |∇∇uu00|2)1/2`
- **英文上下文:** differentiating with respect to t, and so on. After some calculation we eventually discover that within the region U, where “div” denotes the divergence operator. This nonlinear PDE is the minimal surface
- **转写说明:** clean mathematical typography

### F63. equation-or-identity · PDF p.335 · `high`

$$
f = f (t)
$$

- **原始转写:** `f = f (t)`
- **英文上下文:** Many issues remain. For example, if f = f (t) has a
- **转写说明:** clean mathematical typography

### F64. inequality · PDF p.335 · `medium`

$$
(df/dt)(t_{0}) = 0, but also that (d^{2}f/dt^{2})(t_{0}) \ge 0.
$$

- **原始转写:** `(df/dt)(t0) = 0, but also that (d2f/dt2)(t0) ⩾0.`
- **英文上下文:** Many issues remain. For example, if f = f (t) has a local minimum at a point t0, then we know not only The attentive reader will correctly guess that a generalization of this observation, called computing the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F65. mathematical-expression · PDF p.336 · `high`

$$
p^{- 1} (x)
$$

- **原始转写:** `p-1(x)`
- **英文上下文:** ous map p : E →X, such that the inverse image p-1(x)
- **转写说明:** clean mathematical typography

### F66. mathematical-expression · PDF p.336 · `high`

$$
p : E \to X
$$

- **原始转写:** `p : E →X`
- **英文上下文:** ous map p : E →X, such that the inverse image p-1(x)
- **转写说明:** clean mathematical typography

### F67. definition · PDF p.336 · `high`

$$
\mathbb{R}^{n} \times U
$$

- **原始转写:** `Rn×U`
- **英文上下文:** of U is homeomorphic to Rn×U (this property is called
- **转写说明:** clean mathematical typography

### F68. definition · PDF p.336 · `high`

$$
\mathbb{R}^{n} \times X
$$

- **原始转写:** `Rn×X`
- **英文上下文:** local triviality). The most obvious vector bundle of rank end our discussion here, in the hope that our excessive demands upon the reader’s attention have been this is called the trivial bundle. However, the interest-
- **转写说明:** clean mathematical typography

### F69. definition · PDF p.336 · `high`

$$
p(v, x) = x;
$$

- **原始转写:** `p(v, x) = x;`
- **英文上下文:** local triviality). The most obvious vector bundle of rank end our discussion here, in the hope that our excessive demands upon the reader’s attention have been this is called the trivial bundle. However, the interest-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.333-336 · `medium`

**中文导读：** 这是“变分方法”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (1 + (u ′ (1 + (u ′ 0) 2) 1 / 2 I I This identity holds for all functions w with the properties specified above, and consequently ′ u ′ u ′′ 0) 2) 3 / 2 = 0 (2) = (1 + (u ′ (1 + (u ′ 0) 2) 1 / 2 everywhere on the interval I.

### T2. 理论陈述 · PDF p.333-336 · `high`

**中文导读：** 这是“变分方法”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Euler-Lagrange equation (4) is then mu ′′ 0 = - W ′ (u 0), which is Newton’s second law of motion.

### T3. 理论陈述 · PDF p.333-336 · `high`

**中文导读：** 这是“变分方法”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The calculus of variations provides us with an elegant derivation of this fundamental law of physics.

### T4. 理论陈述 · PDF p.333-336 · `high`

**中文导读：** 这是“变分方法”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is Newton’s second law of motion for a particle in R m moving under the influence of the potential energy W.

### T5. 公式性陈述 · PDF p.333-336 · `medium`

**中文导读：** 这是“变分方法”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The left-hand side turns out to be a formula for (twice) the mean curvature of the graph of u 0.

### T6. 理论陈述 · PDF p.333-336 · `medium`

**中文导读：** 这是“变分方法”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Many of the objects that mathematicians consider most important have an underlying variational principle of some kind.


## 数学概念清单

- **Lawrence C. Evans — Lawrence C. Evans** · PDF p.333
- **variations的calculus — calculus of variations** · PDF p.333
- **functional — functional** · PDF p.333
- **Euler-Lagrange 方程 — Euler-Lagrange equation** · PDF p.334
- **motion的Newton’s second law — Newton’s second law of motion** · PDF p.334
- **曲率 — curvature** · PDF p.334
- **Lagrangian — Lagrangian** · PDF p.334
- **系统 — system** · PDF p.334
- **Christoffel symbols — Christoffel symbols** · PDF p.334
- **geodesics — geodesics** · PDF p.335
- **length — length-** · PDF p.335
- **minimizing 曲线是 geodesics — minimizing curves are geodesics** · PDF p.335
- **partial — partial** · PDF p.335
- **minimal surface — minimal surface** · PDF p.335
- **方程 — equation** · PDF p.335
- **含义曲率 — mean curvature** · PDF p.335
- **minimal surface 具有 — a minimal surface has** · PDF p.335
- **zero 含义曲率 everywhere — zero mean curvature everywhere** · PDF p.335
- **variational — variational** · PDF p.335
- **non — non-** · PDF p.335
- **线性 Poisson 方程 — linear Poisson equation** · PDF p.335
- **first — first** · PDF p.335
- **variation — variation** · PDF p.335
- **second variation — second variation** · PDF p.335
- **tangent plane — tangent plane** · PDF p.336
- **rank的vector bundle — vector bundle of rank** · PDF p.336
- **局部 triviality — local triviality** · PDF p.336
- **trivial bundle — trivial bundle** · PDF p.336

## 展开的原书交叉引用

### R1. 偏微分方程 (I.3 §5.4)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **出现次数:** 1
- **证据 PDF 页:** 335
> 原文在 PDF 第 335 页显式引用“偏微分方程（I.3 §5.4）”。

### R2. Riemannian Metrics (I.3 §6.10)

- **对应英文:** Riemannian Metrics
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **出现次数:** 1
- **证据 PDF 页:** 334
> 原文在 PDF 第 334 页显式引用“Riemannian Metrics（I.3 §6.10）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
