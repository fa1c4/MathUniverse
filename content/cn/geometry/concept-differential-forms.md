---
id: concept-differential-forms
lang: cn
name: 微分形式与积分
name_other: Differential Forms and Integration
name_cn: 微分形式与积分
name_en: Differential Forms and Integration
kind: concept
kind_label: 数学概念
branch: geometry
branch_name: 几何
summary: 把可积分的线性/多线性数据放在流形上，并由斯托克斯定理统一多种积分定理。
summary_cn: 把可积分的线性/多线性数据放在流形上，并由斯托克斯定理统一多种积分定理。
summary_en: Differential Forms and Integration is presented as a central concept associated with Geometry. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Terence Tao
- de Rham 上同调
- 三
- indefinite integral
- antiderivative
- unsigned definite inte
- gral
- signed definite inte
- 非
- closed
- orientation
- 二
- oriented rectifiable 曲线
- parametrized
- vector
- tangent vector
- lin
- ear 变换
- 线性 func
- tional
- cotangent vector
- form
- 精确
- 二元
- simply connected
- Poincaré lemma
- concatenation
- flux
- section
- cotangent
key_ideas: []
questions:
- 空间局部与整体怎样连接？
- 曲率如何控制形状？
section: III.16
book_page: 175
book_page_end: 180
pdf_page: 198
pdf_page_end: 203
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#38bdf8'
keywords:
- 微分形式与积分
- Differential Forms and Integration
- III.16
- 几何
- Geometry
- Terence Tao
- de Rham 上同调
- 三
- indefinite integral
- antiderivative
- unsigned definite inte
- gral
- signed definite inte
- 非
- closed
- orientation
- 二
- oriented rectifiable 曲线
- parametrized
- vector
- tangent vector
- lin
- ear 变换
- 线性 func
- tional
- cotangent vector
- form
- 精确
- 二元
- simply connected
- Poincaré lemma
- concatenation
- flux
- section
- cotangent
- bundle
- con
- 形式化 sums 或 differences
- tractible
- 维数
- base 点
- bilinear
- antisymmetric
- 微分形式
- distributive
- derivation
- wedge product
- net
- Stokes’s 定理
- adjoint
- also
- right
- hand rule
- Hodge 对偶性
- gradient
- curl
- 发散
- pushes forward
- deriva
- tive
- pull
- back
- pullback
- change-of-variables 公式
source_synopsis_en: Differential Forms and Integration is presented as a central concept associated with Geometry. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: e24dd8e0db4644b0a7dec87122825c30197ba8dfb4951b82c669d78a2db2aa54
source_character_count: null
content_path: cn/geometry/concept-differential-forms.md
relations:
- target: branch-geometry
  type: belongs_to
  label: 归属
  note: 微分形式与积分在本图中主要归入几何。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-manifolds
  type: defined_on
  label: 定义在
  note: 微分形式在光滑流形上定义并可积分。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: field-differential-topology
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分形式与积分”显式引用“微分拓扑（IV.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 203
  count: 1
  evidence_en:
  - in the modern study of manifolds, and especially in differential topology [IV.7]. III.17
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分形式与积分”显式引用“Differentiation（I.3 §5.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 200
  count: 1
  evidence_en:
  - to R , then its derivative at a point x is a linear map from R n to R (see [I.3 §5.3]). If f is continuously differentiable,
    then this linear map depends continuously on
- target: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分形式与积分”显式引用“Homology Groups and the Cohomology Ring（IV.6 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 198
  count: 1
  evidence_en:
  - one of the most important examples of cohomology [IV.6 §4], namely de Rham cohomology , which (roughly speaking) measures
    the extent to which the fundamen-
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分形式与积分”显式引用“Integration（I.3 §5.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 198
  count: 1
  evidence_en:
  - b [I.3 §5.5] relates the signed definite integral a f(x) d x
- target: concept-measures
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分形式与积分”显式引用“测度（III.55）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 198
  count: 1
  evidence_en:
  - unsigned definite integral generalizes to the lebesgue integral [III.55], or more generally to integration on a measure
    space . Finally, the signed definite integral gen-
- target: section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“微分形式与积分”显式引用“Vector Bundles and Characteristic Classes（IV.6 §5）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 198
  count: 2
  evidence_en:
  - to a differential equation , or to an integral of a connection, vector field [IV.6 §5], or bundle [IV.6 §5]. The unsigned
    definite integral generalizes to the lebesgue
math_content_version: 0.5.0
source_catalog_id: concept-differential-forms
definition_count: 5
theory_statement_count: 14
formula_count: 117
concept_marker_count: 59
expanded_reference_count: 6
formula_confidence:
  high: 94
  low: 13
  medium: 10
---

# 微分形式与积分

> English: **Differential Forms and Integration**

## 概览

把可积分的线性/多线性数据放在流形上，并由斯托克斯定理统一多种积分定理。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**几何**
- 原书位置：**III.16**
- 书中页码：**175**
- PDF 页码：**198**
- 作者：**Terence Tao**

## 核心问题

- 空间局部与整体怎样连接？
- 曲率如何控制形状？

## 直接联系

- **归属** → **几何**：微分形式与积分在本图中主要归入几何。
- **定义在** → **流形**：微分形式在光滑流形上定义并可积分。
- **书内交叉引用** → **微分拓扑**：原书在“微分形式与积分”中显式指向“微分拓扑”（聚合 1 次）。
- **书内交叉引用** → **微分**：原书在“微分形式与积分”中显式指向“微分”（聚合 1 次）。
- **书内交叉引用** → **同调群与上同调环**：原书在“微分形式与积分”中显式指向“同调群与上同调环”（聚合 1 次）。
- **书内交叉引用** → **积分**：原书在“微分形式与积分”中显式指向“积分”（聚合 1 次）。
- **书内交叉引用** → **测度**：原书在“微分形式与积分”中显式指向“测度”（聚合 1 次）。
- **书内交叉引用** → **向量丛与特征类**：原书在“微分形式与积分”中显式指向“向量丛与特征类”（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 微分形式与积分：完整数学理论卡

> English: **Differential Forms and Integration**

## 来源与覆盖

- **原书位置:** III.16
- **数学分支:** geometry
- **定义陈述:** 5
- **理论陈述:** 14
- **公式:** 117
- **概念标记:** 59
- **显式引用:** 6

## 严谨定义与定义性陈述

### D1. cotangent vector

- **英文术语:** cotangent vector
- **证据位置:** PDF p.198-203; confidence `high`

**中文结构化表述：** 原文将该对象命名为“cotangent vector”；严格条件见英文陈述。

**原文严谨表述：**

> The existence of this limit uses the continuity of ω.) The object ω, which continuously assigns 2 a cotangent vector to each point in R n, is called a 1 -form, and (7) leads to a recipe for integrating any 1-form ω on a path γ.

### D2. closed

- **英文术语:** closed
- **证据位置:** PDF p.198-203; confidence `high`

**中文结构化表述：** 原文将该对象命名为“closed”；严格条件见英文陈述。

**原文严谨表述：**

> A 1-form whose integral against every sufficiently small 4 closed curve vanishes is called closed, while a 1-form that can be written as d f for some continuously differentiable function is called exact.

