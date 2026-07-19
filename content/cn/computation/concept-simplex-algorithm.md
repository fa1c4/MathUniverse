---
id: concept-simplex-algorithm
lang: cn
name: 单纯形算法
name_other: Simplex Algorithm
name_cn: 单纯形算法
name_en: Simplex Algorithm
kind: concept
kind_label: 数学概念
branch: computation
branch_name: 计算、算法与数值
summary: 沿线性规划可行多面体的顶点移动以寻找最优解。
summary_cn: 沿线性规划可行多面体的顶点移动以寻找最优解。
summary_en: Simplex Algorithm is presented as a central concept associated with Computation, Algorithms & Numerics. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Richard Weber
- objective 函数
- 基本 feasible 解
- tableau
- pivot
- Hirsch con
- jecture
- ellipsoid 算法
- 线性规划与Extensions
- Combinatorica
- Soviet 数学 Doklady
- Inequalities III
- See
- coefficient 1 3
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
section: III.84
book_page: 288
book_page_end: 290
pdf_page: 311
pdf_page_end: 313
author: Richard Weber
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#8b5cf6'
keywords:
- 单纯形算法
- Simplex Algorithm
- III.84
- 计算、算法与数值
- Computation, Algorithms & Numerics
- Richard Weber
- objective 函数
- 基本 feasible 解
- tableau
- pivot
- Hirsch con
- jecture
- ellipsoid 算法
- 线性规划与Extensions
- Combinatorica
- Soviet 数学 Doklady
- Inequalities III
- See
- coefficient 1 3
source_synopsis_en: Simplex Algorithm is presented as a central concept associated with Computation, Algorithms & Numerics.
  The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring
  topics.
outline:
- number: '1'
  title_en: Linear Programming
  title_cn: 线性规划
  pdf_page: 311
  book_page: 288
- number: '2'
  title_en: How the Algorithm Works
  title_cn: 算法如何工作
  pdf_page: 312
  book_page: 289
- number: '3'
  title_en: How the Algorithm Performs
  title_cn: 算法的性能
  pdf_page: 312
  book_page: 289
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 99f4cdda2f266185fdf7c7e9163c6f0e3275f1c684a1ebc04dd364c60901765b
source_character_count: null
content_path: cn/computation/concept-simplex-algorithm.md
relations:
- target: branch-computation
  type: belongs_to
  label: 归属
  note: 单纯形算法在本图中主要归入计算、算法与数值。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-computational-complexity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“单纯形算法”显式引用“计算复杂性（IV.20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 311
  count: 1
  evidence_en:
  - as duality [III.19], the importance of convexity, and computational complexity [IV.20]. The input data of a linear program
    (LP) consists of
- target: concept-duality
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“单纯形算法”显式引用“对偶性（III.19）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 311
  count: 1
  evidence_en:
  - many of the central ideas of optimization theory, such as duality [III.19], the importance of convexity, and computational
    complexity [IV.20].
- target: concept-waves-solitons
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“单纯形算法”显式引用“线性与非线性波、孤子（III.49）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 313
  count: 1
  evidence_en:
  - See linear and nonlinear waves and solitons [III.49]
math_content_version: 0.5.0
source_catalog_id: concept-simplex-algorithm
definition_count: 6
theory_statement_count: 5
formula_count: 31
concept_marker_count: 14
expanded_reference_count: 3
formula_confidence:
  high: 28
  medium: 1
  low: 2
---

# 单纯形算法

> English: **Simplex Algorithm**

## 概览

沿线性规划可行多面体的顶点移动以寻找最优解。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**计算、算法与数值**
- 原书位置：**III.84**
- 书中页码：**288**
- PDF 页码：**311**
- 作者：**Richard Weber**

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？

## 原文章节结构

- **1 线性规划** （PDF p.311）
- **2 算法如何工作** （PDF p.312）
- **3 算法的性能** （PDF p.312）

## 直接联系

- **归属** → **计算、算法与数值**：单纯形算法在本图中主要归入计算、算法与数值。
- **书内交叉引用** → **计算复杂性**：原书在“单纯形算法”中显式指向“计算复杂性”（聚合 1 次）。
- **书内交叉引用** → **对偶性**：原书在“单纯形算法”中显式指向“对偶性”（聚合 1 次）。
- **书内交叉引用** → **线性与非线性波、孤子**：原书在“单纯形算法”中显式指向“线性与非线性波、孤子”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 单纯形算法：完整数学理论卡

> English: **The Simplex Algorithm**

## 来源与覆盖

