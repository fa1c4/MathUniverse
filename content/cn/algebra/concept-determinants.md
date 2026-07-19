---
id: concept-determinants
lang: cn
name: 行列式
name_other: Determinants
name_cn: 行列式
name_en: Determinants
kind: concept
kind_label: 数学概念
branch: algebra
branch_name: 代数
summary: 赋予方阵一个标量，刻画可逆性、体积缩放和线性方程组的性质。
summary_cn: 赋予方阵一个标量，刻画可逆性、体积缩放和线性方程组的性质。
summary_en: Determinants is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- similar
- invertible
- inverse
- 解
- differential 方程
- 积分
- a上的积分
- measure 空间
- forms的积分
- ad - bc
- aei + bfg + cdh - afh - bdi - ceg
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: III.15
book_page: 174
book_page_end: 175
pdf_page: 197
pdf_page_end: 198
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 行列式
- Determinants
- III.15
- 代数
- Algebra
- similar
- invertible
- inverse
- 解
- differential 方程
- 积分
- a上的积分
- measure 空间
- forms的积分
- ad - bc
- aei + bfg + cdh - afh - bdi - ceg
source_synopsis_en: Determinants is presented as a central concept associated with Algebra. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 471efcf29741581bf94bda516fa09854e5e37f27f2ccf9b9fdd91bfed5803e9f
source_character_count: null
content_path: cn/algebra/concept-determinants.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 行列式在本图中主要归入代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-permutation-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“行列式”显式引用“置换群（III.68）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 197
  count: 1
  evidence_en:
  - is even and subtracted if it is odd (see permutation groups [III.68]). So, for example, the permutation corresponding
    to the entry afh in the 3 × 3 determinant
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-2-products-651c7fb
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“行列式”显式引用“Products（I.3 §3.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 197
  count: 1
  evidence_en:
  - linear map. Let A be an n × n matrix. Then, as explained in [I.3 §3.2], A specifies a linear map α from R n to R n . The
    determinant of A tells us what this linear map
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“行列式”显式引用“Vector Spaces（I.3 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 197
  count: 1
  evidence_en:
  - 'somewhere.) Let us give three of these properties. (i) Let V be a vector space [I.3 §2.3] and let α : V → V be a linear
    map. Let v 1 , . . . , v n be a basis of V and let'
math_content_version: 0.5.0
source_catalog_id: concept-determinants
definition_count: 6
theory_statement_count: 2
formula_count: 10
concept_marker_count: 11
expanded_reference_count: 3
formula_confidence:
  high: 5
  medium: 3
  low: 2
---

# 行列式

> English: **Determinants**

## 概览

赋予方阵一个标量，刻画可逆性、体积缩放和线性方程组的性质。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**代数**
- 原书位置：**III.15**
- 书中页码：**174**
- PDF 页码：**197**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 直接联系

- **归属** → **代数**：行列式在本图中主要归入代数。
- **书内交叉引用** → **置换群**：原书在“行列式”中显式指向“置换群”（聚合 1 次）。
- **书内交叉引用** → **积**：原书在“行列式”中显式指向“积”（聚合 1 次）。
- **书内交叉引用** → **向量空间**：原书在“行列式”中显式指向“向量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 行列式：完整数学理论卡

> English: **Determinants**

## 来源与覆盖

- **原书位置:** III.15
- **数学分支:** algebra
- **定义陈述:** 6
- **理论陈述:** 2
- **公式:** 10
- **概念标记:** 11
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. ad - bc

- **英文术语:** ad - bc
- **证据位置:** PDF p.197-198; confidence `high`

**中文结构化表述：** “ad - bc”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Determinants The determinant of a 2 × 2 matrix a b c d is defined to be ad - bc.

### D2. aei + bfg + cdh - afh - bdi - ceg

- **英文术语:** aei + bfg + cdh - afh - bdi - ceg
- **证据位置:** PDF p.197-198; confidence `high`

**中文结构化表述：** “aei + bfg + cdh - afh - bdi - ceg”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The determinant of a 3 × 3 matrix ⎛ ⎞ a b c ⎜⎜⎝ ⎟⎟⎠ d e f g h i is defined to be aei + bfg + cdh - afh - bdi - ceg.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.197-198; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> If the determinant of a matrix is - 2, to give an example, it means that the linear map multiplies volumes by 2 but also “turns shapes inside out” by reflecting them.

### D4. similar

- **英文术语:** similar
- **证据位置:** PDF p.197-198; confidence `medium`

**中文结构化表述：** “similar”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Two matrices that represent the same linear map in the above sense are called similar.

### D5. invertible

- **英文术语:** invertible
- **证据位置:** PDF p.197-198; confidence `medium`

**中文结构化表述：** invertible 的充要条件为：there is an invertible matrix P such that P - 1 AP = B 。

