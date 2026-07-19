---
id: section-concept-simplex-algorithm-1-linear-programming-4c4880f
lang: cn
name: 线性规划
name_other: Linear Programming
name_cn: 线性规划
name_en: Linear Programming
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“线性规划”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“线性规划”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。
summary_en: Within “The Simplex Algorithm,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Linear Programming.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- objective 函数
- 基本 feasible 解
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: III.84 §1
book_page: 288
book_page_end: 289
pdf_page: 311
pdf_page_end: 312
author: Richard Weber
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#8b5cf6'
keywords:
- 线性规划
- Linear Programming
- III.84 §1
- 单纯形算法
- The Simplex Algorithm
- objective 函数
- 基本 feasible 解
source_synopsis_en: ''
outline: []
parent: concept-simplex-algorithm
parent_article: concept-simplex-algorithm
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: e898e78cdb483dc35513d5928e57bc332175ca29c17bf9b567e1c26de31b1b53
source_character_count: 2896
content_path: cn/computation/section-concept-simplex-algorithm-1-linear-programming-4c4880f.md
relations:
- target: concept-simplex-algorithm
  type: belongs_to
  label: 归属
  note: “线性规划”是“单纯形算法”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-computational-complexity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“线性规划”显式引用“计算复杂性（IV.20）”，聚合 1 次。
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
  note: 原书从“线性规划”显式引用“对偶性（III.19）”，聚合 1 次。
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
math_content_version: 0.5.0
source_catalog_id: section-concept-simplex-algorithm-1-linear-programming-4c4880f
definition_count: 3
theory_statement_count: 0
formula_count: 14
concept_marker_count: 2
expanded_reference_count: 2
formula_confidence:
  high: 14
---

# 线性规划

> English: **Linear Programming**

## 概览

本节围绕“线性规划”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“单纯形算法”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**III.84 §1**
- 书中页码：**288**
- PDF 页码：**311**
- 作者：**Richard Weber**
- 所属文章：**单纯形算法** / Simplex Algorithm

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **单纯形算法**：“线性规划”是“单纯形算法”之下的原文章节节点。
- **书内交叉引用** → **计算复杂性**：原书在“线性规划”中显式指向“计算复杂性”（聚合 1 次）。
- **书内交叉引用** → **对偶性**：原书在“线性规划”中显式指向“对偶性”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Linear Programming：完整数学理论卡

> English: **Linear Programming**

## 来源与覆盖

- **原书位置:** III.84 §1
- **数学分支:** computation
- **定义陈述:** 3
- **理论陈述:** 0
- **公式:** 14
- **概念标记:** 2
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.311-312; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> In these problems, which are called linear programs, we are to maximize (or minimize) a linear function subject to linear constraints.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.311-312; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The input data of a linear program (LP) consists of two vectors b ∈ R m and c ∈ R n, and an m × n matrix A = (a ij).

### D3. 基本 feasible 解

- **英文术语:** basic feasible solutions
- **证据位置:** PDF p.311-312; confidence `medium`

**中文结构化表述：** “基本 feasible 解”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> These are called basic feasible solutions (BFSs), and correspond to the vertices of P marked O, B, C, D, E.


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


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **objective 函数 — objective function** · PDF p.311
- **基本 feasible 解 — basic feasible solutions** · PDF p.311

## 展开的原书交叉引用

### R1. 对偶性 (III.19)

- **对应英文:** Duality
- **图谱节点:** `concept-duality`
- **出现次数:** 1
- **证据 PDF 页:** 311
> 原文在 PDF 第 311 页显式引用“对偶性（III.19）”。

### R2. 计算复杂性 (IV.20)

- **对应英文:** Computational Complexity
- **图谱节点:** `field-computational-complexity`
- **出现次数:** 1
- **证据 PDF 页:** 311
> 原文在 PDF 第 311 页显式引用“计算复杂性（IV.20）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
