---
id: section-field-harmonic-analysis-1-introduction-bd91022
lang: cn
name: 引言
name_other: Introduction
name_cn: 引言
name_en: Introduction
kind: section
kind_label: 原文章节
branch: analysis
branch_name: 分析
summary: 本节围绕“引言”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“调和分析”以及分析知识体系中的位置。
summary_cn: 本节围绕“引言”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“调和分析”以及分析知识体系中的位置。
summary_en: Within “Harmonic Analysis,” this section introduces the setting, motivation, and vocabulary for “Introduction.”
  It is indexed as part of Analysis and connected to the source hierarchy and every explicit cross-reference detected in the
  book.
intuition: ''
objects:
- 性质
- quantitative
- uniformly bounded
- 一般 classes
- 平方 integrable
- Sobolev embedding 定理
- Airy 函数
- station的原理
- ary 相
- quantitative 界
- 如何
- smallest
- sup norm
- norm
- real-vari
- able 调和分析
- 抽象 harmonic
- 分析
- both
- 与
- interpolation
- 映射
- 算子
- 微分
- inte
- gration
- pointwise product
- convolution
- periodic
- Young’s inequality
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？
section: IV.11 §1
book_page: 448
book_page_end: 451
pdf_page: 471
pdf_page_end: 474
author: Terence Tao
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#fb7185'
keywords:
- 引言
- Introduction
- IV.11 §1
- 调和分析
- Harmonic Analysis
- 性质
- quantitative
- uniformly bounded
- 一般 classes
- 平方 integrable
- Sobolev embedding 定理
- Airy 函数
- station的原理
- ary 相
- quantitative 界
- 如何
- smallest
- sup norm
- norm
- real-vari
- able 调和分析
- 抽象 harmonic
- 分析
- both
- 与
- interpolation
- 映射
- 算子
- 微分
- inte
- gration
- pointwise product
- convolution
- periodic
- Young’s inequality
- trigonometric 多项式
- compactly supported
- 无限
- absolutely
- integrable
- Fourier coef
- ficients
- Dirichlet summation
source_synopsis_en: ''
outline: []
parent: field-harmonic-analysis
parent_article: field-harmonic-analysis
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2f22ae8004636cd81dd9dfd3e675e79491463b9c0bc61bd3da5eaf209e355b37
source_character_count: 13199
content_path: cn/analysis/section-field-harmonic-analysis-1-introduction-bd91022.md
relations:
- target: field-harmonic-analysis
  type: belongs_to
  label: 归属
  note: “引言”是“调和分析”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 472
  count: 1
  evidence_en:
  - iar functions such as polynomials, exponential functions [III.25], and trigonometric functions [III.92]). In such cases,
    how does one think about a function? The
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 473
  count: 1
  evidence_en:
  - A less intuitive, but particularly important, example is the fourier transform [III.27]. This takes f to a function f
    ˆ , given by the formula
- target: concept-function-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“函数空间（III.29）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 472
  count: 1
  evidence_en:
  - classes of functions than with individual functions. (See also function spaces [III.29].) This approach can in fact be
    useful even when one
- target: section-core-axiom-2-2-functions-2e3888a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“Functions（I.2 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 471
  count: 1
  evidence_en:
  - Much of analysis tends to revolve around the study of general classes of functions [I.2 §2.2] and operators [III.50].
    The functions are often real-valued or complex-
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 472
  count: 1
  evidence_en:
  - are important because they can be analyzed using the theory of hilbert spaces [III.37]. A typical question in harmonic
    analysis might then
- target: result-inequalities
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“不等式（V.19）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 473
  - 474
  count: 2
  evidence_en:
  - if | f (x) | ⩽ M , then | f(x) | 2 ⩽ M | f(x) | . This inequality is a special case of hölder’s inequality [V.19], which
    is one of the fundamental inequalities in harmonic
  - just writes out the definition of f ∗ g(x) and applies the cauchy-schwarz inequality [V.19]. As a consequence, one can
    draw the qualitative conclusion that
