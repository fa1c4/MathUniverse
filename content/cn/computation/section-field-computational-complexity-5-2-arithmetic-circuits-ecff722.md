---
id: section-field-computational-complexity-5-2-arithmetic-circuits-ecff722
lang: cn
name: 算术电路
name_other: Arithmetic Circuits
name_cn: 算术电路
name_en: Arithmetic Circuits
kind: section
kind_label: 原文章节
branch: computation
branch_name: 计算、算法与数值
summary: 本节围绕“算术电路”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_cn: 本节围绕“算术电路”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Arithmetic Circuits.” It is indexed as part of Computation, Algorithms & Numerics and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- fixed
- 显式
- degree
- univariate
- multivari
- ate
- Univariate 多项式
- If
- 是 bounded above power
- of
- then 整数因子分解具有 polynomial-size
- circuits
- Multivariate 多项式
- constant total degree
- 线性
- 非 polynomial-time reducible
- to
- projection
- 证明
- permanent
- 证明系统
- pigeon
- 洞原理
key_ideas: []
questions:
- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？
section: IV.20 §5.2
book_page: 589
book_page_end: 591
pdf_page: 612
pdf_page_end: 614
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 算术电路
- Arithmetic Circuits
- IV.20 §5.2
- 计算复杂性
- Computational Complexity
- fixed
- 显式
- degree
- univariate
- multivari
- ate
- Univariate 多项式
- If
- 是 bounded above power
- of
- then 整数因子分解具有 polynomial-size
- circuits
- Multivariate 多项式
- constant total degree
- 线性
- 非 polynomial-time reducible
- to
- projection
- 证明
- permanent
- 证明系统
- pigeon
- 洞原理
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-5-lower-bounds-94141b4
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2873d91520dea833e3f63c1d4333354252d9dc27387d4ac37689df7591c68d85
source_character_count: 10348
content_path: cn/computation/section-field-computational-complexity-5-2-arithmetic-circuits-ecff722.md
relations:
- target: section-field-computational-complexity-5-lower-bounds-94141b4
  type: belongs_to
  label: 归属
  note: “算术电路”是“下界”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-determinants
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算术电路”显式引用“行列式（III.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 613
  count: 1
  evidence_en:
  - as the symmetric polynomials and the determinant [III.15] (which can be regarded as a polynomial in the entries of the
    matrix). Establishing a stronger lower
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算术电路”显式引用“Fields（I.3 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
  evidence_en:
  - ical values, by which we mean values in Q or R or indeed in any field [I.3 §2.2]. If F is a field, then we can consider
    a DAG in which the inputs are now elements of
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算术电路”显式引用“Linear Maps and Matrices（I.3 §4.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 614
  count: 1
  evidence_en:
  - 'date for the last open problem is matrix multiplication [I.3 §4.2]: given two m × m matrices A , B , how many operations
    are needed to compute their product?'
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-5-2-arithmetic-circuits-ecff722
definition_count: 2
theory_statement_count: 5
formula_count: 17
concept_marker_count: 23
expanded_reference_count: 3
formula_confidence:
  high: 11
  low: 1
  medium: 5
---

# 算术电路

> English: **Arithmetic Circuits**

## 概览

本节围绕“算术电路”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**计算、算法与数值**
- 原书位置：**IV.20 §5.2**
- 书中页码：**589**
- PDF 页码：**612**
- 作者：**Oded Goldreich and Avi Wigderson**
- 所属文章：**计算复杂性** / Computational Complexity

## 核心问题

- 问题是否可计算？
- 算法需要多少时间和空间？
- 近似误差是否稳定？

## 直接联系

- **归属** → **下界**：“算术电路”是“下界”之下的原文章节节点。
- **书内交叉引用** → **行列式**：原书在“算术电路”中显式指向“行列式”（聚合 1 次）。
- **书内交叉引用** → **域**：原书在“算术电路”中显式指向“域”（聚合 1 次）。
- **书内交叉引用** → **线性映射与矩阵**：原书在“算术电路”中显式指向“线性映射与矩阵”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Arithmetic Circuits：完整数学理论卡