- **原书位置:** III.84
- **数学分支:** computation
- **定义陈述:** 6
- **理论陈述:** 5
- **公式:** 31
- **概念标记:** 14
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.311-313; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In these problems, which are called linear programs, we are to maximize (or minimize) a linear function subject to linear constraints.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.311-313; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The input data of a linear program (LP) consists of two vectors b ∈ R m and c ∈ R n, and an m × n matrix A = (a ij).

### D3. 基本 feasible 解

- **英文术语:** basic feasible solutions
- **证据位置:** PDF p.311-313; confidence `medium`

**中文结构化表述：** “基本 feasible 解”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These are called basic feasible solutions (BFSs), and correspond to the vertices of P marked O, B, C, D, E.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.311-313; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The Simplex Algorithm How the Algorithm Works George Dantzig invented the simplex algorithm in 1947 as a means of solving the Air Force’s diet problem mentioned at the start.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.311-313; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The word “program” was not yet used to mean computer code, but was a military term for a logistic plan or schedule.

### D6. coefficient 1 3

- **英文术语:** coefficient 1 3
- **证据位置:** PDF p.311-313; confidence `high`

**中文结构化表述：** 原文将该对象命名为“coefficient 1 3”；严格条件见英文陈述。

**原文严谨表述：**

> The coefficient 1 3 is called a “shadow price,” because it is what we should be willing to pay per unit increase in b 1.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.311 · `high`

$$
xx-_{1}^{1}2 +, xxxx^{1}\frac{1}{1} 2_{2} + - + \ge x 2 x^{2}0xx._{2}\frac{2}{2} \le \le \le 254,,,
$$

- **原始转写:** `xx-112 +, xxxx111 22 + - + ⩾x 2 x20xx.222 ⩽ ⩽ ⩽254,,,`
- **英文上下文:** serious real-life problems, n and m can be greater than 100 000. The constraints define a feasible region for (x1, x2), a convex polygon that is depicted by the shaded region
- **转写说明:** clean mathematical typography

### F2. definition · PDF p.311 · `high`

$$
(x_{1}, x_{2}),
$$

- **原始转写:** `(x1, x2),`
- **英文上下文:** The constraints define a feasible region for (x1, x2),
- **转写说明:** clean mathematical typography