- target: concept-linear-operators
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“线性算子及其性质（III.50）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 471
  count: 1
  evidence_en:
  - general classes of functions [I.2 §2.2] and operators [III.50]. The functions are often real-valued or complexvalued,
    but may take values in other sets, such as a
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“Manifolds and Differential Geometry（I.3 §6.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 471
  count: 1
  evidence_en:
  - valued, but may take values in other sets, such as a vector space [I.3 §2.3] or a manifold [I.3 §6.9]. An operator is
    itself a function, but at a “second level,”
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 472
  count: 1
  evidence_en:
  - most of the other qualitative properties mentioned above can be quantified by a variety of norms [III.62],
- target: field-partial-differential-equations
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“偏微分方程（IV.12）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 472
  count: 1
  evidence_en:
  - of fundamental importance in the analysis of partial differential equations [IV.12].) If so, what are the precise bounds
    one can obtain? That is, given the inte-
- target: concept-special-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“特殊函数（III.85）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 472
  count: 1
  evidence_en:
  - 'In many cases one deals primarily with special functions [III.85]: polynomials, exponentials, trigonometric functions,
    and other very concrete and explicitly'
- target: concept-transforms
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“变换（III.91）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 473
  count: 1
  evidence_en:
  - referred to as an operator . (In some contexts it is also called a transform [III.91].) Operators may seem like fairly
    complicated mathematical objects—their inputs
- target: concept-trigonometric-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“三角函数（III.92）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 472
  count: 1
  evidence_en:
  - iar functions such as polynomials, exponential functions [III.25], and trigonometric functions [III.92]). In such cases,
    how does one think about a function? The
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“引言”显式引用“Vector Spaces（I.3 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 471
  count: 1
  evidence_en:
  - valued, but may take values in other sets, such as a vector space [I.3 §2.3] or a manifold [I.3 §6.9]. An operator is
    itself a function, but at a “second level,”
math_content_version: 0.5.0
source_catalog_id: section-field-harmonic-analysis-1-introduction-bd91022
definition_count: 6
theory_statement_count: 9
formula_count: 32
concept_marker_count: 38
expanded_reference_count: 14
formula_confidence:
  high: 22
  low: 5
  medium: 5
---

# 引言

> English: **Introduction**

## 概览

本节围绕“引言”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“调和分析”以及分析知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**分析**
- 原书位置：**IV.11 §1**
- 书中页码：**448**
- PDF 页码：**471**
- 作者：**Terence Tao**
- 所属文章：**调和分析** / Harmonic Analysis

## 核心问题

- 极限是否存在？
- 误差能否被控制？
- 函数或算子的谱揭示什么？

## 直接联系

- **归属** → **调和分析**：“引言”是“调和分析”之下的原文章节节点。
- **书内交叉引用** → **指数函数与对数函数**：原书在“引言”中显式指向“指数函数与对数函数”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“引言”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **函数空间**：原书在“引言”中显式指向“函数空间”（聚合 1 次）。
- **书内交叉引用** → **函数**：原书在“引言”中显式指向“函数”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“引言”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **不等式**：原书在“引言”中显式指向“不等式”（聚合 2 次）。
- **书内交叉引用** → **线性算子及其性质**：原书在“引言”中显式指向“线性算子及其性质”（聚合 1 次）。
- **书内交叉引用** → **流形与微分几何**：原书在“引言”中显式指向“流形与微分几何”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“引言”中显式指向“赋范空间与巴拿赫空间”（聚合 1 次）。
- **书内交叉引用** → **偏微分方程**：原书在“引言”中显式指向“偏微分方程”（聚合 1 次）。
- **书内交叉引用** → **特殊函数**：原书在“引言”中显式指向“特殊函数”（聚合 1 次）。
- **书内交叉引用** → **变换**：原书在“引言”中显式指向“变换”（聚合 1 次）。
- **书内交叉引用** → **三角函数**：原书在“引言”中显式指向“三角函数”（聚合 1 次）。
- **书内交叉引用** → **向量空间**：原书在“引言”中显式指向“向量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Introduction：完整数学理论卡