### D3. tractible

- **英文术语:** tractible
- **证据位置:** PDF p.198-203; confidence `medium`

**中文结构化表述：** “tractible”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The precise condition needed is that the curve should be contractible, which means that it can be continuously shrunk down to a point. Δ x i and Δ t are related by the approximation Δ x i ≈ γ ′ (t i) Δ t i.

### D4. form

- **英文术语:** -form
- **证据位置:** PDF p.198-203; confidence `high`

**中文结构化表述：** “form”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Adding a pair of forms is easy: if ω and η are two k -forms and φ : [0, 1] k → R n is a continuously differentiable function, then φ (ω + η) is defined to be φ ω + φ η.

### D5. form

- **英文术语:** -form
- **证据位置:** PDF p.198-203; confidence `medium`

**中文结构化表述：** “form”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To see what this might mean, and in particular to see why d ω is a (k + 1) -form, let us think how we might answer a question of the following kind.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.198 · `high`

$$
x_{i} \in \mathbb{R}
$$

- **原始转写:** `xi ∈R`
- **英文上下文:** move a particle from a point xi ∈R to a nearby point
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.198 · `high`

$$
f :\mathbb{R} \to \mathbb{R}
$$

- **原始转写:** `f : R →R`
- **英文上下文:** functions f : R →R that are continuous on the entire
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.198 · `high`

$$
x_{i + 1} \in \mathbb{R}
$$

- **原始转写:** `xi+1 ∈R`
- **英文上下文:** xi+1 ∈R is (up to a small error) proportional to the dis-
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.198 · `high`

$$
\Delta x_{i} = x_{i + 1} -x_{i}
$$

- **原始转写:** `Δxi = xi+1 -xi`
- **英文上下文:** placement Δxi = xi+1 -xi, with the constant of pro-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.198 · `high`

$$
f(x_{i})
$$

- **原始转写:** `f(xi)`
- **英文上下文:** portionality f(xi) depending on the initial location xi
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.198 · `high`

$$
f(x_{i})\Delta x_{i}
$$

- **原始转写:** `f(xi)Δxi`
- **英文上下文:** approximately f(xi)Δxi. Note that we do not require
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.198 · `high`

$$
x_{i + 1}
$$

