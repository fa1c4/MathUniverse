---
id: concept-lagrange-multipliers
lang: cn
name: 优化与拉格朗日乘子
name_other: Optimization and Lagrange Multipliers
name_cn: 优化与拉格朗日乘子
name_en: Optimization and Lagrange Multipliers
kind: concept
kind_label: 数学概念
branch: computation
branch_name: 计算、算法与数值
summary: 在约束下寻找极值，并用乘子把约束转化为驻点条件。
summary_cn: 在约束下寻找极值，并用乘子把约束转化为驻点条件。
summary_en: Optimization and Lagrange Multipliers is presented as a central concept associated with Computation, Algorithms
  & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links
  to neighboring topics.
intuition: ''
objects:
- Keith Ball
- con
- tour 直线
- over 所有 pairs
- satisfying constraint
- constrained
- unconstrained
- 直线
- 曲线
- Lagrange multiplier
- Lagrangian
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
section: III.64
book_page: 255
book_page_end: 257
pdf_page: 278
pdf_page_end: 280
author: Keith Ball
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#8b5cf6'
keywords:
- 优化与拉格朗日乘子
- Optimization and Lagrange Multipliers
- III.64
- 计算、算法与数值
- Computation, Algorithms & Numerics
- Keith Ball
- con
- tour 直线
- over 所有 pairs
- satisfying constraint
- constrained
- unconstrained
- 直线
- 曲线
- Lagrange multiplier
- Lagrangian
source_synopsis_en: Optimization and Lagrange Multipliers is presented as a central concept associated with Computation, Algorithms
  & Numerics. The knowledge card records its mathematical role, motivating questions, representative structure, and links
  to neighboring topics.
outline:
- number: '1'
  title_en: Optimization
  title_cn: 优化
  pdf_page: 278
  book_page: 255
- number: '2'
  title_en: The Gradient and Contours
  title_cn: 梯度与等高线
  pdf_page: 279
  book_page: 256
- number: '3'
  title_en: Constrained Optimization and Lagrange Multipliers
  title_cn: 约束优化与拉格朗日乘子
  pdf_page: 279
  book_page: 256
- number: '4'
  title_en: The General Method of Lagrange Multipliers
  title_cn: 拉格朗日乘子的一般方法
  pdf_page: 280
  book_page: 257
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 35f3f8802b448f49c8412c151badd29e89d3cecc4562f77658bd4162159e3eeb
source_character_count: null
content_path: cn/computation/concept-lagrange-multipliers.md
relations:
- target: branch-computation
  type: belongs_to
  label: 归属
  note: 优化与拉格朗日乘子在本图中主要归入计算、算法与数值。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-simplex-algorithm
  type: solved_by
  label: 由其求解
  note: 单纯形算法求解线性规划这一优化问题。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“优化与拉格朗日乘子”显式引用“Differentiation（I.3 §5.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 278
  count: 1
  evidence_en:
  - explained in some fundamental mathematical definitions [I.3 §5.3], the derivative of F at (x, y) is this linear map. The
    map can be represented by the pair
- target: application-network-traffic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“优化与拉格朗日乘子”显式引用“网络流量数学（VII.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 280
  count: 1
  evidence_en:
  - For a further use of Lagrange multipliers, see the mathematics of traffic in networks [VII.4]. III.65
math_content_version: 0.5.0
source_catalog_id: concept-lagrange-multipliers
definition_count: 5
theory_statement_count: 2
formula_count: 44
concept_marker_count: 11
expanded_reference_count: 2
formula_confidence:
  high: 30
  low: 7
  medium: 7
---

# 优化与拉格朗日乘子

> English: **Optimization and Lagrange Multipliers**

## 概览

在约束下寻找极值，并用乘子把约束转化为驻点条件。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**计算、算法与数值**
- 原书位置：**III.64**
- 书中页码：**255**
- PDF 页码：**278**
- 作者：**Keith Ball**

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？

## 原文章节结构

- **1 优化** （PDF p.278）
- **2 梯度与等高线** （PDF p.279）
- **3 约束优化与拉格朗日乘子** （PDF p.279）
- **4 拉格朗日乘子的一般方法** （PDF p.280）

