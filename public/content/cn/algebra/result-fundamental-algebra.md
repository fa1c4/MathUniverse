---
id: result-fundamental-algebra
lang: cn
name: 代数基本定理
name_other: Fundamental Theorem of Algebra
name_cn: 代数基本定理
name_en: Fundamental Theorem of Algebra
kind: theorem
kind_label: 定理
branch: algebra
branch_name: 代数
summary: 每个非常数复系数多项式在复数中都有根。
summary_cn: 每个非常数复系数多项式在复数中都有根。
summary_en: This result entry situates Fundamental Theorem of Algebra in its mathematical setting. It records whether the
  item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects:
- every
- prime 因子
- prime fac
- torization
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: V.13
book_page: 698
book_page_end: 699
pdf_page: 721
pdf_page_end: 722
author: null
status: 已证明
status_cn: 已证明
status_en: Proved
level: 3
value: 5.5
color: '#f472b6'
keywords:
- 代数基本定理
- Fundamental Theorem of Algebra
- V.13
- 代数
- Algebra
- every
- prime 因子
- prime fac
- torization
source_synopsis_en: This result entry situates Fundamental Theorem of Algebra in its mathematical setting. It records whether
  the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: bfb58cb5955a33455bb9195ed58e2d7924a4f674360568f9f7b808fc2ac0546c
source_character_count: null
content_path: cn/algebra/result-fundamental-algebra.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 代数基本定理主要属于代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: core-complex
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-galois-groups
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: core-polynomial
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: result-quintic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“代数基本定理”显式引用“五次方程不可根式求解（V.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 722
  count: 1
  evidence_en:
  - tem. However, owing to the insolubility of the quintic [V.21], not all polynomials can be dealt with in this way, and
    in order to prove the fundamental theorem of
- target: section-article-i-3-some-fundamental-mathematical-definitions-1-5-the-complex-numbers-7e0e4cc
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“代数基本定理”显式引用“The Complex Numbers（I.3 §1.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 721
  count: 1
  evidence_en:
  - Algebra The complex numbers [I.3 §1.5] can be thought of as what you obtain from the real numbers [I.3 §1.4] when
- target: section-article-i-3-some-fundamental-mathematical-definitions-1-4-the-real-numbers-6fecbdc
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“代数基本定理”显式引用“The Real Numbers（I.3 §1.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 721
  count: 1
  evidence_en:
  - The complex numbers [I.3 §1.5] can be thought of as what you obtain from the real numbers [I.3 §1.4] when you introduce
    a new number, denoted i, and stipulate
math_content_version: 0.5.0
source_catalog_id: result-fundamental-algebra
definition_count: 4
theory_statement_count: 7
formula_count: 17
concept_marker_count: 4
expanded_reference_count: 3
formula_confidence:
  low: 10
  high: 7
---

# 代数基本定理

> English: **Fundamental Theorem of Algebra**

## 概览

每个非常数复系数多项式在复数中都有根。

## 知识地图坐标

- 类型：**定理**
- 分支：**代数**
- 原书位置：**V.13**
- 书中页码：**698**
- PDF 页码：**721**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 直接联系

- **归属** → **代数**：代数基本定理主要属于代数。
- **定理/问题涉及** → **复数**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **伽罗瓦群**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **多项式**：该定理、猜想或问题直接涉及这一对象或分支。
- **书内交叉引用** → **五次方程不可根式求解**：原书在“代数基本定理”中显式指向“五次方程不可根式求解”（聚合 1 次）。
- **书内交叉引用** → **复数**：原书在“代数基本定理”中显式指向“复数”（聚合 1 次）。
- **书内交叉引用** → **实数**：原书在“代数基本定理”中显式指向“实数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 代数基本定理：完整数学理论卡

> English: **The Fundamental Theorem of Algebra**

## 来源与覆盖

