---
id: concept-hilbert-spaces
lang: cn
name: 希尔伯特空间
name_other: Hilbert Spaces
name_cn: 希尔伯特空间
name_en: Hilbert Spaces
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 完备内积空间，把欧氏几何推广到无限维函数空间。
summary_cn: 完备内积空间，把欧氏几何推广到无限维函数空间。
summary_en: Hilbert Spaces is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- conjugate-linear
- define
- norm
- 完备性
- Hilbert 空间
- trigonometric 函数
- orthonormal basis
- inner product 空间
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.37
book_page: 219
book_page_end: 221
pdf_page: 242
pdf_page_end: 244
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 希尔伯特空间
- Hilbert Spaces
- III.37
- 分析
- Analysis
- conjugate-linear
- define
- norm
- 完备性
- Hilbert 空间
- trigonometric 函数
- orthonormal basis
- inner product 空间
source_synopsis_en: Hilbert Spaces is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 522ab8bd3eed596bf41cc35211cfc5571496a514d707027049f436bb2f0c1238
source_character_count: null
content_path: cn/analysis/concept-hilbert-spaces.md
relations:
- target: concept-linear-operators
  type: ambient_space
  label: 作用空间
  note: 许多重要线性算子作用在希尔伯特空间上。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 希尔伯特空间在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-von-neumann-algebras
  type: prerequisite
  label: 先修
  note: 理解后者通常需要先掌握前者的核心思想。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: result-inequalities
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“希尔伯特空间”显式引用“不等式（V.19）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 243
  count: 1
  evidence_en:
  - (which can be shown to converge by the cauchyschwarz inequality [V.19]). (ii) L 2 [ 0 , 2 π] is the set of all functions
    f defined on
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“希尔伯特空间”显式引用“Linear Maps and Matrices（I.3 §4.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 242
  count: 1
  evidence_en:
  - The theory of vector spaces [I.3 §2.3] and linear maps [I.3 §4.2] underpins a large part of mathematics. However, angles
    cannot be defined using vector space
- target: concept-linear-operators
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“希尔伯特空间”显式引用“线性算子及其性质（III.50）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - 'For this and other reasons, the study of linear operators [III.50] on Hilbert spaces is a major branch of mathematics:
    see operator algebras [IV.15].'
- target: concept-metric-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“希尔伯特空间”显式引用“度量空间（III.56）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 243
  count: 1
  evidence_en:
  - This definition of distance satisfies the axioms for a metric space [III.56]. From the notion of angle, we can say what
    it is for v and w to be orthogonal to each
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“希尔伯特空间”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 243
  count: 1
  evidence_en:
  - erty of completeness , which is briefly discussed at the end of [III.62]. A complete inner product space is called a Hilbert
    space .
- target: field-operator-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“希尔伯特空间”显式引用“算子代数（IV.15）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 244
  count: 1
  evidence_en:
  - 'ators [III.50] on Hilbert spaces is a major branch of mathematics: see operator algebras [IV.15]. III.38'
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“希尔伯特空间”显式引用“Vector Spaces（I.3 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 242
  count: 1
  evidence_en:
  - Hilbert Spaces The theory of vector spaces [I.3 §2.3] and linear maps [I.3 §4.2] underpins a large part of mathematics.
math_content_version: 0.5.0
source_catalog_id: concept-hilbert-spaces
definition_count: 5
theory_statement_count: 0
formula_count: 15
concept_marker_count: 8
expanded_reference_count: 7
formula_confidence:
  high: 8
  low: 2
  medium: 5
---

# 希尔伯特空间

> English: **Hilbert Spaces**

## 概览

完备内积空间，把欧氏几何推广到无限维函数空间。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.37**
- 书中页码：**219**
- PDF 页码：**242**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **作用空间** → **线性算子及其性质**：许多重要线性算子作用在希尔伯特空间上。
- **归属** → **分析**：希尔伯特空间在本图中主要归入分析。
- **先修** → **冯·诺伊曼代数**：理解后者通常需要先掌握前者的核心思想。
- **书内交叉引用** → **不等式**：原书在“希尔伯特空间”中显式指向“不等式”（聚合 1 次）。
- **书内交叉引用** → **线性映射与矩阵**：原书在“希尔伯特空间”中显式指向“线性映射与矩阵”（聚合 1 次）。
- **书内交叉引用** → **线性算子及其性质**：原书在“希尔伯特空间”中显式指向“线性算子及其性质”（聚合 1 次）。
- **书内交叉引用** → **度量空间**：原书在“希尔伯特空间”中显式指向“度量空间”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“希尔伯特空间”中显式指向“赋范空间与巴拿赫空间”（聚合 1 次）。
- **书内交叉引用** → **算子代数**：原书在“希尔伯特空间”中显式指向“算子代数”（聚合 1 次）。
- **书内交叉引用** → **向量空间**：原书在“希尔伯特空间”中显式指向“向量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 希尔伯特空间：完整数学理论卡