## 直接联系

- **归属** → **计算、算法与数值**：优化与拉格朗日乘子在本图中主要归入计算、算法与数值。
- **由其求解** → **单纯形算法**：单纯形算法求解线性规划这一优化问题。
- **书内交叉引用** → **微分**：原书在“优化与拉格朗日乘子”中显式指向“微分”（聚合 1 次）。
- **书内交叉引用** → **网络流量数学**：原书在“优化与拉格朗日乘子”中显式指向“网络流量数学”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 优化与拉格朗日乘子：完整数学理论卡

> English: **Optimization and Lagrange Multipliers**

## 来源与覆盖

- **原书位置:** III.64
- **数学分支:** computation
- **定义陈述:** 5
- **理论陈述:** 2
- **公式:** 44
- **概念标记:** 11
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.278-280; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that we can narrow down the search for the maximum and minimum values of f by looking just at the values of f(x) for which f ′ (x) = 0.

### D2. tour 直线

- **英文术语:** tour lines
- **证据位置:** PDF p.278-280; confidence `medium`

**中文结构化表述：** “tour 直线”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The Gradient and Contours One of the most common ways of representing surfaces (landscapes on maps, for example) is by means of contour lines, or curves of constant height.

### D3. Lagrange multiplier

- **英文术语:** Lagrange multiplier
- **证据位置:** PDF p.278-280; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Lagrange multiplier”；严格条件见英文陈述。

**原文严谨表述：**

> (Taking λ = - 1 yields the minimum.) The number λ that we introduced to solve the problem is called a Lagrange multiplier.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.278-280; confidence `medium`

**中文结构化表述：** 的充要条件为：G i (x 1,..., x n) = 0。

**原文严谨表述：**

> The partial derivative of L with respect to λ i is zero if and only if G i (x 1,..., x n) = 0.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.278-280; confidence `medium`

**中文结构化表述：** 的充要条件为：m ∇ F = 1 λ i ∇ G i 。

**原文严谨表述：**

> And the partial derivatives with respect to the x i will all be zero if and only if m ∇ F = 1 λ i ∇ G i.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.278 · `high`

$$
F(x, y) = 2x + 10y -x^{2} + 2xy -3y^{2}.
$$

- **原始转写:** `F(x, y) = 2x + 10y -x2+ 2xy -3y2.`
- **英文上下文:** Keith Ball Optimization (h, k) ↦ah + bk, F(x + h) ≈F(x) + h · ∇F.
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.278 · `high`

$$
(h, k) \mapsto ah + bk,
$$

- **原始转写:** `(h, k) ↦ah + bk,`
- **英文上下文:** Optimization F(x, y) = 2x + 10y -x2+ 2xy -3y2. F(x + h) ≈F(x) + h · ∇F. (1)
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.278 · `high`

$$
F(x + h) \approx F(x) + h \cdot \nabla F.
$$