- **原始转写:** `xi+1`
- **英文上下文:** xi+1 to be to the right of xi, so the displacement Δxi (or
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.198 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Delta x_{i} (or
```

- **原始转写:** `Δxi (or`
- **英文上下文:** xi+1 to be to the right of xi, so the displacement Δxi (or
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. equation-or-identity · PDF p.198 · `high`

$$
x_{0} = a, x_{1}, x_{2},..., x_{n} = b
$$

- **原始转写:** `x0 = a, x1, x2,..., xn = b`
- **英文上下文:** ing the work required to move from a to b, we arbiclosely related to each other in single-variable calculus; indeed, the fundamental theorem of calculus b
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.198 · `high`

$$
f(x)_{a} dx
$$

- **原始转写:** `af(x) dx`
- **英文上下文:** from a to b, and approximate the work as [I.3 §5.5] relates the signed definite integral to any one of the indefinite integrals F = f by the
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.198 · `high`

$$
f(x) dx \approx ^{n - 1}
$$

- **原始转写:** `f(x) dx ≈n-1`
- **英文上下文:** which is valid whenever a ⩽b. b f(xi)Δxi. (3)
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.198 · `high`

$$
f(x_{i = 0 i})\Delta x_{i}.
$$

- **原始转写:** `i=0f(xi)Δxi.`
- **英文上下文:** \sum f(x) dx ≈
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.198 · `high`

$$
f(x) dx = F(b) -F(a),
$$

- **原始转写:** `f(x) dx = F(b) -F(a),`
- **英文上下文:** formula b (1) Again, we do not require xi+1 to be to the right of xi;
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.198 · `high`

$$
x_{i} < x_{i + 1} > x_{i + 2}
$$

- **原始转写:** `xi < xi+1 > xi+2`
- **英文上下文:** edly: for instance, one might have xi < xi+1 > xi+2 for
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.198 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) dx =
```

- **原始转写:** `f(x) dx =`
- **英文上下文:** backtracking eventually cancels itself out; regardless f (x) dx = - f(x) dx, (2)
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.198 · `high`

$$
f(x)_{[a,b]} dx,
$$

- **原始转写:** `[a,b]f(x) dx,`
- **英文上下文:** f (x) dx = - f(x) dx = verges as the maximum step size tends to zero, and the which is valid whenever a ⩽b.
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.198 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x) dx = -
```

- **原始转写:** `f (x) dx = -`
- **英文上下文:** b backtracking eventually cancels itself out; regardless f(x) dx = f(x) dx,
- **转写说明:** expression appears truncated

### F18. inequality · PDF p.198 · `high`

$$
a \le b.
$$

- **原始转写:** `a ⩽b.`
- **英文上下文:** which is valid whenever a ⩽b.
- **转写说明:** clean mathematical typography

### F19. integral · PDF p.199 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) dx, \int\frac{n}{i}_{=}-_{0}1|\Delta x_{i}|
```

- **原始转写:** `f(x) dx,ni=-01|Δxi|`
- **英文上下文:** limit is the signed definite integral b path (which controls the amount of backtracking involved) stays bounded. In particular, in the case when
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.199 · `high`

$$
x_{0} = x_{n}
$$

- **原始转写:** `x0 = xn`
- **英文上下文:** a = b, so that all paths are closed (i.e., x0 = xn), we see
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.199 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** γ from the unit interval [0, 1] to Rnsuch that γ(0) =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F22. equation-or-identity · PDF p.199 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\gamma (0) =
```

- **原始转写:** `γ(0) =`
- **英文上下文:** γ from the unit interval [0, 1] to Rnsuch that γ(0) =
- **转写说明:** expression appears truncated

### F23. equation-or-identity · PDF p.199 · `high`

$$
\gamma (1) = b
$$

- **原始转写:** `γ(1) = b`
- **英文上下文:** a and γ(1) = b. For instance, the line segment from
- **转写说明:** clean mathematical typography

### F24. definition · PDF p.199 · `high`

$$
f(x) dx = 0.
$$

- **原始转写:** `f(x) dx = 0.`
- **英文上下文:** that the signed definite integral is zero: a From this informal definition of the signed definite
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.199 · `high`

$$
\gamma (t) = (1 -t)a + tb.
$$

- **原始转写:** `γ(t) = (1 -t)a + tb.`
- **英文上下文:** a and γ(1) = b. For instance, the line segment from (5) This segment also has many other parametrizations, such as ˜γ(t) = (1 -t2)a + t2b; however, as in the one-
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.199 · `high`

$$
\gamma (t) = (1 -t^{2})a + t^{2}b
$$

- **原始转写:** `γ(t) = (1 -t2)a + t2b`
- **英文上下文:** such as ˜γ(t) = (1 -t2)a + t2b; however, as in the one-
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.199 · `high`

$$
f(x) dx + f(x) dx
$$

- **原始转写:** `f(x) dx +f(x) dx`
- **英文上下文:** c f(x) dx = a
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.199 · `high`

$$
(-\gamma )(t) = ta + (1 -t)b
$$

- **原始转写:** `(-γ)(t) = ta + (1 -t)b`
- **英文上下文:** does not ultimately influence the integral. On the other (6) from b to a is a genuinely different path; the integral along -γ will turn out to be the negative of the integral
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.199 · `medium`

$$
f(x) dx.
$$

- **原始转写:** `f(x) dx.`
- **英文上下文:** b f(x) dx = - a
- **转写说明:** fragment, residual prose, or long multi-line expression

### F30. equation-or-identity · PDF p.199 · `high`

$$
x_{0} = \gamma (t_{0}), x_{1} = \gamma (t_{1}), x_{2} = \gamma (t_{2}),
$$

- **原始转写:** `x0 = γ(t0), x1 = γ(t1), x2 = γ(t2),`
- **英文上下文:** As in the one-dimensional case, we will need to approximate the continuous path γ by a discrete path..., xn = γ(tn), where γ(t0) = a and γ(tn) = b. Again, we allow some
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.199 · `high`

$$
..., x_{n} = \gamma (t_{n}),
$$

- **原始转写:** `..., xn = γ(tn),`
- **英文上下文:** approximate the continuous path γ by a discrete path x0 = γ(t0), x1 = γ(t1), x2 = γ(t2), where γ(t0) = a and γ(tn) = b. Again, we allow some backtracking: ti+1 is not necessarily larger than ti. The
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.199 · `high`

$$
\gamma (t_{0}) = a
$$

- **原始转写:** `γ(t0) = a`
- **英文上下文:** where γ(t0) = a and γ(tn) = b. Again, we allow some
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.199 · `high`

$$
\gamma (t_{n}) = b
$$

- **原始转写:** `γ(tn) = b`
- **英文上下文:** where γ(t0) = a and γ(tn) = b. Again, we allow some
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.199 · `high`

$$
t_{i + 1}
$$

- **原始转写:** `ti+1`
- **英文上下文:** backtracking: ti+1 is not necessarily larger than ti. The
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.199 · `medium`

$$
[a, b]
$$

- **原始转写:** `[a, b]`
- **英文上下文:** a path from b to a, then the sign of the integral changes. This contrasts with the unsigned definite integral between a and b is exactly the same as the set of num-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F36. mathematical-expression · PDF p.199 · `high`

$$
f(x)_{[a,b]} dx
$$

- **原始转写:** `[a,b]f(x) dx`
- **英文上下文:** a path from b to a, then the sign of the integral changes. This contrasts with the unsigned definite integral between a and b is exactly the same as the set of num-
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.199 · `high`

$$
\Delta x_{i} = x_{i + 1} -x_{i} \in \mathbb{R}^{n} from x_{i} to x_{i + 1}
$$

- **原始转写:** `Δxi = xi+1 -xi ∈Rnfrom xi to xi+1`
- **英文上下文:** where γ(t0) = a and γ(tn) = b. Again, we allow some backtracking: ti+1 is not necessarily larger than ti. The now a vector rather than a scalar. (Indeed, with an eye on the generalization to manifolds, one should think
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.199 · `high`

$$
k = 2,
$$

- **原始转写:** `k = 2,`
- **英文上下文:** gration will take place. For example, if n = 3 and k = 2,
- **转写说明:** clean mathematical typography

### F39. transform · PDF p.199 · `high`

$$
\omega _{x i} (\Delta x_{i})
$$

- **原始转写:** `ωxi(Δxi)`
- **英文上下文:** ear transformation ωxi from Rnto R. Thus, ωxi(Δxi)
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.199 · `high`

$$
\omega \approx _{i = 0}^{n - 1} \omega _{x i} (\Delta x_{i}).
$$

- **原始转写:** `ω ≈ni=-01ωxi(Δxi).`
- **英文上下文:** γω required to move from a to b along the path γ is approximated by As in the one-dimensional case, one can show that the right-hand side of (7) converges if the maximum
- **转写说明:** clean mathematical typography

### F41. inequality · PDF p.199 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|_{0 \le i \le n - 1}\Delta x_{i}|
```

- **原始转写:** `0⩽i⩽n-1 |Δxi|`
- **英文上下文:** step size sup0⩽i⩽n-1 |Δxi| of the path converges to
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.199 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\frac{n}{i}_{= 0}^{- 1} |\Delta x_{i}|
```

- **原始转写:** `in=-01|Δxi|`
- **英文上下文:** the right-hand side of (7) converges if the maximum step size sup0⩽i⩽n-1 |Δxi| of the path converges to
- **转写说明:** clean mathematical typography

### F43. equation-or-identity · PDF p.200 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\omega _{1} + \omega _{2}) =
```

- **原始转写:** `(ω1 + ω2) =`
- **英文上下文:** for instance, the identity it is not true for general domains. In modern terminol- ω1 + ω2,
- **转写说明:** expression appears truncated

### F44. mathematical-expression · PDF p.200 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega _{1} +
```

- **原始转写:** `ω1 +`
- **英文上下文:** it is not true for general domains. In modern terminol- (ω1 + ω2) = ω2, ogy, this demonstrates that the de Rham cohomology
- **转写说明:** expression appears truncated

### F45. equation-or-identity · PDF p.200 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\omega _{\gamma 1 + \gamma 2} = \omega +
```

- **原始转写:** `γ1+γ2ω =ω +`
- **英文上下文:** identity which we denote by γ1 γ2
- **转写说明:** expression appears truncated

### F46. mathematical-expression · PDF p.200 · `high`

$$
\gamma _{1} +\gamma _{2}
$$

- **原始转写:** `γ1 +γ2`
- **英文上下文:** the final point of γ1, where γ1 +γ2 is the concatenation
- **转写说明:** clean mathematical typography

### F47. mathematical-expression · PDF p.200 · `high`

$$
f (x + v) \approx f(v) + df_{x}(v)
$$

- **原始转写:** `f (x + v) ≈f(v) + dfx(v)`
- **英文上下文:** such that one has the approximation puting a flux of some field (e.g., a magnetic field) across a surface. We parametrized one-dimensional orifor all infinitesimal v. (More rigorously, the condition
- **转写说明:** clean mathematical typography

### F48. mathematical-expression · PDF p.200 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f (x + v) -f(v) -df_{x}(v)|/|v| \to 0 as v \to 0.)
```

- **原始转写:** `|f (x + v) -f(v) -dfx(v)|/|v| →0 as v →0.)`
- **英文上下文:** for all infinitesimal v. (More rigorously, the condition ented curves as continuously differentiable functions γ from the interval [0, 1] to Rn. It is thus natural to The fundamental theorem of calculus (1) now gener-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F49. definition · PDF p.200 · `high`

$$
f = f(b) -f(a)
$$

- **原始转写:** `f = f(b) -f(a)`
- **英文上下文:** alizes to tinuously differentiable functions φ defined on the unit (8) square [0, 1]2. This does not in fact cover all possible
- **转写说明:** clean mathematical typography

### F50. mathematical-expression · PDF p.200 · `high`

$$
[0, 1]^{2}
$$

- **原始转写:** `[0, 1]2`
- **英文上下文:** square [0, 1]2. This does not in fact cover all possible
- **转写说明:** clean mathematical typography

### F51. equation-or-identity · PDF p.200 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
d_{\gamma}f =
```

- **原始转写:** `γdf =`
- **英文上下文:** that one can cut up more general surfaces into pieces point b. In particular, if γ is closed, then that can be parametrized using “nice” domains such that in order to interpret the left-hand side of the above
- **转写说明:** expression appears truncated

### F52. mathematical-expression · PDF p.200 · `high`

$$
[0, 1]^{2}.
$$

- **原始转写:** `[0, 1]2.`
- **英文上下文:** that can be parametrized using “nice” domains such that in order to interpret the left-hand side of the above equation, we are regarding it as a particular example of In the one-dimensional case, we cut up the oriented
- **转写说明:** clean mathematical typography

### F53. equation-or-identity · PDF p.200 · `high`

$$
t_{i + 1} = t_{i} + \Delta t
$$

- **原始转写:** `ti+1 = ti + Δt`
- **英文上下文:** ti to ti+1 = ti + Δt, which led to infinitesimal curves
- **转写说明:** clean mathematical typography

### F54. equation-or-identity · PDF p.200 · `high`

$$
x_{i} = \gamma (t_{i}) to x_{i + 1} = \gamma (t_{i + 1} ) = x_{i} +\Delta x_{i}
$$

- **原始转写:** `xi = γ(ti) to xi+1 = γ(ti+1) = xi +Δxi`
- **英文上下文:** ti to ti+1 = ti + Δt, which led to infinitesimal curves bundle. 3. This duality is best understood using the abstract, and much more general, formalism of homology and cohomology. In particular,
- **转写说明:** clean mathematical typography

### F55. mathematical-expression · PDF p.201 · `high`

$$
\Delta x_{i} \approx
$$

- **原始转写:** `Δxi ≈`
- **英文上下文:** Δxi and Δt are related by the approximation Δxi ≈
- **转写说明:** clean mathematical typography

### F56. mathematical-expression · PDF p.201 · `high`

$$
\gamma ^{\\text{prime}}(t_{i})\Delta t_{i}
$$

- **原始转写:** `γ′(ti)Δti`
- **英文上下文:** γ′(ti)Δti. In the two-dimensional case, we will cut up
- **转写说明:** clean mathematical typography

### F57. mathematical-expression · PDF p.201 · `high`

$$
\phi : [0, 1]^{2} \to \mathbb{R}^{n}
$$

- **原始转写:** `φ : [0, 1]2→Rn`
- **英文上下文:** If ω is a 2-form and φ : [0, 1]2→Rnis a continuously
- **转写说明:** clean mathematical typography

### F58. mathematical-expression · PDF p.201 · `high`

$$
(t_{1}, t_{2}), (t_{1} + \Delta t, t_{2}), (t_{1}, t_{2} + \Delta t),
$$

- **原始转写:** `(t1, t2), (t1 + Δt, t2), (t1, t2 + Δt),`
- **英文上下文:** the unit square [0, 1]2into infinitesimal squares in an obvious way.5A typical one of these will have cor- (t1 + Δt, t2 + Δt). The surface described by φ can then be partitioned into regions, with corners φ(t1, t2),
- **转写说明:** clean mathematical typography

### F59. mathematical-expression · PDF p.201 · `high`

$$
(t_{1} + \Delta t, t_{2} + \Delta t)
$$

- **原始转写:** `(t1 + Δt, t2 + Δt)`
- **英文上下文:** (t1 + Δt, t2 + Δt). The surface described by φ can
- **转写说明:** clean mathematical typography

### F60. mathematical-expression · PDF p.201 · `high`

$$
\phi (t_{1}, t_{2}),
$$

- **原始转写:** `φ(t1, t2),`
- **英文上下文:** then be partitioned into regions, with corners φ(t1, t2),
- **转写说明:** clean mathematical typography

### F61. mathematical-expression · PDF p.201 · `high`

$$
\phi (t_{1} +\Delta t, t_{2}), \phi (t_{1}, t_{2} +\Delta t), \phi (t_{1} +\Delta t, t_{2} +\Delta t)
$$

- **原始转写:** `φ(t1 +Δt, t2), φ(t1, t2 +Δt), φ(t1 +Δt, t2 +Δt)`
- **英文上下文:** (t1 + Δt, t2 + Δt). The surface described by φ can then be partitioned into regions, with corners φ(t1, t2), which carries an orientation. Since φ is differentiable, it is approximately linear at small distance scales, so
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.201 · `high`

$$
\omega \approx \omega _{x i} (\Delta x_{1,i} \land \Delta x_{2,i} ),
$$

- **原始转写:** `ω ≈ωxi(Δx1,i ∧Δx2,i),`
- **英文上下文:** [0, 1]2) by the approximation \sum (10) φ
- **转写说明:** clean mathematical typography

### F63. equation-or-identity · PDF p.201 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Delta _{2}x, where x = \phi (t x_{1}, x, t_{2} +) and \Delta _{1}x \Delta , x_{1} +x and \Delta _{2}x \Delta , x_{2}x + \Delta _{1}x +
```

- **原始转写:** `Δ2x, where x = φ(t x1, x, t2 +) and Δ1x Δ, x1 +x and Δ2x Δ, x2x + Δ1x +`
- **英文上下文:** it is approximately linear at small distance scales, so this region is approximately an oriented parallelogram infinitesimal vectors Δ1x =∂φ
- **转写说明:** expression appears truncated

### F64. equation-or-identity · PDF p.201 · `high`

$$
\Delta _{2}x =\partial \phi
$$

- **原始转写:** `Δ2x =∂φ`
- **英文上下文:** infinitesimal vectors Δ1x =∂φ (t1, t2)Δt, (t1, t2)Δt.
- **转写说明:** clean mathematical typography

### F65. equation-or-identity · PDF p.201 · `high`

$$
\Delta _{1}x =\partial \phi
$$

- **原始转写:** `Δ1x =∂φ`
- **英文上下文:** Δ2x, where x = φ(t1, t2) and Δ1x and Δ2x are the infinitesimal vectors Δ2x =∂φ (t1, t2)Δt,
- **转写说明:** clean mathematical typography

### F66. mathematical-expression · PDF p.201 · `high`

$$
(t_{1}, t_{2})\Delta t.
$$

- **原始转写:** `(t1, t2)Δt.`
- **英文上下文:** Δ2x =∂φ (t1, t2)Δt, ∂t1 ∂t2
- **转写说明:** clean mathematical typography

### F67. mathematical-expression · PDF p.201 · `high`

$$
(t_{1}, t_{2})\Delta t,
$$

- **原始转写:** `(t1, t2)Δt,`
- **英文上下文:** Δ1x =∂φ Δ2x =∂φ (t1, t2)Δt. ∂t1
- **转写说明:** clean mathematical typography

### F68. mathematical-expression · PDF p.201 · `high`

$$
\partial t_{2}
$$

- **原始转写:** `∂t2`
- **英文上下文:** (t1, t2)Δt. ∂t1 Let us refer to this object as the infinitesimal parallelogram with dimensions Δ1x ∧Δ2x and base point x.
- **转写说明:** clean mathematical typography

### F69. mathematical-expression · PDF p.201 · `high`

$$
\partial t_{1}
$$

- **原始转写:** `∂t1`
- **英文上下文:** (t1, t2)Δt, (t1, t2)Δt. ∂t2 Let us refer to this object as the infinitesimal parallel-
- **转写说明:** clean mathematical typography

### F70. inequality · PDF p.201 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le k \le n
```

- **原始转写:** `⩽k ⩽n`
- **英文上下文:** manifold (such as Rn) for any 0 ⩽k ⩽n and inte-
- **转写说明:** clean mathematical typography

### F71. mathematical-expression · PDF p.201 · `high`

$$
\omega _{x}(\Delta _{1}x \land \Delta _{2}x)
$$

- **原始转写:** `ωx(Δ1x ∧Δ2x)`
- **英文上下文:** ωx(Δ1x ∧Δ2x), which one can think of as the amount
- **转写说明:** clean mathematical typography

### F72. mathematical-expression · PDF p.201 · `high`

$$
f : X \to \mathbb{R},
$$

- **原始转写:** `f : X →R,`
- **英文上下文:** X is the same thing as a scalar function f : X →R,
- **转写说明:** clean mathematical typography

### F73. mathematical-expression · PDF p.201 · `high`

$$
\Delta x_{1}\land \cdot \cdot \cdot \land \Delta x_{k}
$$

- **原始转写:** `Δx1∧· · ·∧Δxk`
- **英文上下文:** with dimensions Δx1∧· · ·∧Δxk, and hence to a portion
- **转写说明:** clean mathematical typography

### F74. mathematical-expression · PDF p.201 · `high`

$$
k \ne k^{\\text{prime}}
$$

- **原始转写:** `k ≠k′`
- **英文上下文:** we have seen when k = 2. By convention, if k ≠k′, the
- **转写说明:** clean mathematical typography

### F75. equation-or-identity · PDF p.201 · `high`

$$
\omega _{x}(\Delta _{2}x \land \Delta _{1}x) = -\omega _{x}(\Delta _{1}x \land \Delta _{2}x).
$$

- **原始转写:** `ωx(Δ2x ∧Δ1x) = -ωx(Δ1x ∧Δ2x).`
- **英文上下文:** case.) Another important property is that That is, the bilinear form ωx is antisymmetric. Again, this has an intuitive explanation: the parallelogram rep-
- **转写说明:** clean mathematical typography