> English: **Hilbert Spaces**

## 来源与覆盖

- **原书位置:** III.37
- **数学分支:** analysis
- **定义陈述:** 5
- **理论陈述:** 0
- **公式:** 15
- **概念标记:** 8
- **显式引用:** 7

## 严谨定义与定义性陈述

### D1. inner product 空间

- **英文术语:** an inner product space
- **证据位置:** PDF p.242-244; confidence `high`

**中文结构化表述：** 原文将该对象命名为“inner product 空间”；严格条件见英文陈述。

**原文严谨表述：**

> In a general vector space, any function ⟨ v, w ⟩ of pairs of vectors v and w that has these two properties is called an inner product, and a vector space with an inner product is called an inner product space.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.242-244; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> From the notion of angle, we can say what it is for v and w to be orthogonal to each other: this simply means that ⟨ v, w ⟩= 0.

### D3. Hilbert 空间

- **英文术语:** Hilbert space
- **证据位置:** PDF p.242-244; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Hilbert 空间”；严格条件见英文陈述。

**原文严谨表述：**

> A complete inner product space is called a Hilbert space.

### D4. define

- **英文术语:** define
- **证据位置:** PDF p.242-244; confidence `high`

**中文结构化表述：** “define”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The inner product of two functions f and g in L 2 [0, 2 π] is defined to be 2 π f(x)g(x) d x.

### D5. trigonometric 函数

- **英文术语:** trigonometric function
- **证据位置:** PDF p.242-244; confidence `medium`

**中文结构化表述：** “trigonometric 函数”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means a set of vectors e i with the following three properties: • ∥ e i ∥= 1 for every i; • ⟨ e i, e j ⟩= 0 whenever i ̸= j; and • every vector v in the space can be expressed as a i λ i e i. convergent sum of the form The trigonometric functions do not quite form an orthonormal basis of L 2 [0, 2 π] but suitable multiples of them do.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.243 · `high`

$$
(i) ℓ_{2}
$$

- **原始转写:** `(i) ℓ2`
- **英文上下文:** (i) ℓ2 is the natural infinite-dimensional generaliza-
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.243 · `high`

$$
(a_{1}, a_{2}, a_{3},... )
$$

- **原始转写:** `(a1, a2, a3,...)`
- **英文上下文:** is the set of all sequences (a1, a2, a3,...) such
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.243 · `low`

$$
|a_{1}|^{2} + |a_{2}|^{2} + |a_{3}|^{2} + \cdot \cdot \cdot
$$

- **原始转写:** `|a1|2+ |a2|2+ |a3|2+ · · ·`
- **英文上下文:** tion of Rnwith the standard scalar product. It is the set of all sequences (a1, a2, a3,...) such converges. The inner product of (a1, a2, a3,...) and (b1, b2, b3,...) is a1b1 + a2b2 + a3b3 + · · ·
- **转写说明:** expression appears truncated

### F4. equation-or-identity · PDF p.243 · `high`

$$
\langle \lambda u + \mu v, w\rangle = \lambda \langle u, w\rangle + \mu \langle v, w\rangle
$$