- **原始转写:** `F(x + h) ≈F(x) + h · ∇F.`
- **英文上下文:** F(x, y) = 2x + 10y -x2+ 2xy -3y2. (h, k) ↦ah + bk, (1)
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.279 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(x, y) =
```

- **原始转写:** `F(x, y) =`
- **英文上下文:** keeping y fixed: so to find a, we differentiate F(x, y) =
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.279 · `high`

$$
2x+10y -x^{2}+2xy -3y^{2}
$$

- **原始转写:** `2x+10y -x2+2xy -3y2`
- **英文上下文:** 2x+10y -x2+2xy -3y2with respect to x, treating y
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.279 · `high`

$$
a =\partial F(x, y)
$$

- **原始转写:** `a =∂F(x, y)`
- **英文上下文:** 2x+10y -x2+2xy -3y2with respect to x, treating y as a constant. In this case we get the partial derivative = 2 -2x + 2y. ∂x
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.279 · `high`

$$
\partial x = 2 -2x + 2y.
$$

- **原始转写:** `∂x= 2 -2x + 2y.`
- **英文上下文:** as a constant. In this case we get the partial derivative a =∂F(x, y) Similarly, b =∂F(x, y)
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.279 · `high`

$$
b =\partial F(x, y)
$$

- **原始转写:** `b =∂F(x, y)`
- **英文上下文:** ∂x Similarly, = 10 + 2x -6y. ∂y
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.279 · `high`

$$
\partial y = 10 + 2x -6y.
$$

- **原始转写:** `∂y= 10 + 2x -6y.`
- **英文上下文:** Similarly, b =∂F(x, y) Now, if we want to locate points where the tangent plane is horizontal, then we want to find the points at
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.279 · `high`

$$
4y - x = 7
$$

- **原始转写:** `4y - x = 7`
- **英文上下文:** III. Mathematical Concepts Figure 1 A contour plot. -1 4y - x = -7
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.279 · `high`

$$
102 + - 22xx - + 26yy = = 0 0,
$$

- **原始转写:** `102 + - 22xx - + 26yy = = 0 0,`
- **英文上下文:** the vector (a, b) is the zero vector. So we solve the pair of simultaneous equations to get x = 4, y = 3. Thus, the only candidate for the maximum is the point (4, 3), where F takes the value 19.
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.279 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x = 4, y =
```

- **原始转写:** `x = 4, y =`
- **英文上下文:** to get x = 4, y = 3. Thus, the only candidate for the
- **转写说明:** expression appears truncated

### F13. mathematical-expression · PDF p.279 · `medium`

$$
(4, 3)
$$

- **原始转写:** `(4, 3)`
- **英文上下文:** maximum is the point (4, 3), where F takes the value 19.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.279 · `high`

$$
4y - x = -7
$$

- **原始转写:** `4y - x = -7`
- **英文上下文:** 4y - x = 7 -1 -2 -3
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.279 · `medium`

$$
-3-3 -2 -1
$$

- **原始转写:** `-3-3-2-1`
- **英文上下文:** 4y - x = -7 -2 Figure 2 Constrained optimization. Constrained Optimization
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.279 · `high`

$$
F(x, y) = V
$$

- **原始转写:** `F(x, y) = V`
- **英文上下文:** we plot several curves of the form F(x, y) = V, for var-
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.279 · `high`

$$
F(x, y) = 2x + 10y -x^{2} + 2xy -3y^{2},
$$

- **原始转写:** `F(x, y) = 2x + 10y -x2+ 2xy -3y2,`
- **英文上下文:** ious “representative” values of V. For the function we considered earlier, the values 0, 8, 14, 18, 19 yield the contour plot shown in figure 1. The 14 contour, for example, contains all
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.279 · `medium`

$$
(4, 3)
$$

- **原始转写:** `(4, 3)`
- **英文上下文:** hump whose peak occurs at (4, 3) and has height 19.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F19. equation-or-identity · PDF p.279 · `high`

$$
F(x, y) = 4y -x
$$

- **原始转写:** `F(x, y) = 4y -x`
- **英文上下文:** Consider, for example, the following problem. Find the maximum value of over all pairs (x, y) satisfying the constraint G(x, y) = x2-xy + y2-x + y -4 = 0.
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.279 · `medium`

$$
h \cdot \nabla F
$$

- **原始转写:** `h · ∇F`
- **英文上下文:** the scalar product h · ∇F equal to 0: the direction per-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. definition · PDF p.279 · `high`

$$
G(x, y) = x^{2} -xy + y^{2} -x + y -4 = 0.
$$

- **原始转写:** `G(x, y) = x2-xy + y2-x + y -4 = 0.`
- **英文上下文:** F(x, y) = 4y -x over all pairs (x, y) satisfying the constraint (2) Figure 2 shows the curve in the xy-plane defined by
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.279 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G(x, y) =
```

- **原始转写:** `G(x, y) =`
- **英文上下文:** G(x, y) = 0 (an ellipse), and also a number of contour
- **转写说明:** expression appears truncated

### F23. equation-or-identity · PDF p.280 · `high`

$$
y -x = V
$$

- **原始转写:** `y -x = V`
- **英文上下文:** which the corresponding contour 4y -x = V contains
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.280 · `high`

$$
\nabla F = \lambda \nabla G
$$

- **原始转写:** `∇F = λ∇G`
- **英文上下文:** that ∇F = λ∇G. The remarkable fact about this refor-
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.280 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
y -x =
```