**原文严谨表述：**

> It turns out that A and B are similar if and only if there is an invertible matrix P such that P - 1 AP = B.

### D6. similar

- **英文术语:** similar
- **证据位置:** PDF p.197-198; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“similar”： this is true, then Q is called the inverse of P and is denoted P - 1.) What we have just shown is that similar matrices have the same determinant。

**原文严谨表述：**

> If this is true, then Q is called the inverse of P and is denoted P - 1.) What we have just shown is that similar matrices have the same determinant.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. matrix · PDF p.197 · `high`

$$
(\alpha X) = \det A \cdot vol(X).
$$

- **原始转写:** `(αX) = det A · vol(X).`
- **英文上下文:** ume V times the determinant of A. We could write this symbolically as follows: For example, consider the 2 × 2 matrix
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.197 · `high`

$$
A = -\sin \theta
$$

- **原始转写:** `A =-sin θ`
- **英文上下文:** cos θ. sin θ
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.197 · `medium`

$$
ad -bc
$$

- **原始转写:** `ad -bc`
- **英文上下文:** is defined to be ad -bc. The determinant of a 3 × 3
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.197 · `medium`

$$
aei+bfg+cdh-afh-bdi-ceg
$$

- **原始转写:** `aei+bfg+cdh-afh-bdi-ceg`
- **英文上下文:** h i do these expressions have in common, how do they generalize, and why is the generalization significant?
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.197 · `high`

$$
\alpha : V \to V
$$

- **原始转写:** `α : V →V`
- **英文上下文:** (i) Let V be a vector space [I.3 §2.3] and let α : V →V
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.197 · `medium`

$$
{1, 2,..., n}
$$

- **原始转写:** `{1, 2,..., n}`
- **英文上下文:** it to define a permutation σ of the set {1, 2,..., n} as
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. equation-or-identity · PDF p.197 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(A) =
```

- **原始转写:** `(A) =`
- **英文上下文:** volumes. It follows that det(A) = det(B). To put this
- **转写说明:** expression appears truncated

### F8. equation-or-identity · PDF p.197 · `high`

$$
\sigma (i) = j
$$

- **原始转写:** `σ(i) = j`
- **英文上下文:** then σ(i) = j. The product is added if this permutation
- **转写说明:** clean mathematical typography

### F9. matrix · PDF p.197 · `high`

$$
P^{- 1} AP = B
$$

- **原始转写:** `P-1AP = B`
- **英文上下文:** matrix P such that P-1AP = B. (An n × n matrix P is
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.198 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(AB) =
```

- **原始转写:** `(AB) =`
- **英文上下文:** det(AB) = det A det B. (The determinant of a product
- **转写说明:** expression appears truncated


## 定理、命题与理论陈述

### T1. 定理 · PDF p.197-198 · `high`

**中文导读：** 这是“行列式”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since rotating a shape does not affect its volume, we should expect the determinant of A to be 1, and sure enough it is cos 2 θ + sin 2 θ, which is 1 by Pythagoras’s theorem.

### T2. 公式性陈述 · PDF p.197-198 · `medium`

**中文导读：** 这是“行列式”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (An n × n matrix P is invertible if there is a matrix Q such that PQ equals the n × n identity matrix, I n, which turns out to imply that QP equals I n as well.


## 数学概念清单

- **similar — similar** · PDF p.197
- **invertible — invertible** · PDF p.197
- **inverse — inverse** · PDF p.197
- **解 — solution** · PDF p.198
- **differential 方程 — to a differential equation** · PDF p.198
- **积分 — integral** · PDF p.198
- **a上的积分 — integration on a** · PDF p.198
- **measure 空间 — measure space** · PDF p.198
- **forms的积分 — integration of forms** · PDF p.198
- **ad - bc — ad - bc** · PDF p.197
- **aei + bfg + cdh - afh - bdi - ceg — aei + bfg + cdh - afh - bdi - ceg** · PDF p.197

## 展开的原书交叉引用

### R1. Vector Spaces (I.3 §2.3)

- **对应英文:** Vector Spaces
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **出现次数:** 1
- **证据 PDF 页:** 197
> 原文在 PDF 第 197 页显式引用“Vector Spaces（I.3 §2.3）”。

### R2. Products (I.3 §3.2)

- **对应英文:** Products
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-3-2-products-651c7fb`
- **出现次数:** 1
- **证据 PDF 页:** 197
> 原文在 PDF 第 197 页显式引用“Products（I.3 §3.2）”。

### R3. 置换群 (III.68)

- **对应英文:** Permutation Groups
- **图谱节点:** `concept-permutation-groups`
- **出现次数:** 1
- **证据 PDF 页:** 197
> 原文在 PDF 第 197 页显式引用“置换群（III.68）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
