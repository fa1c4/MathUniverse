---
id: section-concept-function-spaces-2-examples-of-function-spaces-1a5c70e
lang: cn
name: 函数空间的例子
name_other: Examples of Function Spaces
name_cn: 函数空间的例子
name_en: Examples of Function Spaces
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“函数空间的例子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“函数空间”以及分析知识体系中的位置。
summary_cn: 本节围绕“函数空间的例子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“函数空间”以及分析知识体系中的位置。
summary_en: Within “Function Spaces,” this section organizes representative examples and shows what they reveal for “Examples
  of Function Spaces.” It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- norm
- supremum norm
- essential supre
- mum
- Banach
- 代数
- unitary 变换
- Sobolev norms
- 与
- Sobolev 空间
- Lipschitz-continuous
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: III.29 §2
book_page: 210
book_page_end: 212
pdf_page: 233
pdf_page_end: 235
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb7185'
keywords:
- 函数空间的例子
- Examples of Function Spaces
- III.29 §2
- 函数空间
- Function Spaces
- norm
- supremum norm
- essential supre
- mum
- Banach
- 代数
- unitary 变换
- Sobolev norms
- 与
- Sobolev 空间
- Lipschitz-continuous
source_synopsis_en: ''
outline: []
parent: concept-function-spaces
parent_article: concept-function-spaces
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: beee0cd0ef4c7843614f13cb440923864642de30bc9ffe598663fe5b5fb5ea52
source_character_count: 5503
content_path: cn/analysis/section-concept-function-spaces-2-examples-of-function-spaces-1a5c70e.md
relations:
- target: concept-function-spaces
  type: belongs_to
  label: 归属
  note: “函数空间的例子”是“函数空间”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-compactness
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间的例子”显式引用“紧致性与紧化（III.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - associated with very rough functions. Continuous functions on a compact [III.9] interval such as [ - 1 , 1 ] are bounded,
    so the most natural norm to place on this
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间的例子”显式引用“连续性（I.3 §5.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - This space consists of all continuous functions [I.3 §5.2] from [ - 1 , 1 ] to R , and is sometimes denoted C[ - 1 , 1
    ] . Continuous functions are regular enough to
- target: concept-distributions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间的例子”显式引用“广义函数（III.18）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - be k times differentiable in the usual sense, but in the weaker sense of distributions [III.18]. For instance, the function
    f(x) = | x | is not differentiable at zero,
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“函数空间的例子”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 234
  count: 1
  evidence_en:
  - 'Particularly important among these norms is the L 2 -norm, since L 2 [ - 1 , 1 ] is a hilbert space [III.37]. This space
    is exceptionally rich in symmetries: there'
math_content_version: 0.5.0
source_catalog_id: section-concept-function-spaces-2-examples-of-function-spaces-1a5c70e
definition_count: 6
theory_statement_count: 0
formula_count: 30
concept_marker_count: 11
expanded_reference_count: 4
formula_confidence:
  medium: 4
  high: 25
  low: 1
---

# 函数空间的例子

> English: **Examples of Function Spaces**

## 概览

本节围绕“函数空间的例子”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“函数空间”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**III.29 §2**
- 书中页码：**210**
- PDF 页码：**233**
- 作者：**Terence Tao**
- 所属文章：**函数空间** / Function Spaces

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **函数空间**：“函数空间的例子”是“函数空间”之下的原文章节节点。
- **书内交叉引用** → **紧致性与紧化**：原书在“函数空间的例子”中显式指向“紧致性与紧化”（聚合 1 次）。
- **书内交叉引用** → **连续性**：原书在“函数空间的例子”中显式指向“连续性”（聚合 1 次）。
- **书内交叉引用** → **广义函数**：原书在“函数空间的例子”中显式指向“广义函数”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“函数空间的例子”中显式指向“希尔伯特空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Examples of Function Spaces：完整数学理论卡

> English: **Examples of Function Spaces**

## 来源与覆盖

