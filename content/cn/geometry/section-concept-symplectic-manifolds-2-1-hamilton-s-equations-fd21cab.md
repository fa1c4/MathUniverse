---
id: section-concept-symplectic-manifolds-2-1-hamilton-s-equations-fd21cab
lang: cn
name: 哈密顿方程
name_other: Hamilton’s Equations
name_cn: 哈密顿方程
name_en: Hamilton’s Equations
kind: section
kind_label: 原文章节
branch: geometry
branch_name: 几何
summary: 本节围绕“哈密顿方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“辛流形”以及几何知识体系中的位置。
summary_cn: 本节围绕“哈密顿方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“辛流形”以及几何知识体系中的位置。
summary_en: Within “Symplectic Manifolds,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Hamilton’s Equations.” It is indexed as part of Geometry and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- Liouville’s theo
- momentum
- rem
- 相 plane
- vector 域
- evolution 映射
- area preserving
- 发散自由
- Hamiltonian
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？
section: III.88 §2.1
book_page: 298
book_page_end: 299
pdf_page: 321
pdf_page_end: 322
author: Gabriel P. Paternain
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#38bdf8'
keywords:
- 哈密顿方程
- Hamilton’s Equations
- III.88 §2.1
- 辛流形
- Symplectic Manifolds
- Liouville’s theo
- momentum
- rem
- 相 plane
- vector 域
- evolution 映射
- area preserving
- 发散自由
- Hamiltonian
source_synopsis_en: ''
outline: []
parent: concept-symplectic-manifolds
parent_article: concept-symplectic-manifolds
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 4f48e9b39c297f30fd1daec19d09aa893d0428b01f962c4da12a3d4ace48ea16
source_character_count: 2994
content_path: cn/geometry/section-concept-symplectic-manifolds-2-1-hamilton-s-equations-fd21cab.md
relations:
- target: concept-symplectic-manifolds
  type: belongs_to
  label: 归属
  note: “哈密顿方程”是“辛流形”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“哈密顿方程”显式引用“Differentiation（I.3 §5.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 322
  count: 1
  evidence_en:
  - (6) where ∇ H is the usual gradient [I.3 §5.3] of H and J was defined in (2). From (6), (1), and the antisymmetry
- target: result-ergodic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“哈密顿方程”显式引用“遍历定理（V.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 322
  count: 1
  evidence_en:
  - century and it was a driving force in the development of ergodic theory [V.9], which studies recurrence properties of
    measure-preserving transformations.
math_content_version: 0.5.0
source_catalog_id: section-concept-symplectic-manifolds-2-1-hamilton-s-equations-fd21cab
definition_count: 1
theory_statement_count: 3
formula_count: 27
concept_marker_count: 9
expanded_reference_count: 2
formula_confidence:
  high: 21
  medium: 2
  low: 4
---

# 哈密顿方程

> English: **Hamilton’s Equations**

## 概览

本节围绕“哈密顿方程”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“辛流形”以及几何知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**几何**
- 原书位置：**III.88 §2.1**
- 书中页码：**298**
- PDF 页码：**321**
- 作者：**Gabriel P. Paternain**
- 所属文章：**辛流形** / Symplectic Manifolds

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？
- 几何对象如何分类？

## 直接联系

- **归属** → **辛流形**：“哈密顿方程”是“辛流形”之下的原文章节节点。
- **书内交叉引用** → **微分**：原书在“哈密顿方程”中显式指向“微分”（聚合 1 次）。
- **书内交叉引用** → **遍历定理**：原书在“哈密顿方程”中显式指向“遍历定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Hamilton’s Equations：完整数学理论卡

> English: **Hamilton’s Equations**

## 来源与覆盖

- **原书位置:** III.88 §2.1
- **数学分支:** geometry
- **定义陈述:** 1
- **理论陈述:** 3
- **公式:** 27
- **概念标记:** 9
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. vector 域

- **英文术语:** vector field
- **证据位置:** PDF p.321-322; confidence `medium`

**中文结构化表述：** “vector 域”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If we define the momentum p as p = ml 2 q ˙, then we may transform this second-order differential equation into a first-order system in the phase plane R 2, namely d d t (q, p) = X(q, p), (3) R 2 is given by R 2 where the vector field X : → the formula X(q, p) = (p/ml 2, - mgl sin q).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.321 · `high`

$$
t_{2} + g
$$

- **原始转写:** `t2 + g`
- **英文上下文:** at time t. The equation of motion is d2q lsin q = 0,
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.321 · `high`

$$
l\sin q = 0,
$$