### F76. mathematical-expression · PDF p.201 · `high`

$$
(f, g) \mapsto f + g,
$$

- **原始转写:** `(f, g) ↦f + g,`
- **英文上下文:** perform on scalar functions: addition (f, g) ↦f + g,
- **转写说明:** clean mathematical typography

### F77. mathematical-expression · PDF p.201 · `medium`

$$
(f, g) \mapsto fg
$$

- **原始转写:** `(f, g) ↦fg`
- **英文上下文:** pointwise product (f, g) ↦fg, and differentiation
- **转写说明:** fragment, residual prose, or long multi-line expression

### F78. equation-or-identity · PDF p.201 · `high`

$$
\Delta _{1}x = \Delta _{2}x
$$

- **原始转写:** `Δ1x = Δ2x`
- **英文上下文:** of seeing this is to note that if Δ1x = Δ2x, then the par-
- **转写说明:** clean mathematical typography

### F79. equation-or-identity · PDF p.201 · `high`

$$
f(g + h) = fg + fh,
$$

- **原始转写:** `f(g + h) = fg + fh,`
- **英文上下文:** ations have various relationships with each other. For instance, the product is distributive over addition, and differentiation is a derivation with respect to the product:
- **转写说明:** clean mathematical typography

### F80. equation-or-identity · PDF p.201 · `high`