- **原始转写:** `⟨λu + μv, w⟩= λ⟨u, w⟩+ μ⟨v, w⟩`
- **英文上下文:** the following two. (i) It is linear in each variable separately. That is, vectors u, v, and w and any two scalars λ and μ, and similarly ⟨u, λv + μw⟩= λ⟨u, v⟩+ μ⟨u, w⟩.
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.243 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(b_{1}, b_{2}, b_{3}, . . . ) is a_{1}b_{1} + a_{2}b_{2} + a_{3}b_{3} + \cdot \cdot \cdot
```

- **原始转写:** `(b1, b2, b3,...) is a1b1 + a2b2 + a3b3 + · · ·`
- **英文上下文:** that the infinite sum |a1|2+ |a2|2+ |a3|2+ · · · converges. The inner product of (a1, a2, a3,...) (which can be shown to converge by the cauchyschwarz inequality [V.19]).
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.243 · `high`

$$
\langle u, \lambda v + \mu w\rangle = \lambda \langle u, v\rangle + \mu \langle u, w\rangle.
$$

- **原始转写:** `⟨u, λv + μw⟩= λ⟨u, v⟩+ μ⟨u, w⟩.`
- **英文上下文:** ⟨λu + μv, w⟩= λ⟨u, w⟩+ μ⟨v, w⟩for any three vectors u, v, and w and any two scalars λ and μ, (ii) The scalar product ⟨v, v⟩of any vector v with itself is always a nonnegative real number, and is
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.243 · `high`

$$
L_{2}[0, 2\pi ]
$$

- **原始转写:** `L2[0, 2π]`
- **英文上下文:** (ii) L2[0, 2π] is the set of all functions f defined on
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.243 · `medium`

$$
[0, 2\pi ]
$$

- **原始转写:** `[0, 2π]`
- **英文上下文:** the interval [0, 2π] of all real numbers between 0
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.243 · `high`

$$
|f (x)|^{2}dx
$$

- **原始转写:** `|f (x)|2dx`
- **英文上下文:** the interval [0, 2π] of all real numbers between 0 2π and 2π, such that the integral makes sense and is finite. The inner product of
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.243 · `high`

$$
\text{and} \langle u, \lambda v \lambda \text{and} + \mu \mu w, \langle \lambda u\rangle =+\mu v, w\lambda ¯\langle u, v\rangle =\rangle + \lambda ¯\mu \langle u, w\langle u, w\rangle +\rangle \mu \langle v, w\rangle,
$$

- **原始转写:** `and ⟨u, λv λ and + μ μw, ⟨λu⟩=+μv, wλ¯⟨u, v⟩=⟩+ λ ¯μ⟨u, w⟨u, w⟩+⟩μ⟨v, w⟩,`
- **英文上下文:** the following modification. (i′) For any three vectors u, v, and w and any two the inner product is conjugate-linear in the second variable.
- **转写说明:** clean mathematical typography

### F11. definition · PDF p.243 · `medium`

$$
\langle v, w\rangle /∥v∥∥w∥
$$

- **原始转写:** `⟨v, w⟩/∥v∥∥w∥`
- **英文上下文:** ⟨v, w⟩/∥v∥∥w∥. Once length has been defined, we can
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.243 · `medium`

$$
∥v -w∥.
$$

- **原始转写:** `∥v -w∥.`
- **英文上下文:** v and w is the length of their difference, or ∥v -w∥.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.243 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
• ∥• ⟨ee\frac{i}{i}, e∥=_{j}⟩= 1 for every 0 whenever i; i ̸= j
```

- **原始转写:** `• ∥• ⟨eeii, e∥=j⟩= 1 for every 0 whenever i; i ̸= j`
- **英文上下文:** an orthonormal basis. This means a set of vectors ei with the following three properties: • every vector v in the space can be expressed as a iλiei.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. equation-or-identity · PDF p.243 · `high`

$$
\langle v, w\rangle = 0.
$$

- **原始转写:** `⟨v, w⟩= 0.`
- **英文上下文:** other: this simply means that ⟨v, w⟩= 0.
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.244 · `medium`

$$
(0, 0)
$$

- **原始转写:** `(0, 0)`
- **英文上下文:** two paths that begin and end at (0, 0) are homotopic,
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **conjugate-linear — conjugate-linear** · PDF p.243
- **define — define** · PDF p.243
- **norm — norm** · PDF p.243
- **完备性 — completeness** · PDF p.243
- **Hilbert 空间 — Hilbert space** · PDF p.243
- **trigonometric 函数 — trigonometric function** · PDF p.243
- **orthonormal basis — orthonormal basis** · PDF p.243
- **inner product 空间 — an inner product space** · PDF p.242

## 展开的原书交叉引用

### R1. Vector Spaces (I.3 §2.3)

- **对应英文:** Vector Spaces
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **出现次数:** 1
- **证据 PDF 页:** 242
> 原文在 PDF 第 242 页显式引用“Vector Spaces（I.3 §2.3）”。

### R2. Linear Maps and Matrices (I.3 §4.2)

- **对应英文:** Linear Maps and Matrices
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **出现次数:** 1
- **证据 PDF 页:** 242
> 原文在 PDF 第 242 页显式引用“Linear Maps and Matrices（I.3 §4.2）”。

### R3. 线性算子及其性质 (III.50)

- **对应英文:** Linear Operators and Their Properties
- **图谱节点:** `concept-linear-operators`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“线性算子及其性质（III.50）”。

### R4. 度量空间 (III.56)

- **对应英文:** Metric Spaces
- **图谱节点:** `concept-metric-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 243
> 原文在 PDF 第 243 页显式引用“度量空间（III.56）”。

### R5. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 243
> 原文在 PDF 第 243 页显式引用“赋范空间与巴拿赫空间（III.62）”。

### R6. 算子代数 (IV.15)

- **对应英文:** Operator Algebras
- **图谱节点:** `field-operator-algebras`
- **出现次数:** 1
- **证据 PDF 页:** 244
> 原文在 PDF 第 244 页显式引用“算子代数（IV.15）”。

### R7. 不等式 (V.19)

- **对应英文:** Inequalities
- **图谱节点:** `result-inequalities`
- **出现次数:** 1
- **证据 PDF 页:** 243
> 原文在 PDF 第 243 页显式引用“不等式（V.19）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