- **原始转写:** `lsin q = 0,`
- **英文上下文:** d2q dt2 + g
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.322 · `high`

$$
p = ml^{2}q
$$

- **原始转写:** `p = ml2q`
- **英文上下文:** the momentum p as p = ml2q˙, then we may trans-
- **转写说明:** clean mathematical typography

### F4. transform · PDF p.322 · `high`

$$
t (q, p) = X(q, p),
$$

- **原始转写:** `t (q, p) = X(q, p),`
- **英文上下文:** properties of measure-preserving transformations. d (3) Symplectic maps or canonical transformations play
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.322 · `high`

$$
X(q, p) = (p/ml^{2}, -mgl \sin q)
$$

- **原始转写:** `X(q, p) = (p/ml2, -mgl sin q)`
- **英文上下文:** → one to replace a complicated system by an equivalent system that is simpler to analyze. to (3) with initial condition (q(0), p(0)). Then for any
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.322 · `high`

$$
(q(0), p(0)) \in \mathbb{R}^{2}
$$

- **原始转写:** `(q(0), p(0)) ∈R2`
- **英文上下文:** → one to replace a complicated system by an equivalent system that is simpler to analyze. to (3) with initial condition (q(0), p(0)). Then for any
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.322 · `medium`

$$
(q(t), p(t))
$$

- **原始转写:** `(q(t), p(t))`
- **英文上下文:** → one to replace a complicated system by an equivalent system that is simpler to analyze. to (3) with initial condition (q(0), p(0)). Then for any
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.322 · `medium`

$$
(q(0), p(0))
$$

- **原始转写:** `(q(0), p(0))`
- **英文上下文:** to (3) with initial condition (q(0), p(0)). Then for any
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.322 · `high`

$$
\mathbb{R}^{2} \to \mathbb{R}^{2}
$$

- **原始转写:** `R2→R2`
- **英文上下文:** 2.2 fixed time t we obtain an evolution map (or flow) φt : What is the difference between a symplectic map and a has the remarkable property of being area preserving.
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.322 · `high`

$$
\phi _{t}(q(0), p(0)) = (q(t), p(t))
$$

- **原始转写:** `φt(q(0), p(0)) = (q(t), p(t))`
- **英文上下文:** 2.2 fixed time t we obtain an evolution map (or flow) φt : What is the difference between a symplectic map and a has the remarkable property of being area preserving.
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.322 · `high`

$$
p (-mgl \sin q) = 0.
$$

- **原始转写:** `p (-mgl sin q) = 0.`
- **英文上下文:** ml2 + d other using a symplectic map. This means that we are dq looking for a symplectic map φ : U →V such that φ
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
ml2 +
```

- **原始转写:** `ml2 +`
- **英文上下文:** d p other using a symplectic map. This means that we are dp (-mgl sin q) = 0.
- **转写说明:** expression appears truncated

### F13. mathematical-expression · PDF p.322 · `high`

$$
\phi : U \to V
$$

- **原始转写:** `φ : U →V`
- **英文上下文:** looking for a symplectic map φ : U →V such that φ
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.322 · `high`

$$
(\mathbb{R}^{2}, \omega _{0}).
$$

- **原始转写:** `(R2, ω0).`
- **英文上下文:** is a homeomorphism onto its image. We know such a In fact, for every time t, φt is a symplectic map on φ must be volume preserving, so we clearly have the restriction that the volume of U should be at most
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
B(R) = {x \in \mathbb{R}^{2 n} : |x| <
```