$$
(f g) = (df)g + f(dg).
$$

- **原始转写:** `(f g) = (df)g + f(dg).`
- **英文上下文:** and differentiation is a derivation with respect to the product:
- **转写说明:** clean mathematical typography

### F81. mathematical-expression · PDF p.202 · `high`

$$
[0, 1]^{k} \to \mathbb{R}^{n}
$$

- **原始转写:** `[0, 1]k→Rn`
- **英文上下文:** [0, 1]k→Rnis a continuously differentiable function,
- **转写说明:** clean mathematical typography

### F82. equation-or-identity · PDF p.202 · `high`

$$
(\omega \land \eta ) = (d\omega ) \land \eta + (-1)^{k}\omega \land (d\eta ).
$$

- **原始转写:** `(ω ∧η) = (dω) ∧η + (-1)kω ∧(dη).`
- **英文上下文:** ω ∧η = (-1)klη ∧ω, with scalar functions. Also, in Euclidean spaces one can d(dω) = 0. (11)
- **转写说明:** clean mathematical typography

### F83. definition · PDF p.202 · `high`

$$
\omega _{\phi} +_{\phi} \eta
$$

- **原始转写:** `φω +φη`
- **英文上下文:** then φ(ω + η) is defined to be Another rule is that the differentiation operator d is plies forms using the so-called wedge product. If ω is a
- **转写说明:** clean mathematical typography

### F84. mathematical-expression · PDF p.202 · `high`

$$
(\omega _{\phi} + \eta )
$$

- **原始转写:** `φ(ω + η)`
- **英文上下文:** [0, 1]k→Rnis a continuously differentiable function, then φω + φη. One multi-
- **转写说明:** clean mathematical typography

### F85. mathematical-expression · PDF p.202 · `high`

$$
(k + l)
$$

- **原始转写:** `(k + l)`
- **英文上下文:** k-form and η is an l-form, then ω ∧η is a (k + l)-form.
- **转写说明:** clean mathematical typography

### F86. equation-or-identity · PDF p.202 · `high`

$$
(d\omega ) = 0.
$$

- **原始转写:** `(dω) = 0.`
- **英文上下文:** with scalar functions. Also, in Euclidean spaces one can d(ω ∧η) = (dω) ∧η + (-1)kω ∧(dη). (11) dω =
- **转写说明:** clean mathematical typography

### F87. mathematical-expression · PDF p.202 · `high`

$$
\Delta x_{1} \land \cdot \cdot \cdot \land \Delta x_{k + l}
$$

- **原始转写:** `Δx1 ∧· · · ∧Δxk+l`
- **英文上下文:** imal parallelepiped with base point x and dimensions tally important. To see why it might be expected, let us think about differentiating a 1-form twice. The origallelepipeds with base point x and dimensions Δx1 ∧
- **转写说明:** clean mathematical typography

### F88. mathematical-expression · PDF p.202 · `high`

$$
\cdot \cdot \cdot \land \Delta x_{k} \text{and} \Delta x_{k + 1} \land \cdot \cdot \cdot \land \Delta x_{k + l}
$$

- **原始转写:** `· · · ∧Δxk and Δxk+1 ∧· · · ∧Δxk+l`
- **英文上下文:** allelepipeds with base point x and dimensions Δx1 ∧ inal 1-form associates a scalar with each small line segment. Its derivative is a 2-form that associates a scalar multiplies the results together.
- **转写说明:** clean mathematical typography

