---
id: section-article-ii-3-the-development-of-abstract-algebra-6-the-search-for-the-roots-of-algebraic-equations-79c37d0
lang: cn
name: 寻找代数方程的根
name_other: The Search for the Roots of Algebraic Equations
name_cn: 寻找代数方程的根
name_en: The Search for the Roots of Algebraic Equations
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“寻找代数方程的根”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“抽象代数的发展”以及代数知识体系中的位置。
summary_cn: 本节围绕“寻找代数方程的根”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“抽象代数的发展”以及代数知识体系中的位置。
summary_en: Within “The Development of Abstract Algebra,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Search for the Roots of Algebraic Equations.” It is indexed as part of Algebra and
  connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 一
- both
- 非
- solvable radicals
- were
- Disquisitiones
- Arithmeticae
- 显式
- calculating的算法
- assess
- 是否或非该方程曾经 solvable
- radical
- Journal des Mathématiques Pures et
- Appliquées
- Traité des Substitutions et des
- Équations Algébriques
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: II.3 §6
book_page: 101
book_page_end: 102
pdf_page: 124
pdf_page_end: 125
author: Karen Hunger Parshall
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 寻找代数方程的根
- The Search for the Roots of Algebraic Equations
- II.3 §6
- 抽象代数的发展
- The Development of Abstract Algebra
- 一
- both
- 非
- solvable radicals
- were
- Disquisitiones
- Arithmeticae
- 显式
- calculating的算法
- assess
- 是否或非该方程曾经 solvable
- radical
- Journal des Mathématiques Pures et
- Appliquées
- Traité des Substitutions et des
- Équations Algébriques
source_synopsis_en: ''
outline: []
parent: article-ii-3-the-development-of-abstract-algebra
parent_article: history-abstract-algebra
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: cd44bd0a7bbab92b48bf29d67bd5a1199a5c152baeb5fd53bd93b5380bc6c84e
source_character_count: 9784
content_path: cn/algebra/section-article-ii-3-the-development-of-abstract-algebra-6-the-search-for-the-roots-of-algebraic-equations-79c37d0.md
relations:
- target: history-abstract-algebra
  type: belongs_to
  label: 归属
  note: “寻找代数方程的根”是“抽象代数的发展”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-quintic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“寻找代数方程的根”显式引用“五次方程不可根式求解（V.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 124
  count: 1
  evidence_en:
  - fact, the quintic is not solvable by radicals. (See the insolubility of the quintic [V.21].) This negative result, however,
    still left open the questions of which
- target: concept-modular-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“寻找代数方程的根”显式引用“模算术（III.58）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 124
  count: 1
  evidence_en:
  - oped by Lagrange but also developed key concepts such as modular arithmetic [III.58] and the properties of the modular
    “worlds” Z p , for p a prime, and, more gen-
math_content_version: 0.5.0
source_catalog_id: section-article-ii-3-the-development-of-abstract-algebra-6-the-search-for-the-roots-of-algebraic-equations-79c37d0
definition_count: 1
theory_statement_count: 4
formula_count: 16
concept_marker_count: 16
expanded_reference_count: 2
formula_confidence:
  high: 9
  low: 6
  medium: 1
---

# 寻找代数方程的根

> English: **The Search for the Roots of Algebraic Equations**

## 概览

本节围绕“寻找代数方程的根”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“抽象代数的发展”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**II.3 §6**
- 书中页码：**101**
- PDF 页码：**124**
- 作者：**Karen Hunger Parshall**
- 所属文章：**抽象代数的发展** / The Development of Abstract Algebra

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **抽象代数的发展**：“寻找代数方程的根”是“抽象代数的发展”之下的原文章节节点。
- **书内交叉引用** → **五次方程不可根式求解**：原书在“寻找代数方程的根”中显式指向“五次方程不可根式求解”（聚合 1 次）。
- **书内交叉引用** → **模算术**：原书在“寻找代数方程的根”中显式指向“模算术”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Search for the Roots of Algebraic Equations：完整数学理论卡

> English: **The Search for the Roots of Algebraic Equations**

## 来源与覆盖

- **原书位置:** II.3 §6
- **数学分支:** algebra
- **定义陈述:** 1
- **理论陈述:** 4
- **公式:** 16
- **概念标记:** 16
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. radical

- **英文术语:** radical
- **证据位置:** PDF p.124-125; confidence `medium`

**中文结构化表述：** “radical”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call y a radical.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.124 · `high`

$$
x^{3}-1 = 0
$$

- **原始转写:** `x3-1 = 0`
- **英文上下文:** the particularly simple polynomial equations x3-1 = 0
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.124 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{4} -1 =
```

- **原始转写:** `x4-1 =`
- **英文上下文:** and x4-1 = 0, respectively. It was thus natural to
- **转写说明:** expression appears truncated

### F3. equation-or-identity · PDF p.124 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{n} -1 =
```

- **原始转写:** `xn-1 =`
- **英文上下文:** equation xn-1 = 0 and ask for what values n the
- **转写说明:** expression appears truncated

### F4. equation-or-identity · PDF p.124 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{3} + ax^{2} + bx + c =
```

- **原始转写:** `x3+ ax2+ bx + c =`
- **英文上下文:** cubic of the form x3+ ax2+ bx + c = 0 could always
- **转写说明:** expression appears truncated

### F5. equation-or-identity · PDF p.124 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{3} + px + q =
```