- **原始转写:** `B(R) = {x ∈R2n: |x| <`
- **英文上下文:** the volume of V, but is this restriction all that matwith finitely many degrees of freedom can be reformulated in a similar fashion, so that the evolution R}, which has radius R and center at the origin, and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F16. mathematical-expression · PDF p.322 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
H :\mathbb{R}^{2 n} \to
```

- **原始转写:** `H : R2n→`
- **英文上下文:** 170 years ago. Given any smooth function H : R2n→
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.322 · `high`

$$
t = \partial H
$$

- **原始转写:** `t= ∂H`
- **英文上下文:** symplectic map dqi, i = 1,..., n,
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.322 · `high`

$$
i = 1,..., n,
$$

- **原始转写:** `i = 1,..., n,`
- **英文上下文:** dt= ∂H, (4) (q, p) ↦(aq1, aq2, q3,..., qn, p1/a, p2/a, p3,..., pn)
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.322 · `high`

$$
(q, p) \mapsto (aq_{1}, aq_{2}, q_{3},..., q_{n}, p_{1}/a, p_{2}/a, p_{3},..., p_{n})
$$

- **原始转写:** `(q, p) ↦(aq1, aq2, q3,..., qn, p1/a, p2/a, p3,..., pn)`
- **英文上下文:** i = 1,..., n, (4) ∂pi will do the trick when a is sufficiently small and pos-
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.322 · `high`

$$
dt = -\partial p\partial H^{i}
$$

- **原始转写:** `dt= -∂p∂Hi`
- **英文上下文:** (4) (q, p) ↦(aq1, aq2, q3,..., qn, p1/a, p2/a, p3,..., pn) dpi,
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.322 · `high`

$$
\partial q_{i} i = 1,..., n,
$$

- **原始转写:** `∂qii = 1,..., n,`
- **英文上下文:** dpi, instead we consider the infinite-volume cylinder will (under some mild growth assumptions on H, which
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.322 · `high`

$$
(\mathbb{R}^{2 n}, \omega _{0})
$$

- **原始转写:** `(R2n, ω0)`
- **英文上下文:** R2n→R2n, which are symplectic maps on (R2n, ω0) for
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.322 · `high`

$$
\mathbb{R}^{2 n} \to \mathbb{R}^{2 n}
$$

- **原始转写:** `R2n→R2n`
- **英文上下文:** R2n→R2n, which are symplectic maps on (R2n, ω0) for
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.322 · `high`

$$
(q, p) \mapsto (aq_{1}, q_{2}/a, q_{3},..., q_{n}, ap_{1}, p_{2}/a, p_{3},..., p_{n}).
$$

- **原始转写:** `(q, p) ↦(aq1, q2/a, q3,..., qn, ap1, p2/a, p3,..., pn).`
- **英文上下文:** We could try with a similar linear map like every time t. To see the connection with the symplectic form ω0, observe that we may rewrite (4) and (5) in the following equivalent form:
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.322 · `high`

$$
t= J\nabla H(x),
$$

- **原始转写:** `t= J∇H(x),`
- **英文上下文:** and for a small it embeds B(R) into Z(r). However, it dx (6) is symplectic only if a = 1, so it will give a symplectic
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega _{0}(\phi ^{′}
```

- **原始转写:** `ω0(φ′`
- **英文上下文:** theorem of Gromov from 1985 asserts that it is not is symplectic for every t (the main trick is to compute t(x)v, φ′ t(x)v′) in t and check
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. mathematical-expression · PDF p.322 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(x)v, \phi _{t}\frac{′}{t}(x)v^{′}) in t
```

- **原始转写:** `t(x)v, φ′t(x)v′) in t`
- **英文上下文:** is symplectic for every t (the main trick is to compute the derivative of ω0(φ′ possible to find such a map. that it equals zero).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.321-322 · `medium`

**中文导读：** 这是“Hamilton’s Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we define the momentum p as p = ml 2 q ˙, then we may transform this second-order differential equation into a first-order system in the phase plane R 2, namely d d t (q, p) = X(q, p), (3) R 2 is given by R 2 where the vector field X : → the formula X(q, p) = (p/ml 2, - mgl sin q).

### T2. 定理 · PDF p.321-322 · `high`

**中文导读：** 这是“Hamilton’s Equations”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The preservation of volume by Hamiltonian systems (a result known as Liouville’s theorem) attracted considerable attention in the nineteenth century and it was a driving force in the development of ergodic theory [V.9], which studies recurrence properties of measure-preserving transformations.

### T3. 定理 · PDF p.321-322 · `high`

**中文导读：** 这是“Hamilton’s Equations”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 2.2 Gromov’s Nonsqueezing Theorem


## 数学概念清单

- **Liouville’s theo — Liouville’s theo-** · PDF p.322
- **momentum — momentum** · PDF p.322
- **rem — rem** · PDF p.322
- **相 plane — phase plane** · PDF p.322
- **vector 域 — vector field** · PDF p.322
- **evolution 映射 — evolution map** · PDF p.322
- **area preserving — area preserving** · PDF p.322
- **发散自由 — divergence free** · PDF p.322
- **Hamiltonian — Hamiltonian** · PDF p.322

## 展开的原书交叉引用

### R1. Differentiation (I.3 §5.3)

- **对应英文:** Differentiation
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **出现次数:** 1
- **证据 PDF 页:** 322
> 原文在 PDF 第 322 页显式引用“Differentiation（I.3 §5.3）”。

### R2. 遍历定理 (V.9)

- **对应英文:** Ergodic Theorems
- **图谱节点:** `result-ergodic`
- **出现次数:** 1
- **证据 PDF 页:** 322
> 原文在 PDF 第 322 页显式引用“遍历定理（V.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