### F3. inequality · PDF p.311 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= {x : Ax \le b, x \ge 0}
```

- **原始转写:** `= {x : Ax ⩽b, x ⩾0}`
- **英文上下文:** If the feasible region P = {x : Ax ⩽b, x ⩾0} is
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.311 · `high`

$$
x_{3}, x_{4}, x_{5} \ge
$$

- **原始转写:** `x3, x4, x5 ⩾`
- **英文上下文:** It is helpful to introduce “slack variables” x3, x4, x5 ⩾
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.311 · `high`

$$
-xx\frac{1}{1} + + 2 xx_{2 2} + x_{3}
$$

- **原始转写:** `-xx11 + + 2 xx22 + x3`
- **英文上下文:** 0 to take up the slack on the left of the inequality constraints. We can write + x4 = 4,
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.311 · `high`

$$
+ x_{4}
$$

- **原始转写:** `+ x4`
- **英文上下文:** = 2, x1 + x2 = 4, 2x1 -x2
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.311 · `high`

$$
2x_{1} - x_{2}
$$

- **原始转写:** `2x1 -x2`
- **英文上下文:** + x4 = 4, + x5 = 5. We now have three equations in five variables, so we
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.311 · `high`

$$
+ x_{5} = 5.
$$

- **原始转写:** `+ x5 = 5.`
- **英文上下文:** = 4, 2x1 -x2 We now have three equations in five variables, so we can set any two of the variables x1,..., x5 equal to 0,
- **转写说明:** clean mathematical typography

### F9. matrix · PDF p.311 · `high`

$$
c \in \mathbb{R}^{n}
$$

- **原始转写:** `c ∈Rn`
- **英文上下文:** two vectors b ∈Rmand c ∈Rn, and an m × n matrix
- **转写说明:** clean mathematical typography

### F10. matrix · PDF p.311 · `high`

$$
b \in \mathbb{R}^{m}
$$

- **原始转写:** `b ∈Rm`
- **英文上下文:** two vectors b ∈Rmand c ∈Rn, and an m × n matrix
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.311 · `high`

$$
A = (a_{ij} )
$$

- **原始转写:** `A = (aij)`
- **英文上下文:** A = (aij). The problem is to find values for n non-
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.311 · `high`

$$
c_{1}x_{1} + \cdot \cdot \cdot + c_{n}x_{n}
$$

- **原始转写:** `c1x1 + · · · + cnxn`
- **英文上下文:** objective function c1x1 + · · · + cnxn, subject to m con-
- **转写说明:** clean mathematical typography

### F13. inequality · PDF p.311 · `high`

$$
x_{1}, x_{2}, x_{3}, x_{4}, x_{5} \ge
$$

- **原始转写:** `x1, x2, x3, x4, x5 ⩾`
- **英文上下文:** solutions satisfy x1, x2, x3, x4, x5 ⩾0, but five of them
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.311 · `high`

$$
a_{i 1} x_{1} + \cdot \cdot \cdot + a_{in} x_{n} \le b_{i}, i = 1,..., m
$$

- **原始转写:** `ai1x1 + · · · + ainxn ⩽bi, i = 1,..., m`
- **英文上下文:** negative decision variables, x1,..., xn, to maximize the objective function c1x1 + · · · + cnxn, subject to m condiet problem, n = 77 and m = 9. In the following simple example (not a diet problem), n = 2 and m = 3. In
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.312 · `high`

$$
x_{1} = 2 +\frac{1}{3}x_{3} -^{2}
$$

- **原始转写:** `x1 = 2 +13x3 -2`
- **英文上下文:** x2 = 1 +1 2x1 -1 2x3, 3x4,
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.312 · `high`

$$
x_{2} = 1 +\frac{1}{2}x_{1} -^{1}
$$

- **原始转写:** `x2 = 1 +12x1 -1`
- **英文上下文:** Dictionary 2 Dictionary 3 x1 = 2 +1 3x3 -2
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.312 · `high`

$$
x_{4} = 3 -\frac{3}{2}x_{1} + 1
$$

- **原始转写:** `x4 = 3 -32x1 + 1`
- **英文上下文:** 2x3, 3x4, x2 = 2 -1 3x3 -1
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.312 · `high`

$$
x_{2} = 2 -\frac{1}{3}x_{3} -^{1}
$$

- **原始转写:** `x2 = 2 -13x3 -1`
- **英文上下文:** x4 = 3 -3 2x1 + 1 2x3, 3x4,
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.312 · `high`

$$
x_{5} = 6 -\frac{3}{2}x_{1} -^{1}
$$

- **原始转写:** `x5 = 6 -32x1 -1`
- **英文上下文:** 2x3, 3x4, x5 = 3 -x3 + x4,
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.312 · `high`

$$
c_{T}xx_{5} = = 3 6 - -x\frac{1}{3}_{3}x +_{3} - x_{4 4},
$$

- **原始转写:** `cTxx5 = = 3 6 - -x133x +3 - x44,`
- **英文上下文:** x5 = 6 -3 2x1 -1 3x4. 3ϵ1 + 4
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.312 · `high`

$$
c^{T}x = 2 + 2x_{1} -x_{3}.
$$

- **原始转写:** `cTx = 2 + 2x1 -x3.`
- **英文上下文:** tioned at the start. The word “program” was not yet used to mean computer code, but was a military term for a logistic plan or schedule. The fundamental fact on which the algorithm relies is that if an LP has a bounded
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.312 · `medium`

$$
(2, 2, 0, 0, 3)
$$

- **原始转写:** `(2, 2, 0, 0, 3)`
- **英文上下文:** solution (2, 2, 0, 0, 3), which is vertex C. Once more, we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. inequality · PDF p.312 · `high`

$$
x_{3}, x_{4} \ge 0,
$$

- **原始转写:** `x3, x4 ⩾0,`
- **英文上下文:** algorithm now stops because, as we require x3, x4 ⩾0,
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.312 · `high`

$$
(ϵ_{1}, ϵ_{2}, ϵ_{3})
$$

- **原始转写:** `(ϵ1, ϵ2, ϵ3)`
- **英文上下文:** (ϵ1, ϵ2, ϵ3), then the maximum value of cTx will change
- **转写说明:** clean mathematical typography

### F25. definition · PDF p.312 · `high`

$$
ϵ_{3 1} + 4
$$

- **原始转写:** `3ϵ1 + 4`
- **英文上下文:** 3x3 -4 3x4. 3ϵ2. The coefficient 1 3is called a “shadow
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.312 · `high`

$$
x = (x_{1}, x_{2}, x_{3}, x_{4}, x_{5}) = (0, 0, 2, 4, 5)
$$

- **原始转写:** `x = (x1, x2, x3, x4, x5) = (0, 0, 2, 4, 5)`
- **英文上下文:** Now that we have an overview, let us look at the details. Suppose that at step 0 we pick the BFS of In running the simplex algorithm the serious work ing to vertex O. At step 1 we wish to know whether
- **转写说明:** clean mathematical typography

### F27. matrix · PDF p.312 · `high`

$$
c_{T}xxxx\frac{3}{4}_{5} = = = = 2 4 5 x + - -_{1} + xx2 2x\frac{1}{1} - -x_{1} +_{2}.2x xx^{2},_{2}^{2},,
$$

- **原始转写:** `cTxxxx345 = = = = 2 4 5 x + - -1 + xx2 2x11 - -x1 +2.2x xx2,22,,`
- **英文上下文:** the matrix A, such as the fact that most of its entries are zero. The dictionary data is often held in a so-called able that is to be increased from 0. Starting at O, and depending on which of x1 and x2 we choose as the first
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.312 · `high`

$$
x_{3} = 0
$$

- **原始转写:** `x3 = 0`
- **英文上下文:** we cannot increase x2 beyond 1, at which point x3 = 0
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.312 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x_{4} = 3, x_{5} =
```