> English: **Introduction**

## 来源与覆盖

- **原书位置:** IV.11 §1
- **数学分支:** analysis
- **定义陈述:** 6
- **理论陈述:** 9
- **公式:** 32
- **概念标记:** 38
- **显式引用:** 14

## 严谨定义与定义性陈述

### D1. uniformly bounded

- **英文术语:** uniformly bounded
- **证据位置:** PDF p.471-474; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“uniformly bounded”： there is some real number M such that | f (x) | ⩽ M for every x 。

**原文严谨表述：**

> First, a function is said to be uniformly bounded if there is some real number M such that | f (x) | ⩽ M for every x.

### D2. uniformly bounded

- **英文术语:** uniformly bounded
- **证据位置:** PDF p.471-474; confidence `medium`

**中文结构化表述：** “uniformly bounded”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It can often be useful to know that two functions f and g are “uniformly close,” which means that their difference f - g is uniformly bounded with a small bound M.

### D3. 平方 integrable

- **英文术语:** square integrable
- **证据位置:** PDF p.471-474; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“平方 integrable”： the integral | f (x) | 2 d x is finite。

**原文严谨表述：**

> Second, a function is called square integrable if the integral | f (x) | 2 d x is finite.

### D4. smallest

- **英文术语:** smallest
- **证据位置:** PDF p.471-474; confidence `medium`

**中文结构化表述：** “smallest”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> That is, what is the smallest M ⩾ 0 such that | f(x) | ⩽ M for all (or almost all) x ∈ R; this number is known as the sup norm or L ∞ -norm of f, and is denoted ∥ f ∥ L ∞.

### D5. convolution

- **英文术语:** convolution
- **证据位置:** PDF p.471-474; confidence `high`

**中文结构化表述：** “convolution”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The convolution, denoted f ∗ g, is defined as follows: ∞ f(y)g(x - y) d y. f ∗ g(x) = -∞ This is just a very small sample of interesting operators that one might look at.

### D6. 与

- **英文术语:** and
- **证据位置:** PDF p.471-474; confidence `medium`

**中文结构化表述：** “与”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (The second condition means that f ˜ takes the value zero everywhere outside some interval [- M, M].) Given any two functions f and g in L 2, let f ˜ and ˜ g be approximations of this kind.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. inequality · PDF p.472 · `high`

$$
|f (x)| \le M
$$

- **原始转写:** `|f (x)| ⩽M`
- **英文上下文:** M such that |f (x)| ⩽M for every x. It can often be
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.472 · `high`

$$
|f (x)|^{2}
$$

- **原始转写:** `|f (x)|2`
- **英文上下文:** |f (x)|2dx is finite. The square integrable functions
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.472 · `high`

$$
f :\mathbb{R}^{n} \to \mathbb{R}
$$

- **原始转写:** `f : Rn→R`
- **英文上下文:** be the following: if a function f : Rn→R is square
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.472 · `high`

$$
Ai(x) =_{-\infty}^{(x\xi + \xi 3 )} d\xi.
$$

- **原始转写:** `Ai(x) =-∞(xξ+ξ3)dξ.`
- **英文上下文:** here. ∞ |f(x)|2dx)1/2; more generally |f(x)|pdx)1/p. Similarly,
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.472 · `high`

$$
|f |^{2}
$$

- **原始转写:** `|f |2`
- **英文上下文:** grals of |f |2and |(∇f)i|2, what can you say about the
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.472 · `high`

$$
|(\nabla f)_{i}|^{2}
$$

- **原始转写:** `|(∇f)i|2`
- **英文上下文:** grals of |f |2and |(∇f)i|2, what can you say about the
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.472 · `high`

$$
x \to \pm \infty
$$