- **原书位置:** III.29 §2
- **数学分支:** analysis
- **定义陈述:** 6
- **理论陈述:** 0
- **公式:** 30
- **概念标记:** 11
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. 与

- **英文术语:** and
- **证据位置:** PDF p.233-235; confidence `medium`

**中文结构化表述：** “与”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Function Spaces C 0 [- 1, 1] 2.1 This space consists of all continuous functions [I.3 §5.2] from [- 1, 1] to R, and is sometimes denoted C[- 1, 1].

### D2. supremum norm

- **英文术语:** supremum norm
- **证据位置:** PDF p.233-235; confidence `high`

**中文结构化表述：** supremum norm 的充要条件为：∥ f n - f ∥ ∞ tends to 0 as n tends to ∞ 。

**原文严谨表述：**

> (Formally, it is defined to be sup {| f(x) | : x ∈ [- 1, 1]}, but for continuous functions on [- 1, 1] the two definitions are equivalent.) The supremum norm is the norm associated with uniform convergence: a sequence f 1, f 2,... converges uniformly to f if and only if ∥ f n - f ∥ ∞ tends to 0 as n tends to ∞.

### D3. norm

- **英文术语:** norm
- **证据位置:** PDF p.233-235; confidence `high`

**中文结构化表述：** “norm”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Instead, the right norm here is the C 1 - norm ∥ f ∥ C 1 [- 1, 1], which is defined to be ∥ f ∥ ∞ + ∥ f ′ ∥ ∞.

### D4. Definition 4

- **英文术语:** Definition 4
- **证据位置:** PDF p.233-235; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> However, this means that if there is a tiny set of x for which | f(x) | is very large, then ∥ f ∥ ∞ is very large, even if a typical value of | f(x) | is much smaller.

### D5. norm

- **英文术语:** norm
- **证据位置:** PDF p.233-235; confidence `medium`

**中文结构化表述：** “norm”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The norm ∥ f ∥ ∞ of a measurable function f is its essential supremum : roughly speaking this means the largest value of | f(x) | if you ignore sets of measure zero.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.233-235; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The space L ∞ [- 1, 1] consists of those measurable functions f for which ∥ f ∥ ∞ is finite.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.233 · `medium`

$$
[-1, 1] to\mathbb{R}.
$$

- **原始转写:** `[-1, 1] to R.`
- **英文上下文:** We now present a sample of commonly used function spaces. For simplicity we shall consider only spaces of 1. The more smoothly a function varies, the more “regular” it is considered to be.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.234 · `high`

$$
C^{0}[-1, 1]
$$

- **原始转写:** `C0[-1, 1]`
- **英文上下文:** III.29. Function Spaces of x for which |f(x)| is very large, then ∥f∥∞is very 2.1
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.234 · `high`

$$
∥f∥_{\infty}
$$

- **原始转写:** `∥f∥∞`
- **英文上下文:** of x for which |f(x)| is very large, then ∥f∥∞is very
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.234 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f(x)|
```

- **原始转写:** `|f(x)|`
- **英文上下文:** of x for which |f(x)| is very large, then ∥f∥∞is very
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.234 · `medium`

$$
[-1, 1]
$$

- **原始转写:** `[-1, 1]`
- **英文上下文:** [I.3 §5.2] from [-1, 1] to R, and is sometimes denoted
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.234 · `medium`

$$
C[-1, 1]
$$

- **原始转写:** `C[-1, 1]`
- **英文上下文:** C[-1, 1]. Continuous functions are regular enough to
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.234 · `high`

$$
∥f∥_{p} = |f(x)|^{p} dx^{1 /p}
$$

- **原始转写:** `∥f∥p =|f(x)|pdx1/p`
- **英文上下文:** the space of Lipschitz-continuous functions). We need [-1, 1]. However, this means that if there is a tiny set -1 The Sobolev Spaces Wk,p[-1, 1]
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.234 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le p < \infty
```