- **原始转写:** `x3+ px + q =`
- **英文上下文:** x3+ px + q = 0 and that the roots of this could be
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.124 · `high`

$$
x = u + v
$$

- **原始转写:** `x = u + v`
- **英文上下文:** written as x = u + v, where u3and v3are the roots
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.124 · `high`

$$
(x_{3 1} + \alpha x_{2} + \alpha ^{2}x_{3})
$$

- **原始转写:** `3(x1 + αx2 + α2x3)`
- **英文上下文:** he not only employed techniques similar to those develcould actually be written as u =1 oped by Lagrange but also developed key concepts such and v =1
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.124 · `high`

$$
v =^{1}
$$

- **原始转写:** `v =1`
- **英文上下文:** 3(x1 + αx2 + α2x3) oped by Lagrange but also developed key concepts such 3(x1+α2x2+αx3), for α a primitive cube root as modular arithmetic [III.58] and the properties of
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.124 · `high`

$$
(x_{3 1}+\alpha ^{2}x_{2}+\alpha x_{3})
$$

- **原始转写:** `3(x1+α2x2+αx3)`
- **英文上下文:** 3(x1+α2x2+αx3), for α a primitive cube root
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.124 · `high`

$$
n \in \mathbb{Z}^{+}
$$

- **原始转写:** `n ∈Z+`
- **英文上下文:** erally, Zn, for n ∈Z+, as well as the notion of a primi-
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.124 · `high`

$$
y = Ax_{1} + Bx_{2} + Cx_{3}
$$

- **原始转写:** `y = Ax1 + Bx2 + Cx3`
- **英文上下文:** starting with a linear expression y = Ax1 + Bx2 + Cx3
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.125 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x) =
```

- **原始转写:** `f (x) =`
- **英文上下文:** tion f (x) = 0 of degree n was reducible over its domain
- **转写说明:** expression appears truncated

### F13. equation-or-identity · PDF p.125 · `high`

$$
x^{2} + 1 = (x -r_{1})(x -r_{2})
$$

- **原始转写:** `x2+ 1 = (x -r1)(x -r2)`
- **英文上下文:** such that x2+ 1 = (x -r1)(x -r2)), it does factor
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.125 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + 1 = (x +
```

- **原始转写:** `x2+ 1 = (x +`
- **英文上下文:** √ -1)(x - -1). Thus, if we take all
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. mathematical-expression · PDF p.125 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-1)(x -
```

- **原始转写:** `-1)(x -`
- **英文上下文:** √ x2+ 1 = (x + -1). Thus, if we take all
- **转写说明:** fragment, residual prose, or long multi-line expression

### F16. equation-or-identity · PDF p.125 · `high`

$$
y^{n} = x
$$

- **原始转写:** `yn= x`
- **英文上下文:** stipulate that yn= x. We call y a radical. The set of
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.124-125 · `medium`

**中文导读：** 这是“The Search for the Roots of Algebraic Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Today’s high school student dutifully employs the quadratic formula to calculate the roots of seconddegree polynomials.

### T2. 公式性陈述 · PDF p.124-125 · `medium`

**中文导读：** 这是“The Search for the Roots of Algebraic Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To derive this formula, one transforms the given polynomial into one that can be solved more easily.

### T3. 公式性陈述 · PDF p.124-125 · `medium`

**中文导读：** 这是“The Search for the Roots of Algebraic Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> When there is such a formula, one says that the equation is solvable by radicals.

### T4. 公式性陈述 · PDF p.124-125 · `medium`

**中文导读：** 这是“The Search for the Roots of Algebraic Equations”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To put this question in equivalent algebraic terms: for which n is it possible to find a formula for the n th roots of unity that expresses them in terms of integers using the usual arithmetical operations and extraction of square (but not higher) roots?


## 数学概念清单

- **一 — one** · PDF p.124
- **both — both** · PDF p.124
- **非 — not** · PDF p.124
- **solvable radicals — solvable by radicals** · PDF p.124
- **were — were** · PDF p.124
- **Disquisitiones — Disquisitiones** · PDF p.124
- **Arithmeticae — Arithmeticae** · PDF p.124
- **显式 — explicit** · PDF p.125
- **calculating的算法 — algorithm for calculating** · PDF p.125
- **assess — assess** · PDF p.125
- **是否或非该方程曾经 solvable — whether or not that equation was solvable** · PDF p.125
- **radical — radical** · PDF p.125
- **Journal des Mathématiques Pures et — Journal des Mathématiques Pures et** · PDF p.125
- **Appliquées — Appliquées** · PDF p.125
- **Traité des Substitutions et des — Traité des Substitutions et des** · PDF p.125
- **Équations Algébriques — Équations Algébriques** · PDF p.125

## 展开的原书交叉引用

### R1. 模算术 (III.58)

- **对应英文:** Modular Arithmetic
- **图谱节点:** `concept-modular-arithmetic`
- **出现次数:** 1
- **证据 PDF 页:** 124
> 原文在 PDF 第 124 页显式引用“模算术（III.58）”。

### R2. 五次方程不可根式求解 (V.21)

- **对应英文:** The Insolubility of the Quintic
- **图谱节点:** `result-quintic`
- **出现次数:** 1
- **证据 PDF 页:** 124
> 原文在 PDF 第 124 页显式引用“五次方程不可根式求解（V.21）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