- **原始转写:** `x →±∞`
- **英文上下文:** integral goes to zero as x →±∞, it is easiest to proceed
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.472 · `high`

$$
x \to +\infty,
$$

- **原始转写:** `x →+∞,`
- **英文上下文:** function decays almost exponentially fast as x →+∞,
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.472 · `high`

$$
x \to -\infty.
$$

- **原始转写:** `x →-∞.`
- **英文上下文:** but only polynomially fast as x →-∞.
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.472 · `high`

$$
∥f∥_{L \infty}
$$

- **原始转写:** `∥f∥L∞`
- **英文上下文:** is denoted ∥f∥L∞. Or instead of assuming that f is
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.472 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f(x)|^{2}dx)^{1 / 2}
```

- **原始转写:** `|f(x)|2dx)1/2`
- **英文上下文:** Ai(x) = -∞ |f(x)|pdx)1/p. Similarly,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. equation-or-identity · PDF p.472 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L^{2}-norm ∥f∥_{L 2} = (
```

- **原始转写:** `L2-norm ∥f∥L2 = (`
- **英文上下文:** square integrable one can quantify this by introducing able harmonic analysis. There is another field called abstract harmonic analysis, which is primarily concerned with how realor complexvalued functions (often on very general domains) can be studied using
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. inequality · PDF p.472 · `high`

$$
< p < \infty
$$

- **原始转写:** `< p < ∞`
- **英文上下文:** one can quantify pth-power integrability for 0 < p < ∞
- **转写说明:** clean mathematical typography

### F14. transform · PDF p.472 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L^{p}-norm ∥f∥_{L p} = (
```

- **原始转写:** `Lp-norm ∥f∥Lp = (`
- **英文上下文:** one can quantify pth-power integrability for 0 < p < ∞ symmetries such as translations or rotations (for instance, via the Fourier transform and its relatives); this field is of course related to real-variable harmonic analysis, but is perhaps closer in spirit to rep-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. mathematical-expression · PDF p.472 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f(x)|^{p} dx)^{1 /p}
```

- **原始转写:** `|f(x)|pdx)1/p`
- **英文上下文:** -∞ |f(x)|2dx)1/2; more generally
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F16. transform · PDF p.473 · `high`

$$
F(x) =_{-\infty} f(y) dy.
$$

- **原始转写:** `F(x) =-∞f(y) dy.`
- **英文上下文:** by the formula x A less intuitive, but particularly important, example is the fourier transform [III.27]. This takes f to a
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.473 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f(x)|
```

- **原始转写:** `|f(x)|`
- **英文上下文:** |f(x)| dx, its L1-norm, may well be quite small.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. equation-or-identity · PDF p.473 · `high`

$$
f(x)^ =_{-\infty} e^{- 2 \pi i xy} f(y) dy.
$$

- **原始转写:** `f(x)^ =-∞e-2πixyf(y) dy.`
- **英文上下文:** function f^, given by the formula ∞ It is also of interest to consider operators that take two or more inputs. Two particularly common exam-
- **转写说明:** clean mathematical typography

### F19. definition · PDF p.473 · `high`

$$
(f g)(x) = f(x)g(x).
$$

- **原始转写:** `(f g)(x) = f(x)g(x).`
- **英文上下文:** g are two functions, then their pointwise product f g is defined in the obvious way: The convolution, denoted f ∗g, is defined as follows: ∞
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.473 · `high`

$$
f \ast g(x) =_{-\infty}
$$

- **原始转写:** `f ∗g(x) =-∞`
- **英文上下文:** ∞ f(y)g(x -y) dy. This is just a very small sample of interesting operators that one might look at. The original purpose of
- **转写说明:** clean mathematical typography

### F21. definition · PDF p.473 · `medium`

$$
f(y)g(x -y) dy.
$$

- **原始转写:** `f(y)g(x -y) dy.`
- **英文上下文:** The convolution, denoted f ∗g, is defined as follows: ∞ f ∗g(x) = -∞
- **转写说明:** fragment, residual prose, or long multi-line expression

### F22. inequality · PDF p.473 · `high`

$$
∥f∥_{L 2} \le ∥f∥\frac{1}{L}\frac{/}{1} ∥^{2}f∥\frac{1}{L}\frac{/}{\infty}^{2},
$$

- **原始转写:** `∥f∥L2 ⩽∥f∥1L/1 ∥2f∥1L/∞2,`
- **英文上下文:** the intermediate L2-norm. More quantitatively, we have the inequality which follows easily from the trivial algebraic fact that if |f (x)| ⩽M, then |f(x)|2⩽M|f(x)|. This inequality
- **转写说明:** clean mathematical typography

### F23. inequality · PDF p.473 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f (x)| \le M, then |f(x)|^{2} \le M|f(x)|
```