### F89. mathematical-expression · PDF p.202 · `high`

$$
(k + 1)
$$

- **原始转写:** `(k + 1)`
- **英文上下文:** tiable k-form, then its derivative dω is a (k + 1)-form
- **转写说明:** clean mathematical typography

### F90. equation-or-identity · PDF p.202 · `high`

$$
\omega =_{\partial S}
$$

- **原始转写:** `ω =∂S`
- **英文上下文:** d(dω) = 0. (11) Sdω = 0 whenever S is a closed
- **转写说明:** clean mathematical typography

### F91. equation-or-identity · PDF p.202 · `high`

$$
\partial (\partial S) = \varnothing
$$

- **原始转写:** `∂(∂S) = ∅`
- **英文上下文:** boundary: ∂(∂S) = ∅.) As a particular case of Stokes’s
- **转写说明:** clean mathematical typography

### F92. equation-or-identity · PDF p.202 · `high`

$$
d_{S}\omega = 0 \text{\text{whenever}} S
$$

- **原始转写:** `Sdω = 0 whenever S`
- **英文上下文:** S ∂S
- **转写说明:** clean mathematical typography

### F93. equation-or-identity · PDF p.202 · `high`

$$
\omega \land \eta = (-1)^{kl} \eta \land \omega,
$$

- **原始转写:** `ω ∧η = (-1)klη ∧ω,`
- **英文上下文:** commutative law for multiplication becomes We have already seen that 0-forms can be identified with scalar functions. Also, in Euclidean spaces one can d(ω ∧η) = (dω) ∧η + (-1)kω ∧(dη).
- **转写说明:** clean mathematical typography

### F94. mathematical-expression · PDF p.203 · `high`

$$
v \in T_{x}X
$$

- **原始转写:** `v ∈TxX`
- **英文上下文:** Φ(x) in Y. Similarly, if we let v ∈TxX be an infinites-
- **转写说明:** clean mathematical typography

### F95. definition · PDF p.203 · `medium`

$$
\Phi (x)
$$

- **原始转写:** `Φ(x)`
- **英文上下文:** imal tangent vector to X based at x, then this tangent vector also pushes forward to a tangent vector can be defined by requiring the infinitesimal approximation Φ(x + v) = Φ(x) + Φ∗v. One can write Φ∗v =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F96. definition · PDF p.203 · `high`

$$
\Phi _{\ast}v \in T_{\Phi (x)} Y
$$

- **原始转写:** `Φ∗v ∈TΦ(x)Y`
- **英文上下文:** imal tangent vector to X based at x, then this tangent vector also pushes forward to a tangent vector can be defined by requiring the infinitesimal approximation Φ(x + v) = Φ(x) + Φ∗v. One can write Φ∗v =
- **转写说明:** clean mathematical typography

### F97. definition · PDF p.203 · `high`

$$
\Phi _{\ast}v
$$

- **原始转写:** `Φ∗v`
- **英文上下文:** imal tangent vector to X based at x, then this tangent vector also pushes forward to a tangent vector can be defined by requiring the infinitesimal approximation Φ(x + v) = Φ(x) + Φ∗v. One can write Φ∗v =
- **转写说明:** clean mathematical typography

### F98. definition · PDF p.203 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
D\Phi (x)(v), where D\Phi : T_{x}X \to T_{\Phi (x)} Y \Phi ^{\ast}v =
```

- **原始转写:** `DΦ(x)(v), where DΦ : TxX →TΦ(x)Y Φ∗v =`
- **英文上下文:** Φ∗v ∈TΦ(x)Y based at Φ(x); informally speaking, Φ∗v can be defined by requiring the infinitesimal approxitive of the several-variable map Φ at x. Finally, any k-dimensional oriented manifold S in X also pushes
- **转写说明:** expression appears truncated

### F99. definition · PDF p.203 · `high`

$$
\Phi (x + v) = \Phi (x) + \Phi _{\ast}v
$$

- **原始转写:** `Φ(x + v) = Φ(x) + Φ∗v`
- **英文上下文:** Φ∗v ∈TΦ(x)Y based at Φ(x); informally speaking, Φ∗v can be defined by requiring the infinitesimal approxitive of the several-variable map Φ at x. Finally, any k-dimensional oriented manifold S in X also pushes
- **转写说明:** clean mathematical typography

### F100. mathematical-expression · PDF p.203 · `medium`

$$
f \mapsto \nabla f
$$

- **原始转写:** `f ↦∇f`
- **英文上下文:** fied with the gradient operation f ↦∇f when ω is a
- **转写说明:** fragment, residual prose, or long multi-line expression

### F101. mathematical-expression · PDF p.203 · `medium`

$$
X \mapsto \nabla \times X
$$

- **原始转写:** `X ↦∇× X`
- **英文上下文:** 0-form, with the curl operation X ↦∇× X when ω is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F102. mathematical-expression · PDF p.203 · `medium`

$$
X \mapsto \nabla \cdot X
$$

- **原始转写:** `X ↦∇· X`
- **英文上下文:** a 1-form, and with the divergence operation X ↦∇· X
- **转写说明:** fragment, residual prose, or long multi-line expression

### F103. mathematical-expression · PDF p.203 · `medium`

$$
\nabla \cdot (\nabla \times X)
$$

- **原始转写:** `∇· (∇× X)`
- **英文上下文:** implies that ∇× ∇f = 0 and ∇· (∇× X) for any suit-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F104. equation-or-identity · PDF p.203 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\nabla \times \nabla f =
```

- **原始转写:** `∇× ∇f =`
- **英文上下文:** implies that ∇× ∇f = 0 and ∇· (∇× X) for any suit-
- **转写说明:** expression appears truncated

### F105. definition · PDF p.203 · `high`

$$
\omega _{\Phi (S)} = \Phi ^{\ast}(\omega ).
$$

- **原始转写:** `Φ(S)ω =Φ∗(ω).`
- **英文上下文:** can define the pullback Φ∗ω as the unique k-form on X such that we have the change-of-variables formula S In the case of 0-forms (i.e., scalar functions), the pull-
- **转写说明:** clean mathematical typography

### F106. mathematical-expression · PDF p.203 · `high`

$$
\Phi ^{\ast}f : X \to \mathbb{R}
$$

- **原始转写:** `Φ∗f : X →R`
- **英文上下文:** back Φ∗f : X →R of a scalar function f : Y →R is given
- **转写说明:** clean mathematical typography

### F107. mathematical-expression · PDF p.203 · `high`

$$
f : Y \to \mathbb{R}
$$

- **原始转写:** `f : Y →R`
- **英文上下文:** back Φ∗f : X →R of a scalar function f : Y →R is given
- **转写说明:** clean mathematical typography

### F108. equation-or-identity · PDF p.203 · `high`

$$
\Phi ^{\ast}f(x) = f(\Phi (x))
$$

- **原始转写:** `Φ∗f(x) = f(Φ(x))`
- **英文上下文:** explicitly by Φ∗f(x) = f(Φ(x)), while the pullback of
- **转写说明:** clean mathematical typography

### F109. mathematical-expression · PDF p.203 · `high`