- **原书位置:** V.13
- **数学分支:** algebra
- **定义陈述:** 4
- **理论陈述:** 7
- **公式:** 17
- **概念标记:** 4
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.721-722; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that any polynomial that can be solved by a formula involving d th roots and the usual arithmetical operations, which includes all polynomials of degree less than 5, can be solved in the complex number system.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.721-722; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Therefore, at some point the graph of P crosses the x -axis, which means that there is some x with P(x) = 0.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.721-722; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> But this means that the path traced out by P(r e i θ) does not go around zero at all.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.721-722; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This gives us the root we are looking for, since the path consists of points of the form P(r e i θ) and one of these points is 0.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.721 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} = -
```

- **原始转写:** `x2= -`
- **英文上下文:** that it is a solution of the equation x2= -1, or equiv-
- **转写说明:** expression appears truncated

### F2. mathematical-expression · PDF p.722 · `high`

$$
)^{\theta 4}, (r
$$

- **原始转写:** `θ)4, (r`
- **英文上下文:** value of θ, since (reiθ)4, (reiθ)2, and (reiθ) are all
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.722 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + 1 =
```

- **原始转写:** `x2+ 1 =`
- **英文上下文:** x2+ 1 = 0, we can solve all polynomial equations (even
- **转写说明:** expression appears truncated

### F4. equation-or-identity · PDF p.722 · `high`

$$
P(x) = x^{d} -u
$$

- **原始转写:** `P(x) = xd-u`
- **英文上下文:** have roots. For example, if P(x) = xd-u for some pos-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.722 · `high`

$$
r^{1 /d}
$$

- **原始转写:** `r1/d`
- **英文上下文:** the form reiθ, and then r1/deiθ/dwill be such a root.
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.722 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(x) = 3x^{7}-
```

- **原始转写:** `P(x) = 3x7-`
- **英文上下文:** roots of real polynomials. For example, if P(x) = 3x7-
- **转写说明:** expression appears truncated

### F7. mathematical-expression · PDF p.722 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
10x^{6} + x^{3} +
```

- **原始转写:** `10x6+ x3+`
- **英文上下文:** 10x6+ x3+ 1, then we know that P(x) is large and
- **转写说明:** expression appears truncated

### F8. equation-or-identity · PDF p.722 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(x) =
```

- **原始转写:** `P(x) =`
- **英文上下文:** x with P(x) = 0. Notice that this argument does not
- **转写说明:** expression appears truncated

### F9. mathematical-expression · PDF p.722 · `high`

$$
x^{4}+(x-3)^{2}
$$

- **原始转写:** `x4+(x-3)2`
- **英文上下文:** x4+x2-6x+9. This can be rewritten x4+(x-3)2, and
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.722 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{4}+x^{2}-6x+
```

- **原始转写:** `x4+x2-6x+`
- **英文上下文:** x4+x2-6x+9. This can be rewritten x4+(x-3)2, and
- **转写说明:** expression appears truncated

### F11. equation-or-identity · PDF p.722 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 2 \times 2 \times 3,
```

- **原始转写:** `= 2 × 2 × 3,`
- **英文上下文:** torization. To give a few examples: 12 = 2 × 2 × 3,
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.722 · `high`

$$
(x -3)^{2}
$$

- **原始转写:** `(x -3)2`
- **英文上下文:** since both x4and (x -3)2are nonnegative, and since
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.722 · `low`

$$
343 = 7 \times 7 \times
$$

- **原始转写:** `343 = 7 × 7 ×`
- **英文上下文:** 343 = 7 × 7 × 7, 4559 = 47 × 97, and 7187 is itself a
- **转写说明:** expression appears truncated

### F14. equation-or-identity · PDF p.722 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 47 \times
```

- **原始转写:** `= 47 ×`
- **英文上下文:** 343 = 7 × 7 × 7, 4559 = 47 × 97, and 7187 is itself a
- **转写说明:** expression appears truncated

### F15. equation-or-identity · PDF p.722 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)^{\theta 4} = r^{4}
```

- **原始转写:** `θ)4= r4`
- **英文上下文:** Now (reiθ)4= r4e4iθ, so the x4part of P(reiθ) traces
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F16. mathematical-expression · PDF p.722 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-^{\theta}3)^{2}
```

- **原始转写:** `θ-3)2`
- **英文上下文:** r is large enough, then the rest (that is, (reiθ-3)2) is so
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F17. equation-or-identity · PDF p.722 · `high`

$$
m = n/p.
$$

- **原始转写:** `m = n/p.`
- **英文上下文:** let p be the smallest prime factor of n and let m = n/p.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.721-722 · `high`

**中文导读：** 这是“代数基本定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The fundamental theorem of algebra is one of the best pieces V.14.

### T2. 定理 · PDF p.721-722 · `high`

**中文导读：** 这是“代数基本定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Fundamental Theorem of Arithmetic of evidence that the complex number system is, in fact, natural, and natural in a profound way.

### T3. 理论陈述 · PDF p.721-722 · `medium`

**中文导读：** 这是“代数基本定理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It states that, within the complex number system, every polynomial has a root.

### T4. 公式性陈述 · PDF p.721-722 · `medium`

**中文导读：** 这是“代数基本定理”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This means that any polynomial that can be solved by a formula involving d th roots and the usual arithmetical operations, which includes all polynomials of degree less than 5, can be solved in the complex number system.

### T5. 定理 · PDF p.721-722 · `high`

**中文导读：** 这是“代数基本定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, owing to the insolubility of the quintic [V.21], not all polynomials can be dealt with in this way, and in order to prove the fundamental theorem of algebra one must look for a less direct argument.

### T6. 定理 · PDF p.721-722 · `high`

**中文导读：** 这是“代数基本定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The fundamental theorem of algebra is usually attributed to gauss [VI.26], who proved it in 1799 in his doctoral thesis.

### T7. 定理 · PDF p.721-722 · `high`

**中文导读：** 这是“代数基本定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> V.14 The Fundamental Theorem of


## 数学概念清单

- **every — every** · PDF p.722
- **prime 因子 — prime factors** · PDF p.722
- **prime fac — prime fac-** · PDF p.722
- **torization — torization** · PDF p.722

## 展开的原书交叉引用

### R1. The Real Numbers (I.3 §1.4)

- **对应英文:** The Real Numbers
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-1-4-the-real-numbers-6fecbdc`
- **出现次数:** 1
- **证据 PDF 页:** 721
> 原文在 PDF 第 721 页显式引用“The Real Numbers（I.3 §1.4）”。

### R2. The Complex Numbers (I.3 §1.5)

- **对应英文:** The Complex Numbers
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-1-5-the-complex-numbers-7e0e4cc`
- **出现次数:** 1
- **证据 PDF 页:** 721
> 原文在 PDF 第 721 页显式引用“The Complex Numbers（I.3 §1.5）”。

### R3. 五次方程不可根式求解 (V.21)

- **对应英文:** The Insolubility of the Quintic
- **图谱节点:** `result-quintic`
- **出现次数:** 1
- **证据 PDF 页:** 722
> 原文在 PDF 第 722 页显式引用“五次方程不可根式求解（V.21）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