- **原始转写:** `|f (x)| ⩽M, then |f(x)|2⩽M|f(x)|`
- **英文上下文:** L∞, which follows easily from the trivial algebraic fact that is a special case of hölder’s inequality [V.19], which is one of the fundamental inequalities in harmonic
- **转写说明:** clean mathematical typography

### F24. inequality · PDF p.474 · `high`

$$
∥f \ast g∥_{L \infty} \le ∥f∥_{L 2} ∥g∥_{L 2},
$$

- **原始转写:** `∥f ∗g∥L∞⩽∥f∥L2∥g∥L2,`
- **英文上下文:** inequality In this section, we shall consider functions f that are periodic with period 2π: that is, functions such that which is true for all f, g ∈L2. This result, which is a
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.474 · `high`

$$
f, g \in L^{2}
$$

- **原始转写:** `f, g ∈L2`
- **英文上下文:** which is true for all f, g ∈L2. This result, which is a
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.474 · `high`

$$
f(x +2\pi ) = f(x)
$$

- **原始转写:** `f(x +2π) = f(x)`
- **英文上下文:** f(x +2π) = f(x) for all x. An example of such a func-
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.474 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) = 3 +
```

- **原始转写:** `f(x) = 3 +`
- **英文上下文:** tion is f(x) = 3 + sin(x) -2 cos(3x). A function like
- **转写说明:** expression appears truncated

### F28. mathematical-expression · PDF p.474 · `medium`

$$
(3x)
$$

- **原始转写:** `(3x)`
- **英文上下文:** tion is f(x) = 3 + sin(x) -2 cos(3x). A function like
- **转写说明:** fragment, residual prose, or long multi-line expression

### F29. definition · PDF p.474 · `medium`

$$
f \ast g(x)
$$

- **原始转写:** `f ∗g(x)`
- **英文上下文:** just writes out the definition of f ∗g(x) and applies
- **转写说明:** fragment, residual prose, or long multi-line expression

### F30. inequality · PDF p.474 · `high`

$$
(c_{n} : -N \le n \le N)
$$

- **原始转写:** `(cn : -N ⩽n ⩽N)`
- **英文上下文:** ficients (cn : -N ⩽n ⩽N). If we know that f can
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.474 · `medium`

$$
[-M, M]
$$

- **原始转写:** `[-M, M]`
- **英文上下文:** val [-M, M].) Given any two functions f and g in L2, let
- **转写说明:** fragment, residual prose, or long multi-line expression

### F32. equation-or-identity · PDF p.474 · `high`

$$
f \ast g -f˜ \ast g˜ = f \ast (g -g)˜ + (f -f)˜ \ast g.
$$

- **原始转写:** `f ∗g -f˜ ∗g˜ = f ∗(g -g)˜ + (f -f)˜ ∗g.`
- **英文上下文:** close to f ∗g in the L∞-norm, since functions—if, that is, we now allow infinite linear combinations. Suppose that f is a periodic function that is also continuous (or, more generally, that f is absolutely
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.471-474 · `high`

**中文导读：** 这是“Introduction”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The answer is yes when n = 1, and no, but only just, when n = 2; this is a special case of the Sobolev embedding theorem, which is of fundamental importance in the analysis of partial differential equations [IV.12].) If so, what are the precise bounds one can obtain?

### T2. 公式性陈述 · PDF p.471-474 · `medium`

**中文导读：** 这是“Introduction”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, in many mathematical contexts one has to deal with functions that are not given by an explicit formula.

### T3. 公式性陈述 · PDF p.471-474 · `medium`

**中文导读：** 这是“Introduction”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is another field called abstract harmonic analysis, which is primarily concerned with how realor complexvalued functions (often on very general domains) can be studied using symmetries such as translations or rotations (for instance, via the Fourier transform and its relatives); this field is of course related to real-variable harmonic analysis, but is perhaps closer in spirit to representation theory and functional analysis, and will not be discussed here. answer is to focus on its properties and see what can be deduced from them: even if the solution of a differential equation cannot be described by a useful formula, one may well be able to establish certain basic facts about it and be able to derive…

### T4. 公式性陈述 · PDF p.471-474 · `medium`

**中文导读：** 这是“Introduction”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (See also function spaces [III.29].) This approach can in fact be useful even when one is analyzing a single function that is very structured and has an explicit formula.

### T5. 公式性陈述 · PDF p.471-474 · `medium`

**中文导读：** 这是“Introduction”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is not always easy, or even possible, to exploit this structure and formula in a purely algebraic manner, and then one must rely (at least in part) on more analytical tools instead.

### T6. 理论陈述 · PDF p.471-474 · `medium`

**中文导读：** 这是“Introduction”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In this case, one can use a technique known as the principle of stationary phase to answer both these questions affirmatively, although there is the rather surprising fact that the Airy function decays almost exponentially fast as x →+∞, but only polynomially fast as x →-∞.

### T7. 公式性陈述 · PDF p.471-474 · `medium`

**中文导读：** 这是“Introduction”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This operator has a well-known (partial) inverse, integration, which takes f to the function F that is defined by the formula x f(y) d y.

### T8. 公式性陈述 · PDF p.471-474 · `medium`

**中文导读：** 这是“Introduction”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This takes f to a function f ˆ, given by the formula ∞ f(x) ˆ = e - 2 π i xy f(y) d y. -∞ It is also of interest to consider operators that take two or more inputs.

### T9. 理论陈述 · PDF p.471-474 · `medium`

**中文导读：** 这是“Introduction”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Next, one proves that every function in a much wider class can be approximated in a suitable sense by simple functions.


## 数学概念清单

- **性质 — properties** · PDF p.472
- **quantitative — quantitative** · PDF p.472
- **uniformly bounded — uniformly bounded** · PDF p.472
- **一般 classes — general classes** · PDF p.472
- **平方 integrable — square integrable** · PDF p.472
- **Sobolev embedding 定理 — Sobolev embedding theorem** · PDF p.472
- **Airy 函数 — Airy function** · PDF p.472
- **station的原理 — principle of station-** · PDF p.472
- **ary 相 — ary phase** · PDF p.472
- **quantitative 界 — quantitative bounds** · PDF p.472
- **如何 — how** · PDF p.472
- **smallest — smallest** · PDF p.472
- **sup norm — sup norm** · PDF p.472
- **norm — -norm** · PDF p.472
- **real-vari — real-vari-** · PDF p.472
- **able 调和分析 — able harmonic analysis** · PDF p.472
- **抽象 harmonic — abstract harmonic** · PDF p.472
- **分析 — analysis** · PDF p.472
- **both — both** · PDF p.473
- **与 — and** · PDF p.473
- **interpolation — interpolation** · PDF p.473
- **映射 — maps** · PDF p.473
- **算子 — operator** · PDF p.473
- **微分 — differentiation** · PDF p.473
- **inte — inte-** · PDF p.473
- **gration — gration** · PDF p.473
- **pointwise product — pointwise product** · PDF p.473
- **convolution — convolution** · PDF p.473
- **periodic — periodic** · PDF p.474
- **Young’s inequality — Young’s inequality** · PDF p.474
- **trigonometric 多项式 — trigonometric polynomial** · PDF p.474
- **compactly supported — compactly supported** · PDF p.474
- **无限 — infinite** · PDF p.474
- **absolutely — absolutely** · PDF p.474
- **integrable — integrable** · PDF p.474
- **Fourier coef — Fourier coef-** · PDF p.474
- **ficients — ficients** · PDF p.474
- **Dirichlet summation — Dirichlet summation** · PDF p.474

## 展开的原书交叉引用

### R1. 不等式 (V.19)

- **对应英文:** Inequalities
- **图谱节点:** `result-inequalities`
- **出现次数:** 2
- **证据 PDF 页:** 473, 474
> 原文在 PDF 第 473 页显式引用“不等式（V.19）”。
> 原文在 PDF 第 474 页显式引用“不等式（V.19）”。

### R2. Functions (I.2 §2.2)

- **对应英文:** Functions
- **图谱节点:** `section-core-axiom-2-2-functions-2e3888a`
- **出现次数:** 1
- **证据 PDF 页:** 471
> 原文在 PDF 第 471 页显式引用“Functions（I.2 §2.2）”。

### R3. Vector Spaces (I.3 §2.3)

- **对应英文:** Vector Spaces
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **出现次数:** 1
- **证据 PDF 页:** 471
> 原文在 PDF 第 471 页显式引用“Vector Spaces（I.3 §2.3）”。

### R4. Manifolds and Differential Geometry (I.3 §6.9)

- **对应英文:** Manifolds and Differential Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-9-manifolds-and-differential-geometry-43c7fd5`
- **出现次数:** 1
- **证据 PDF 页:** 471
> 原文在 PDF 第 471 页显式引用“Manifolds and Differential Geometry（I.3 §6.9）”。