$$
x_{1}, x_{2},..., x_{n} :\mathbb{R}^{n} \to \mathbb{R}.
$$

- **原始转写:** `x1, x2,..., xn : Rn→R.`
- **英文上下文:** ferential forms and the Lebesgue (or Riemann) integral. On the Euclidean space Rnone has the n stan- Their derivatives dx1,..., dxn are then 1-forms on Rn. Taking their wedge product, one obtains an n-form
- **转写说明:** clean mathematical typography

### F110. definition · PDF p.203 · `high`

$$
(\Phi ^{\ast}\omega )_{x}(v) = \omega _{\Phi (x)} (\Phi _{\ast}v).
$$

- **原始转写:** `(Φ∗ω)x(v) = ωΦ(x)(Φ∗v).`
- **英文上下文:** explicitly by Φ∗f(x) = f(Φ(x)), while the pullback of a 1-form ω is given explicitly by the formula Similar definitions can be given for other differential forms. The pullback operation enjoys several nice
- **转写说明:** clean mathematical typography

### F111. mathematical-expression · PDF p.203 · `high`

$$
x_{1} \land \cdot \cdot \cdot \land
$$

- **原始转写:** `x1 ∧· · · ∧`
- **英文上下文:** dx1 ∧· · · ∧dxn. We can multiply this by any (contin-
- **转写说明:** clean mathematical typography

### F112. mathematical-expression · PDF p.203 · `high`

$$
f :\mathbb{R}^{n} \to \mathbb{R}
$$

- **原始转写:** `f : Rn→R`
- **英文上下文:** uous) scalar function f : Rn→R to obtain another n-
- **转写说明:** clean mathematical typography

### F113. equation-or-identity · PDF p.203 · `high`

$$
\Phi ^{\ast}(\omega \land \eta ) = (\Phi ^{\ast}\omega ) \land (\Phi ^{\ast}\eta ),
$$

- **原始转写:** `Φ∗(ω ∧η) = (Φ∗ω) ∧(Φ∗η),`
- **英文上下文:** tial forms. The pullback operation enjoys several nice properties: for instance, it respects the wedge product, and the derivative, d(Φ∗ω) = Φ∗(dω).
- **转写说明:** clean mathematical typography