- **原始转写:** `x4 = 3, x5 =`
- **英文上下文:** and x4 = 3, x5 = 6. Increasing x2 as much as pos-
- **转写说明:** expression appears truncated

### F30. equation-or-identity · PDF p.312 · `high`

$$
x = (0, 1, 0, 3, 6)
$$

- **原始转写:** `x = (0, 1, 0, 3, 6)`
- **英文上下文:** x = (0, 1, 0, 3, 6), which is vertex B. Now we are ready
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.313 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(m = 2n
```

- **原始转写:** `(m = 2n`
- **英文上下文:** (m = 2n faces and diameter n), in which if the algo-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.311-313 · `medium`

**中文导读：** 这是“单纯形算法”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The last equation in the dictionary shows that we can increase the value of c T x by increasing either x 1 or x 2 from 0.

### T2. 理论陈述 · PDF p.311-313 · `medium`

**中文导读：** 这是“单纯形算法”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This shows that c T x can be increased by increasing x 1 from 0, but that x 1 can increase no further than 2 because at that point x 4 = 0.

### T3. 理论陈述 · PDF p.311-313 · `medium`

**中文导读：** 这是“单纯形算法”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The algorithm now stops because, as we require x 3, x 4 ⩾ 0, the bottom line of dictionary 3 proves that c T x ⩽ 6 for all feasible x.

### T4. 猜想 · PDF p.311-313 · `high`

**中文导读：** 这是“单纯形算法”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The question of how many steps the simplex algorithm really needs is related to the famous Hirsch conjecture : that for any bounded n -dimensional polytope with m faces, the diameter (defined as the maximum number of edges on the shortest edge-traversing path between any two vertices) is at most m - n.

### T5. 理论陈述 · PDF p.311-313 · `medium`

**中文导读：** 这是“单纯形算法”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Moreover, Khachian (1979) proved (by analysis of the so-called ellipsoid algorithm) that linear programs can in principle be solved by an algorithm whose running time grows only polynomially in n.


## 数学概念清单

- **Richard Weber — Richard Weber** · PDF p.311
- **objective 函数 — objective function** · PDF p.311
- **基本 feasible 解 — basic feasible solutions** · PDF p.311
- **tableau — tableau** · PDF p.312
- **pivot — pivot** · PDF p.312
- **Hirsch con — Hirsch con-** · PDF p.312
- **jecture — jecture** · PDF p.312
- **ellipsoid 算法 — ellipsoid algorithm** · PDF p.313
- **线性规划与Extensions — Linear Programming and Extensions** · PDF p.313
- **Combinatorica — Combinatorica** · PDF p.313
- **Soviet 数学 Doklady — Soviet Mathematics Doklady** · PDF p.313
- **Inequalities III — Inequalities III** · PDF p.313
- **See — See** · PDF p.313
- **coefficient 1 3 — coefficient 1 3** · PDF p.311

## 展开的原书交叉引用

### R1. 对偶性 (III.19)

- **对应英文:** Duality
- **图谱节点:** `concept-duality`
- **出现次数:** 1
- **证据 PDF 页:** 311
> 原文在 PDF 第 311 页显式引用“对偶性（III.19）”。

### R2. 线性与非线性波、孤子 (III.49)

- **对应英文:** Linear and Nonlinear Waves and Solitons
- **图谱节点:** `concept-waves-solitons`
- **出现次数:** 1
- **证据 PDF 页:** 313
> 原文在 PDF 第 313 页显式引用“线性与非线性波、孤子（III.49）”。

### R3. 计算复杂性 (IV.20)

- **对应英文:** Computational Complexity
- **图谱节点:** `field-computational-complexity`
- **出现次数:** 1
- **证据 PDF 页:** 311
> 原文在 PDF 第 311 页显式引用“计算复杂性（IV.20）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