### R5. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 472
> 原文在 PDF 第 472 页显式引用“指数函数与对数函数（III.25）”。

### R6. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 473
> 原文在 PDF 第 473 页显式引用“傅里叶变换（III.27）”。

### R7. 函数空间 (III.29)

- **对应英文:** Function Spaces
- **图谱节点:** `concept-function-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 472
> 原文在 PDF 第 472 页显式引用“函数空间（III.29）”。

### R8. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 472
> 原文在 PDF 第 472 页显式引用“希尔伯特空间（III.37）”。

### R9. 线性算子及其性质 (III.50)

- **对应英文:** Linear Operators and Their Properties
- **图谱节点:** `concept-linear-operators`
- **出现次数:** 1
- **证据 PDF 页:** 471
> 原文在 PDF 第 471 页显式引用“线性算子及其性质（III.50）”。

### R10. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 472
> 原文在 PDF 第 472 页显式引用“赋范空间与巴拿赫空间（III.62）”。

### R11. 特殊函数 (III.85)

- **对应英文:** Special Functions
- **图谱节点:** `concept-special-functions`
- **出现次数:** 1
- **证据 PDF 页:** 472
> 原文在 PDF 第 472 页显式引用“特殊函数（III.85）”。

### R12. 变换 (III.91)

- **对应英文:** Transforms
- **图谱节点:** `concept-transforms`
- **出现次数:** 1
- **证据 PDF 页:** 473
> 原文在 PDF 第 473 页显式引用“变换（III.91）”。

### R13. 三角函数 (III.92)

- **对应英文:** Trigonometric Functions
- **图谱节点:** `concept-trigonometric-functions`
- **出现次数:** 1
- **证据 PDF 页:** 472
> 原文在 PDF 第 472 页显式引用“三角函数（III.92）”。

### R14. 偏微分方程 (IV.12)

- **对应英文:** Partial Differential Equations
- **图谱节点:** `field-partial-differential-equations`
- **出现次数:** 1
- **证据 PDF 页:** 472
> 原文在 PDF 第 472 页显式引用“偏微分方程（IV.12）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