- **原始转写:** `⩽p < ∞`
- **英文上下文:** This is defined for 1 ⩽p < ∞and for any measurable f.
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.234 · `high`

$$
L^{p}[-1, 1]
$$

- **原始转写:** `Lp[-1, 1]`
- **英文上下文:** The function space Lp[-1, 1] is the class of measurable
- **转写说明:** clean mathematical typography

### F10. definition · PDF p.234 · `high`

$$
{|f(x)| : x \in [-1, 1]}
$$

- **原始转写:** `{|f(x)| : x ∈[-1, 1]}`
- **英文上下文:** is the largest possible value of |f(x)|. (Formally, it is ∥f∥∞of a measurable function f is its essential supremum: roughly speaking this means the largest value of tinuous functions on [-1, 1] the two definitions are
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.234 · `high`

$$
L^{\infty} [-1, 1]
$$

- **原始转写:** `L∞[-1, 1]`
- **英文上下文:** ity. The space L∞[-1, 1] consists of those measurable
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.234 · `high`

$$
∥f_{n} -f∥_{\infty}
$$

- **原始转写:** `∥fn -f∥∞`
- **英文上下文:** formly to f if and only if ∥fn -f∥∞tends to 0 as n
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.234 · `high`

$$
L^{2}[-1, 1]
$$

- **原始转写:** `L2[-1, 1]`
- **英文上下文:** L2-norm, since L2[-1, 1] is a hilbert space [III.37].
- **转写说明:** clean mathematical typography

### F14. transform · PDF p.234 · `high`

$$
C^{1}[-1, 1]
$$

- **原始转写:** `C1[-1, 1]`
- **英文上下文:** L2-norm, since L2[-1, 1] is a hilbert space [III.37]. This space is exceptionally rich in symmetries: there 2.2 is a wide variety of unitary transformations, that is,
- **转写说明:** clean mathematical typography

### F15. definition · PDF p.234 · `high`

$$
f \in L^{2}[-1, 1].
$$

- **原始转写:** `f ∈L2[-1, 1].`
- **英文上下文:** invertible linear maps T defined on L2[-1, 1] such that ship than C0[-1, 1]: not only must a function f in C1[-1, 1] be continuous but it must also have a derivative that is continuous. The supremum norm here is
- **转写说明:** clean mathematical typography

### F16. definition · PDF p.234 · `high`

$$
∥Tf∥_{2} = ∥f∥_{2}
$$

- **原始转写:** `∥Tf∥2 = ∥f∥2`
- **英文上下文:** invertible linear maps T defined on L2[-1, 1] such that ship than C0[-1, 1]: not only must a function f in C1[-1, 1] be continuous but it must also have a derivative that is continuous. The supremum norm here is
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.234 · `high`

$$
W^{k,p} [-1, 1]
$$

- **原始转写:** `Wk,p[-1, 1]`
- **英文上下文:** The Sobolev Spaces Wk,p[-1, 1]
- **转写说明:** clean mathematical typography

### F18. definition · PDF p.234 · `high`

$$
∥f∥_{C 1 [ - 1, 1 ]}
$$

- **原始转写:** `∥f∥C1[-1,1]`
- **英文上下文:** norm here is the C1-norm ∥f∥C1[-1,1], which is defined
- **转写说明:** clean mathematical typography

### F19. definition · PDF p.234 · `high`

$$
∥f ∥_{\infty} + ∥f^{\\text{prime}}∥_{\infty}.
$$

- **原始转写:** `∥f ∥∞+ ∥f′∥∞.`
- **英文上下文:** norm here is the C1-norm ∥f∥C1[-1,1], which is defined be differentiable or even continuous. To incorporate such information one often turns to the Sobolev norms Notice that the C1-norm measures both the size of
- **转写说明:** clean mathematical typography

### F20. inequality · PDF p.234 · `high`

$$
∥f∥_{W k,p [ - 1, 1 ]}, defined \text{for} 1 \le p \le \infty \text{and} k \ge
$$

- **原始转写:** `∥f∥W k,p[-1,1], defined for 1 ⩽p ⩽∞and k ⩾`
- **英文上下文:** such information one often turns to the Sobolev norms Notice that the C1-norm measures both the size of a function and the size of its derivative. (Merely controlling the latter would be unsatisfactory, since it
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.234 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
∥f∥_{W k,p [ - 1 , 1 ]} =
```

- **原始转写:** `∥f∥W k,p[-1,1] =`
- **英文上下文:** djf. dxj p
- **转写说明:** expression appears truncated

### F22. equation-or-identity · PDF p.234 · `high`

$$
j=0
$$

- **原始转写:** `j=0`
- **英文上下文:** dxj p
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.234 · `high`

$$
C^{2}[-1, 1]
$$

- **原始转写:** `C2[-1, 1]`
- **英文上下文:** the space C2[-1, 1] of twice continuously differen-
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.234 · `high`

$$
C^{\infty} [-1, 1]
$$

- **原始转写:** `C∞[-1, 1]`
- **英文上下文:** space C∞[-1, 1] of infinitely differentiable functions.
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.234 · `high`

$$
C^{0,\alpha} [-1, 1]
$$

- **原始转写:** `C0,α[-1, 1]`
- **英文上下文:** such as C0,α[-1, 1], the space of α-Hölder continuous
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.234 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) = |x|
```

- **原始转写:** `f(x) = |x|`
- **英文上下文:** the function f(x) = |x| is not differentiable at zero,
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.234 · `high`

$$
f^{\\text{prime}}(x)
$$

- **原始转写:** `f′(x)`
- **英文上下文:** f′(x) which is -1 when x < 0 and +1 when x > 0.
- **转写说明:** clean mathematical typography

### F28. inequality · PDF p.234 · `high`

$$
x > 0.
$$

- **原始转写:** `x > 0.`
- **英文上下文:** f′(x) which is -1 when x < 0 and +1 when x > 0.
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.234 · `high`

$$
f^{\\text{prime}}(0)
$$

- **原始转写:** `f′(0)`
- **英文上下文:** measure zero, we do not need to specify f′(0)), and
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.234 · `high`

$$
W^{1, \infty} [-1, 1]
$$

- **原始转写:** `W1,∞[-1, 1]`
- **英文上下文:** therefore f lies in W1,∞[-1, 1] (which turns out to be
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **norm — norm** · PDF p.234
- **supremum norm — supremum norm** · PDF p.234
- **essential supre — essential supre-** · PDF p.234
- **mum — mum** · PDF p.234
- **Banach — Banach** · PDF p.234
- **代数 — algebra** · PDF p.234
- **unitary 变换 — unitary transformations** · PDF p.234
- **Sobolev norms — Sobolev norms** · PDF p.234
- **与 — and** · PDF p.234
- **Sobolev 空间 — Sobolev space** · PDF p.234
- **Lipschitz-continuous — Lipschitz-continuous** · PDF p.234

## 展开的原书交叉引用

### R1. 连续性 (I.3 §5.2)

- **对应英文:** Continuity
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-2-continuity-64b0827`
- **出现次数:** 1
- **证据 PDF 页:** 234
> 原文在 PDF 第 234 页显式引用“连续性（I.3 §5.2）”。

### R2. 广义函数 (III.18)

- **对应英文:** Distributions
- **图谱节点:** `concept-distributions`
- **出现次数:** 1
- **证据 PDF 页:** 234
> 原文在 PDF 第 234 页显式引用“广义函数（III.18）”。

### R3. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 234
> 原文在 PDF 第 234 页显式引用“希尔伯特空间（III.37）”。

### R4. 紧致性与紧化 (III.9)

- **对应英文:** Compactness and Compactification
- **图谱节点:** `concept-compactness`
- **出现次数:** 1
- **证据 PDF 页:** 234
> 原文在 PDF 第 234 页显式引用“紧致性与紧化（III.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