> English: **Arithmetic Circuits**

## 来源与覆盖

- **原书位置:** IV.20 §5.2
- **数学分支:** computation
- **定义陈述:** 2
- **理论陈述:** 5
- **公式:** 17
- **概念标记:** 23
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.612-614; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We shall now leave Boolean functions and operations and look instead at arithmetical operations and functions that take numerical values, by which we mean values in Q or R or indeed in any field [I.3 §2.2].

### D2. projection

- **英文术语:** projection
- **证据位置:** PDF p.612-614; confidence `high`

**中文结构化表述：** 原文将该对象命名为“projection”；严格条件见英文陈述。

**原文严谨表述：**

> One restricted type of reduction that makes sense in this algebraic context is called projection.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.613 · `high`

$$
(x + y)(x -y)
$$

- **原始转写:** `(x + y)(x -y)`
- **英文上下文:** when we said that (x + y)(x -y) involves one mul-
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.613 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p_{d}(x) =
```

- **原始转写:** `pd(x) =`
- **英文上下文:** Two concrete examples are illuminating. Let pd(x) =
- **转写说明:** expression appears truncated

### F3. equation-or-identity · PDF p.613 · `high`

$$
x^{d}, \text{and} q_{d}(x) = (x + 1)(x + 2) \cdot \cdot \cdot (x + d)
$$

- **原始转写:** `xd, and qd(x) = (x + 1)(x + 2) · · · (x + d)`
- **英文上下文:** some constant c. Two concrete examples are illuminating. Let pd(x) = already seen that S(pd) ⩽2 log d, so the trivial lower bound is relatively tight. On the other hand, it is a major
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.613 · `high`

$$
S(p_{d}) \le
$$

- **原始转写:** `S(pd) ⩽`
- **英文上下文:** already seen that S(pd) ⩽2 log d, so the trivial lower
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.613 · `high`

$$
S(q_{d})
$$

- **原始转写:** `S(qd)`
- **英文上下文:** open problem to determine S(qd), and the conjecture is
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.613 · `medium`

$$
(n/2)
$$

- **原始转写:** `(n/2)`
- **英文上下文:** is at least exp(n/2). Again, this follows from an easy
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. inequality · PDF p.613 · `high`

$$
S(x\frac{n}{1}+ x\frac{n}{2}+ \cdot \cdot \cdot + x\frac{n}{n}) \ge cn \log n.
$$

- **原始转写:** `S(x1n+ x2n+ · · · + xnn) ⩾cn log n.`
- **英文上下文:** algebraic geometry. Theorem. There is a positive constant c such that The same techniques extend to prove lower bounds of similar strength for other natural polynomials such
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.613 · `medium`

$$
p, S(p)
$$

- **原始转写:** `p, S(p)`
- **英文上下文:** degree-d polynomials p, S(p) is proportional to d.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.613 · `high`

$$
ax+b
$$

- **原始转写:** `ax+b`
- **英文上下文:** every a, b ∈F the circuit ax+b has size two, and so there are infinitely
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.613 · `high`

$$
a, b \in F
$$

- **原始转写:** `a, b ∈F`
- **英文上下文:** every a, b ∈F the circuit ax+b has size two, and so there are infinitely
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.614 · `high`

$$
M = 3^{m},
$$

- **原始转写:** `M = 3m,`
- **英文上下文:** projection of this kind is known to exist with M = 3m,
- **转写说明:** clean mathematical typography

### F12. matrix · PDF p.614 · `medium`

$$
m \times 2m
$$

- **原始转写:** `m × 2m`
- **英文上下文:** a 2m × 2m matrix, think of it as a 2 × 2 matrix, each
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.614 · `medium`

$$
m \times m
$$

- **原始转写:** `m × m`
- **英文上下文:** to share a hole. More formally, there is no injection denoted #P, which extends NP). Thus, it is natural Proof Complexity
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.614 · `high`

$$
P = NP
$$

- **原始转写:** `P = NP`
- **英文上下文:** If so, then P = NP: therefore, the answer is likely to
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.614 · `high`

$$
n = m^{2}
$$

- **原始转写:** `n = m2`
- **英文上下文:** bound, where we denote by n = m2the natural input
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.614 · `medium`

$$
P \ne NP
$$

- **原始转写:** `P ≠NP`
- **英文上下文:** proving that P ≠NP, though it would probably not
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. inequality · PDF p.614 · `high`

$$
S_{F}(MM) \le cn^{1. 19}.
$$

- **原始转写:** `SF(MM) ⩽cn1.19.`
- **英文上下文:** Theorem. For every field F there is a constant c such 5.3 The concept of proof distinguishes mathematics from So what is the complexity of MM (even if one counts
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.612-614 · `medium`

**中文导读：** 这是“Arithmetic Circuits”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A simple dimension argument shows that for most degreed polynomials p, S (p) is proportional to d.

### T2. 猜想 · PDF p.612-614 · `high`

**中文导读：** 这是“Arithmetic Circuits”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the other hand, it is a major open problem to determine S (q d), and the conjecture is that S (q d) grows more quickly than any power of log d.

### T3. 定理 · PDF p.612-614 · `high`

**中文导读：** 这是“Arithmetic Circuits”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The following theorem is proved using elementary tools from algebraic geometry.

### T4. 公式性陈述 · PDF p.612-614 · `medium`

**中文导读：** 这是“Arithmetic Circuits”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We have already mentioned the determinant, but we shall also look at the permanent, which is defined by the determinant formula, except that now all the signs are positive.

### T5. 猜想 · PDF p.612-614 · `high`

**中文导读：** 这是“Arithmetic Circuits”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, it is natural to conjecture that PER is not polynomial-time reducible to DET.


## 数学概念清单

- **fixed — fixed** · PDF p.613
- **显式 — explicit** · PDF p.613
- **degree — degree** · PDF p.613
- **univariate — univariate** · PDF p.613
- **multivari — multivari-** · PDF p.613
- **ate — ate** · PDF p.613
- **Univariate 多项式 — Univariate Polynomials** · PDF p.613
- **If — If** · PDF p.613
- **是 bounded above power — is bounded above by a power** · PDF p.613
- **of — of** · PDF p.613
- **then 整数因子分解具有 polynomial-size — then integer factorization has polynomial-size** · PDF p.613
- **circuits — circuits** · PDF p.613
- **Multivariate 多项式 — Multivariate Polynomials** · PDF p.613
- **constant total degree — constant total degree** · PDF p.613
- **线性 — linear** · PDF p.613
- **非 polynomial-time reducible — not polynomial-time reducible** · PDF p.614
- **to — to** · PDF p.614
- **projection — projection** · PDF p.614
- **证明 — proof** · PDF p.614
- **permanent — permanent** · PDF p.614
- **证明系统 — proof systems** · PDF p.614
- **pigeon — pigeon-** · PDF p.614
- **洞原理 — hole principle** · PDF p.614

## 展开的原书交叉引用

### R1. Fields (I.3 §2.2)

- **对应英文:** Fields
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f`
- **出现次数:** 1
- **证据 PDF 页:** 612
> 原文在 PDF 第 612 页显式引用“Fields（I.3 §2.2）”。

### R2. Linear Maps and Matrices (I.3 §4.2)

- **对应英文:** Linear Maps and Matrices
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **出现次数:** 1
- **证据 PDF 页:** 614
> 原文在 PDF 第 614 页显式引用“Linear Maps and Matrices（I.3 §4.2）”。

### R3. 行列式 (III.15)

- **对应英文:** Determinants
- **图谱节点:** `concept-determinants`
- **出现次数:** 1
- **证据 PDF 页:** 613
> 原文在 PDF 第 613 页显式引用“行列式（III.15）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