- **原始转写:** `y -x =`
- **英文上下文:** touches the curve is the one labeled 4y -x = 7. So the
- **转写说明:** expression appears truncated

### F26. mathematical-expression · PDF p.280 · `medium`

$$
(1, 2).
$$

- **原始转写:** `(1, 2).`
- **英文上下文:** It is easy to check that this point is (1, 2).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F27. definition · PDF p.280 · `high`

$$
G_{m} (x_{1},..., x G_{1}(x_{n 1}),..., x_{n}) = 0, G_{2}(x_{1},..., x_{n}) = 0,...,
$$

- **原始转写:** `Gm(x1,..., x G1(xn1),..., xn) = 0, G2(x1,..., xn) = 0,...,`
- **英文上下文:** tion F of many variables x1,..., xn under many conthe optimizing line is tangent to the curve: the line and was chosen to be a contour of the function F. The curve Lagrange multiplier for each constraint and define the
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.280 · `high`

$$
L(x_{1},..., x_{n}, \lambda _{1},..., \lambda _{m} )
$$

- **原始转写:** `L(x1,..., xn, λ1,..., λm)`
- **英文上下文:** sion in the previous section we know that these contours are perpendicular to the gradients of F and G, respectively (at the point in question). So the two gradient vectors are parallel to one another and are therefore
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.280 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= F(x_{1}, . . . , x_{n}) -
```

- **原始转写:** `= F(x1,..., xn) -`
- **英文上下文:** m \sum λiGi(x1,..., xn).
- **转写说明:** expression appears truncated

### F30. mathematical-expression · PDF p.280 · `high`

$$
\lambda _{i}G_{i}(x_{1},..., x_{n}).
$$

- **原始转写:** `λiGi(x1,..., xn).`
- **英文上下文:** \sum = F(x1,..., xn) - m 1λi∇Gi. This tells us that any direction that is
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.280 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G_{i}(x_{1}, . . . , x_{n}) =
```

- **原始转写:** `Gi(x1,..., xn) =`
- **英文上下文:** and only if Gi(x1,..., xn) = 0. And the partial deriva-
- **转写说明:** expression appears truncated

### F32. equation-or-identity · PDF p.280 · `high`

$$
G(x, y) = 0.
$$

- **原始转写:** `G(x, y) = 0.`
- **英文上下文:** tives with respect to the xi will all be zero if and only if maximize F(x, y) ∇F = We look for a point (x, y) and a number λ such that
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.280 · `medium`

$$
F(x, y)
$$

- **原始转写:** `F(x, y)`
- **英文上下文:** constrained optimization problem tives with respect to the xi will all be zero if and only if subject to G(x, y) = 0. ∇F =
- **转写说明:** fragment, residual prose, or long multi-line expression

### F34. mathematical-expression · PDF p.280 · `high`

$$
\lambda _{1 i}\nabla G_{i}
$$