### F114. equation-or-identity · PDF p.203 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) dx_{1} ∧\cdot \cdot \cdot ∧dx_{n} =
```

- **原始转写:** `f(x) dx1 ∧· · · ∧dxn =`
- **英文上下文:** form f(x) dx1 ∧· · · ∧dxn. If Ω is any open bounded domain in Rn, we then have the identity f (x) dx, Ω
- **转写说明:** expression appears truncated

### F115. mathematical-expression · PDF p.203 · `medium`

$$
f (x) dx,
$$

- **原始转写:** `f (x) dx,`
- **英文上下文:** domain in Rn, we then have the identity f(x) dx1 ∧· · · ∧dxn = Ω
- **转写说明:** fragment, residual prose, or long multi-line expression

### F116. equation-or-identity · PDF p.203 · `high`

$$
(\Phi ^{\ast}\omega ) = \Phi ^{\ast}(d\omega ).
$$

- **原始转写:** `(Φ∗ω) = Φ∗(dω).`
- **英文上下文:** Φ∗(ω ∧η) = (Φ∗ω) ∧(Φ∗η), and the derivative, By using these properties, one can recover rather painlessly the change-of-variables formulas in several-
- **转写说明:** clean mathematical typography

### F117. mathematical-expression · PDF p.203 · `high`

$$
\Phi : X \to Y
$$

- **原始转写:** `Φ : X →Y`
- **英文上下文:** tiable map Φ : X →Y from one manifold to another
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.198-203 · `high`

**中文导读：** 这是“微分形式与积分”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> These three concepts of integration are of course closely related to each other in single-variable calculus; indeed, the fundamental theorem of calculus b [I.3 §5.5] relates the signed definite integral a f(x) d x to any one of the indefinite integrals F = f by the formula b f(x) d x = F(b) - F(a), (1) a while the signed and unsigned integrals are related by the simple identity a b f (x) d x = - f(x) d x = f(x) d x, (2) a b [a,b] which is valid whenever a ⩽ b.

### T2. 定理 · PDF p.198-203 · `high`

**中文导读：** 这是“微分形式与积分”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The integration-offorms concept is of fundamental importance in differential topology, geometry, and physics, and also yields one of the most important examples of cohomology [IV.6 §4], namely de Rham cohomology, which (roughly speaking) measures the extent to which the fundamental theorem of calculus fails in higher dimensions and on general manifolds.

### T3. 公式性陈述 · PDF p.198-203 · `medium`

**中文导读：** 这是“微分形式与积分”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In particular, in the case when a = b, so that all paths are closed (i.e., x 0 = x n), we see that the signed definite integral is zero: a f(x) d x = 0. a From this informal definition of the signed definite integral it is obvious that we have the concatenation formula b c c f(x) d x = f(x) d x + f(x) d x a a b regardless of the relative position of the real numbers a, b, and c.

### T4. 公式性陈述 · PDF p.198-203 · `medium`

**中文导读：** 这是“微分形式与积分”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is inputs, and returns a scalar in fact a “duality” between curves and forms; compare, for instance, the identity (ω 1 + ω 2) = ω 1 + ω 2, γ γ γ which expresses (part of) the fundamental fact that integration of forms is a linear operation, with the identity ω = ω + ω, γ 1 + γ 2 γ 1 γ 2 which generalizes (6) whenever the initial point of γ 2 is the final point of γ 1, where γ 1 + γ 2 is the concatenation of γ 1 and γ 2.

### T5. 定理 · PDF p.198-203 · `high`

**中文导读：** 这是“微分形式与积分”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (More rigorously, the condition is that | f (x + v) - f(v) - d f x (v) | / | v | → 0 as v → 0.) The fundamental theorem of calculus (1) now generalizes to d f = f(b) - f(a) (8) γ whenever γ is any oriented curve from a point a to a point b.

### T6. 定理 · PDF p.198-203 · `high`

**中文导读：** 这是“微分形式与积分”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, the fundamental theorem implies that every exact form is closed.

### T7. 引理 · PDF p.198-203 · `medium`

**中文导读：** 这是“微分形式与积分”条目中的引理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If the domain is a Euclidean space, or indeed any other simply connected manifold, then the answer is yes (this is a special case of the Poincaré lemma), but it is not true for general domains.

### T8. 理论陈述 · PDF p.198-203 · `high`

**中文导读：** 这是“微分形式与积分”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, if ω is a k -form and η is an l -form, the commutative law for multiplication becomes ω ∧ η = (- 1) kl η ∧ ω, basically because kl swaps are needed to interchange k dimensions with l dimensions; and the derivation rule for differentiation becomes d (ω ∧ η) = (d ω) ∧ η + (- 1) k ω ∧ (d η).

### T9. 定理 · PDF p.198-203 · `high`

**中文导读：** 这是“微分形式与积分”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The description given earlier of the relationship between integrating a 2-form over the surface of a sphere and integrating its derivative over the solid sphere can be thought of as a generalization of the fundamental theorem of calculus, and can itself be generalized considerably: Stokes’s theorem is the assertion that d ω = ω (12) S ∂S for any oriented manifold S and form ω, where ∂S is the oriented boundary of S (which we will not define here).

### T10. 定理 · PDF p.198-203 · `high`

**中文导读：** 这是“微分形式与积分”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed one can view this theorem as a definition of the derivative operation ω ↦ d ω; thus, differentiation is the adjoint of the boundary operation.

### T11. 定理 · PDF p.198-203 · `high`

**中文导读：** 这是“微分形式与积分”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (For instance, the identity (11) is dual to the geometric observation that the boundary ∂S of an oriented manifold itself has no boundary: ∂(∂S) = ∅.) As a particular case of Stokes’s S d ω = 0 whenever S is a closed theorem, we see that manifold, i.e., one with no boundary.

### T12. 定理 · PDF p.198-203 · `high`

**中文导读：** 这是“微分形式与积分”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, for instance, the rule (11) implies that ∇× ∇ f = 0 and ∇· (∇× X) for any suitably smooth scalar function f and vector field X, while various cases of Stokes’s theorem (12), with this interpretation, become the various theorems about integrals of curves and surfaces in three dimensions that you may have seen referred to as “the divergence theorem,” “Green’s theorem,” and “Stokes’s theorem” in a course on several-variable calculus.

### T13. 公式性陈述 · PDF p.198-203 · `medium`

**中文导读：** 这是“微分形式与积分”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If Ω is any open bounded domain in R n, we then have the identity f(x) d x 1 ∧· · · ∧ d x n = f (x) d x, Ω Ω where on the left-hand side we have an integral of a differential form (with Ω viewed as a positively oriented n -dimensional manifold) and on the right-hand side we have the Riemann or Lebesgue integral of f on Ω.

### T14. 公式性陈述 · PDF p.198-203 · `medium`

**中文导读：** 这是“微分形式与积分”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Indeed, given any k -form ω on Y, we can define the pullback Φ ∗ ω as the unique k -form on X such that we have the change-of-variables formula Φ ∗ (ω). ω = Φ(S) S In the case of 0-forms (i.e., scalar functions), the pullback Φ ∗ f : X → R of a scalar function f : Y → R is given explicitly by Φ ∗ f(x) = f(Φ(x)), while the pullback of a 1-form ω is given explicitly by the formula (Φ ∗ ω) x (v) = ω Φ(x) (Φ ∗ v).


## 数学概念清单

- **Terence Tao — Terence Tao** · PDF p.198
- **de Rham 上同调 — de Rham cohomology** · PDF p.198
- **三 — three** · PDF p.198
- **indefinite integral — indefinite integral** · PDF p.198
- **antiderivative — antiderivative** · PDF p.198
- **unsigned definite inte — unsigned definite inte-** · PDF p.198
- **gral — gral** · PDF p.198
- **signed definite inte — signed definite inte-** · PDF p.198
- **非 — not** · PDF p.198
- **closed — closed** · PDF p.199
- **orientation — orientation** · PDF p.199
- **二 — two** · PDF p.199
- **oriented rectifiable 曲线 — oriented rectifiable curve** · PDF p.199
- **parametrized — parametrized** · PDF p.199
- **vector — vector** · PDF p.199
- **tangent vector — tangent vector** · PDF p.199
- **lin — lin-** · PDF p.199
- **ear 变换 — ear transformation** · PDF p.199
- **线性 func — linear func-** · PDF p.199
- **tional — tional** · PDF p.199
- **cotangent vector — cotangent vector** · PDF p.199
- **form — -form** · PDF p.200
- **精确 — exact** · PDF p.200
- **二元 — binary** · PDF p.200
- **simply connected — simply connected** · PDF p.200
- **Poincaré lemma — Poincaré lemma** · PDF p.200
- **concatenation — concatenation** · PDF p.200
- **flux — flux** · PDF p.200
- **section — section** · PDF p.200
- **cotangent — cotangent** · PDF p.200
- **bundle — bundle** · PDF p.200
- **con — con-** · PDF p.200
- **形式化 sums 或 differences — formal sums or differences** · PDF p.200
- **tractible — tractible** · PDF p.200
- **维数 — dimensions** · PDF p.201
- **base 点 — base point** · PDF p.201
- **bilinear — bilinear** · PDF p.201
- **antisymmetric — antisymmetric** · PDF p.201
- **微分形式 — differential forms** · PDF p.201
- **distributive — distributive** · PDF p.201
- **derivation — derivation** · PDF p.201
- **wedge product — wedge product** · PDF p.202
- **net — net** · PDF p.202
- **Stokes’s 定理 — Stokes’s theorem** · PDF p.202
- **adjoint — adjoint** · PDF p.202
- **also — also** · PDF p.203
- **right — right-** · PDF p.203
- **hand rule — hand rule** · PDF p.203
- **Hodge 对偶性 — Hodge duality** · PDF p.203
- **gradient — gradient** · PDF p.203
- **curl — curl** · PDF p.203
- **发散 — divergence** · PDF p.203
- **pushes forward — pushes forward** · PDF p.203
- **deriva — deriva-** · PDF p.203
- **tive — tive** · PDF p.203
- **pull — pull** · PDF p.203
- **back — back** · PDF p.203
- **pullback — pullback** · PDF p.203
- **change-of-variables 公式 — change-of-variables formula** · PDF p.203

## 展开的原书交叉引用

### R1. Vector Bundles and Characteristic Classes (IV.6 §5)

- **对应英文:** Vector Bundles and Characteristic Classes
- **图谱节点:** `section-field-algebraic-topology-5-vector-bundles-and-characteristic-classes-fb52129`
- **出现次数:** 2
- **证据 PDF 页:** 198
> 原文在 PDF 第 198 页显式引用“Vector Bundles and Characteristic Classes（IV.6 §5）”。

### R2. Differentiation (I.3 §5.3)

- **对应英文:** Differentiation
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **出现次数:** 1
- **证据 PDF 页:** 200
> 原文在 PDF 第 200 页显式引用“Differentiation（I.3 §5.3）”。

### R3. Integration (I.3 §5.5)

- **对应英文:** Integration
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-5-integration-9b3e904`
- **出现次数:** 1
- **证据 PDF 页:** 198
> 原文在 PDF 第 198 页显式引用“Integration（I.3 §5.5）”。

### R4. 测度 (III.55)

- **对应英文:** Measures
- **图谱节点:** `concept-measures`
- **出现次数:** 1
- **证据 PDF 页:** 198
> 原文在 PDF 第 198 页显式引用“测度（III.55）”。

### R5. Homology Groups and the Cohomology Ring (IV.6 §4)

- **对应英文:** Homology Groups and the Cohomology Ring
- **图谱节点:** `section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7`
- **出现次数:** 1
- **证据 PDF 页:** 198
> 原文在 PDF 第 198 页显式引用“Homology Groups and the Cohomology Ring（IV.6 §4）”。

### R6. 微分拓扑 (IV.7)

- **对应英文:** Differential Topology
- **图谱节点:** `field-differential-topology`
- **出现次数:** 1
- **证据 PDF 页:** 203
> 原文在 PDF 第 203 页显式引用“微分拓扑（IV.7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