- **原始转写:** `1λi∇Gi`
- **英文上下文:** 1λi∇Gi. This tells us that any direction that is
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.280 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\nabla F =
```

- **原始转写:** `∇F =`
- **英文上下文:** maximize F(x, y) subject to G(x, y) = 0. We look for a point (x, y) and a number λ such that perpendicular to all the gradients ∇Gi (and therefore
- **转写说明:** expression appears truncated

### F36. equation-or-identity · PDF p.280 · `high`

$$
\nabla F(x, y) = \lambda \nabla G(x, y)
$$

- **原始转写:** `∇F(x, y) = λ∇G(x, y)`
- **英文上下文:** perpendicular to all the gradients ∇Gi (and therefore lies in all their “contour hypersurfaces”) will be perpenand G(x, y) = 0.
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.280 · `high`

$$
4 = \lambda (-x + 2y + 1),
$$

- **原始转写:** `4 = λ(-x + 2y + 1),`
- **英文上下文:** are satisfied. -1 = λ(2x -y -1), Problems of this kind occur frequently in economics, where the objective function F is a cost (which we are
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.280 · `high`

$$
-1 = \lambda (2x -y -1),
$$

- **原始转写:** `-1 = λ(2x -y -1),`
- **英文上下文:** partial derivative equations, are satisfied. 4 = λ(-x + 2y + 1), Problems of this kind occur frequently in economics,
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.280 · `high`

$$
y =7 -\lambda
$$

- **原始转写:** `y =7 -λ`
- **英文上下文:** from which we conclude that probably trying to minimize), and the constraints force x =2 + λ 3λ,
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.280 · `high`

$$
x =2 + \lambda
$$

- **原始转写:** `x =2 + λ`
- **英文上下文:** probably trying to minimize), and the constraints force y =7 -λ 3λ, 3λ.
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.280 · `high`

$$
13(1 -\lambda ^{2})= 0,
$$

- **原始转写:** `13(1 -λ2)= 0,`
- **英文上下文:** want to minimize the total cost of supplies of various 0, we obtain various nutritional demands. In this case, the Lagrange 3λ2
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.280 · `medium`

$$
(1, 2)
$$

- **原始转写:** `(1, 2)`
- **英文上下文:** stitute λ = 1 into (4), we get the point (1, 2) where F is
- **转写说明:** fragment, residual prose, or long multi-line expression

### F43. equation-or-identity · PDF p.280 · `high`

$$
L(x, y, \lambda ) = F(x, y) -\lambda G(x, y)
$$

- **原始转写:** `L(x, y, λ) = F(x, y) -λG(x, y)`
- **英文上下文:** reformulate the problem by defining the Lagrangian For a further use of Lagrange multipliers, see the mathematics of traffic in networks [VII.4]. and then condensing the equations (3) into a single
- **转写说明:** clean mathematical typography

### F44. equation-or-identity · PDF p.280 · `high`

$$
\nabla L = 0.
$$

- **原始转写:** `∇L = 0.`
- **英文上下文:** equation III.65 If you take a quotient [I.3 §3.3] of the plane R2by a The reason this works is that if we differentiate L with
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.278-280 · `medium`

**中文导读：** 这是“优化与拉格朗日乘子”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The vector equation (1) shows that the direction h in which F is instantaneously constant is the direction which makes the scalar product h · ∇ F equal to 0: the direction perpendicular to ∇ F.

### T2. 公式性陈述 · PDF p.278-280 · `medium`

**中文导读：** 这是“优化与拉格朗日乘子”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In this case we introduce a = Lagrange multiplier for each constraint and define the Lagrangian L by the formula L (x 1,..., x n, λ 1,..., λ m) m ∑ = F(x 1,..., x n) - λ i G i (x 1,..., x n).


## 数学概念清单

- **Keith Ball — Keith Ball** · PDF p.278
- **con — con-** · PDF p.279
- **tour 直线 — tour lines** · PDF p.279
- **over 所有 pairs — over all pairs** · PDF p.279
- **satisfying constraint — satisfying the constraint** · PDF p.279
- **constrained — constrained** · PDF p.280
- **unconstrained — unconstrained** · PDF p.280
- **直线 — line** · PDF p.280
- **曲线 — curve** · PDF p.280
- **Lagrange multiplier — Lagrange multiplier** · PDF p.280
- **Lagrangian — Lagrangian** · PDF p.280

## 展开的原书交叉引用

### R1. Differentiation (I.3 §5.3)

- **对应英文:** Differentiation
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-3-differentiation-fb9ce5a`
- **出现次数:** 1
- **证据 PDF 页:** 278
> 原文在 PDF 第 278 页显式引用“Differentiation（I.3 §5.3）”。

### R2. 网络流量数学 (VII.4)

- **对应英文:** The Mathematics of Traffic in Networks
- **图谱节点:** `application-network-traffic`
- **出现次数:** 1
- **证据 PDF 页:** 280
> 原文在 PDF 第 280 页显式引用“网络流量数学（VII.4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
