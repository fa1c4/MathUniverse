---
id: concept-jordan-normal-form
lang: cn
name: 若尔当标准形
name_other: Jordan Normal Form
name_cn: 若尔当标准形
name_en: Jordan Normal Form
kind: concept
kind_label: 数学概念
branch: algebra
branch_name: 代数
summary: 把有限维线性算子在合适基下化为几乎对角的块结构。
summary_cn: 把有限维线性算子在合适基下化为几乎对角的块结构。
summary_en: Jordan Normal Form is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- characteristic polyno
- mial
- any
- nilpotent
- 能够
- generalized eigenvector
- 若尔当标准形
- block
- components
- Isotopy
- 数
- prove
- congruent
- 不变量
- diagonalizable
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: III.43
book_page: 223
book_page_end: 225
pdf_page: 246
pdf_page_end: 248
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 若尔当标准形
- Jordan Normal Form
- III.43
- 代数
- Algebra
- characteristic polyno
- mial
- any
- nilpotent
- 能够
- generalized eigenvector
- block
- components
- Isotopy
- 数
- prove
- congruent
- 不变量
- diagonalizable
source_synopsis_en: Jordan Normal Form is presented as a central concept associated with Algebra. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 134240736d6f1cf73f87cdd80b33664e4fec59e5f3cb179726f7d3ac0e1af5d5
source_character_count: null
content_path: cn/algebra/concept-jordan-normal-form.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 若尔当标准形在本图中主要归入代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“若尔当标准形”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 246
  count: 1
  evidence_en:
  - 'ing that such a basis exists is the same as saying that there is a basis consisting of eigenvectors [I.3 §4.3]: a linear
    map is called diagonalizable if it has such a'
- target: result-fundamental-algebra
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“若尔当标准形”显式引用“代数基本定理（V.13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 247
  count: 1
  evidence_en:
  - mial , namely det (A - tI) , certainly has a root, by the fundamental theorem of algebra [V.13]. If λ is such a root,
    then standard facts from linear algebra tell us
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“若尔当标准形”显式引用“Linear Maps and Matrices（I.3 §4.2）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 246
  count: 2
  evidence_en:
  - Suppose that you are presented with an n × n real or complex matrix [I.3 §4.2] A and would like to understand it. You
    might ask how it behaves as a linear map
  - stand it. You might ask how it behaves as a linear map [I.3 §4.2] on R n or C n , or you might wish to know what the powers
    of A are. In general, answering these ques-
math_content_version: 0.5.0
source_catalog_id: concept-jordan-normal-form
definition_count: 6
theory_statement_count: 4
formula_count: 20
concept_marker_count: 15
expanded_reference_count: 3
formula_confidence:
  high: 9
  medium: 8
  low: 3
---

# 若尔当标准形

> English: **Jordan Normal Form**

## 概览

把有限维线性算子在合适基下化为几乎对角的块结构。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**代数**
- 原书位置：**III.43**
- 书中页码：**223**
- PDF 页码：**246**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 直接联系

- **归属** → **代数**：若尔当标准形在本图中主要归入代数。
- **书内交叉引用** → **特征值与特征向量**：原书在“若尔当标准形”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **代数基本定理**：原书在“若尔当标准形”中显式指向“代数基本定理”（聚合 1 次）。
- **书内交叉引用** → **线性映射与矩阵**：原书在“若尔当标准形”中显式指向“线性映射与矩阵”（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 若尔当标准形：完整数学理论卡

> English: **Jordan Normal Form**

## 来源与覆盖

- **原书位置:** III.43
- **数学分支:** algebra
- **定义陈述:** 6
- **理论陈述:** 4
- **公式:** 20
- **概念标记:** 15
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. diagonalizable

- **英文术语:** diagonalizable
- **证据位置:** PDF p.246-248; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“diagonalizable”： it has such a basis。

**原文严谨表述：**

> Saying that such a basis exists is the same as saying that there is a basis consisting of eigenvectors [I.3 §4.3]: a linear map is called diagonalizable if it has such a basis.

### D2. nilpotent

- **英文术语:** nilpotent
- **证据位置:** PDF p.246-248; confidence `medium`

**中文结构化表述：** “nilpotent”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The same argument shows that any matrix A such that A k = 0 for some k (such matrices are called nilpotent) must fail to be diagonalizable, unless A is itself the zero matrix.

### D3. generalized eigenvector

- **英文术语:** generalized eigenvector
- **证据位置:** PDF p.246-248; confidence `medium`

**中文结构化表述：** “generalized eigenvector”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Mathematical Concepts which consists of all generalized eigenvectors with eigenvalue λ.

### D4. 若尔当标准形

- **英文术语:** Jordan normal form
- **证据位置:** PDF p.246-248; confidence `high`

**中文结构化表述：** 原文将该对象命名为“若尔当标准形”；严格条件见英文陈述。

**原文严谨表述：**

> The way of breaking up the space is called Jordan normal form, which we shall now describe in more detail.

### D5. block

- **英文术语:** block
- **证据位置:** PDF p.246-248; confidence `medium`

**中文结构化表述：** “block”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Of course, we have to consider eigenvalues other than zero: accordingly, we define a block to be any matrix of the form ⎛ ⎞ λ · · · ⎜⎜⎜⎜⎜⎜⎜⎝ ⎟⎟⎟⎟⎟⎟⎟⎠ λ · · · λ · · ·................... λ · · · Note that this matrix A, with λI subtracted, is precisely the matrix above, so that (A - λI) n is indeed zero.

### D6. block

- **英文术语:** block
- **证据位置:** PDF p.246-248; confidence `medium`

**中文结构化表述：** “block”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Note that a block of size 1 simply consists of an eigenvector.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. matrix · PDF p.247 · `high`

$$
P^{- 1} AP
$$

- **原始转写:** `P-1AP`
- **英文上下文:** called diagonalizable if it has a basis of eigenvectors, or equivalently if there is an invertible matrix P such Is every matrix diagonalizable? Over the reals, the answer is no for uninteresting reasons, since there need
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.247 · `medium`

$$
(A -tI)
$$

- **原始转写:** `(A -tI)`
- **英文上下文:** mial, namely det(A -tI), certainly has a root, by the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.247 · `medium`

$$
A -\lambda I
$$

- **原始转写:** `A -λI`
- **英文上下文:** that A -λI is singular, and therefore that there is a
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.247 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(A -\lambda I)x =
```

- **原始转写:** `(A -λI)x =`
- **英文上下文:** vector x such that (A -λI)x = 0, or equivalently that
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.247 · `high`

$$
e_{n - 1}
$$

- **原始转写:** `en-1`
- **英文上下文:** so on, until en-1 is sent to en, with en itself mapped to
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.247 · `high`

$$
Ax = \lambda x
$$

- **原始转写:** `Ax = λx`
- **英文上下文:** Ax = λx. So we do have at least one eigenvector. Unfor-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.247 · `medium`

$$
\cdot \cdot \cdot \cdot \cdot \cdot \cdot \cdot \cdot
$$

- **原始转写:** `· · ·· · ·· · ·`
- **英文上下文:** ⎛ ⎞....
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. mathematical-expression · PDF p.247 · `medium`

$$
(0, 0)
$$

- **原始转写:** `(0, 0)`
- **英文上下文:** map T that sends (1, 0) to (0, 1) and (0, 1) to (0, 0). The
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.247 · `medium`

$$
(1, 0)
$$

- **原始转写:** `(1, 0)`
- **英文上下文:** map T that sends (1, 0) to (0, 1) and (0, 1) to (0, 0). The
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.247 · `medium`

$$
(0, 1)
$$

- **原始转写:** `(0, 1)`
- **英文上下文:** map T that sends (1, 0) to (0, 1) and (0, 1) to (0, 0). The
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. matrix · PDF p.247 · `medium`

$$
\cdot \cdot \cdot
$$

- **原始转写:** `· · ·`
- **英文上下文:**... Although this matrix is not diagonalizable, its behavior is at least very easy to understand.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. matrix · PDF p.247 · `high`

$$
(A-\lambda I)^{n}
$$

- **原始转写:** `(A-λI)n`
- **英文上下文:** the matrix above, so that (A-λI)nis indeed zero. Thus,
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.247 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
T^{2}(1, 0) =
```

- **原始转写:** `T2(1, 0) =`
- **英文上下文:** “nearly” an eigenvector, since we do have T2(1, 0) =
- **转写说明:** expression appears truncated

### F14. mathematical-expression · PDF p.247 · `medium`

$$
\cdot \cdot \cdot \cdot \cdot \cdot
$$

- **原始转写:** `· · ·· · ·`
- **英文上下文:** ⎛ B1....
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.248 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(A) =
```

- **原始转写:** `P(A) =`
- **英文上下文:** degree polynomial P(t) such that P(A) = 0) is easy
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.248 · `high`

$$
(t -\lambda )^{k}
$$

- **原始转写:** `(t -λ)k`
- **英文上下文:** and generalized eigenvalue λ, then it is (t -λ)k. The
- **转写说明:** clean mathematical typography

### F17. matrix · PDF p.248 · `high`

$$
(t -4)^{3},
$$

- **原始转写:** `(t -4)3,`
- **英文上下文:** individual blocks. For the matrix above, we get (t -4)3,
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.248 · `high`

$$
(t-4)^{2}
$$

- **原始转写:** `(t-4)2`
- **英文上下文:** (t-4)2, and (t-2)2for the three blocks, so the minimal
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.248 · `high`

$$
(t-2)^{2}
$$

- **原始转写:** `(t-2)2`
- **英文上下文:** (t-4)2, and (t-2)2for the three blocks, so the minimal
- **转写说明:** clean mathematical typography

### F20. matrix · PDF p.248 · `high`

$$
(t -4)^{3}(t -2)^{2}.
$$

- **原始转写:** `(t -4)3(t -2)2.`
- **英文上下文:** polynomial of the whole matrix is (t -4)3(t -2)2.
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.246-248 · `high`

**中文导读：** 这是“若尔当标准形”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we have a matrix A, then its characteristic polynomial, namely det (A - tI), certainly has a root, by the fundamental theorem of algebra [V.13].

### T2. 理论陈述 · PDF p.246-248 · `medium`

**中文导读：** 这是“若尔当标准形”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The same argument shows that any matrix A such that A k = 0 for some k (such matrices are called nilpotent) must fail to be diagonalizable, unless A is itself the zero matrix.

### T3. 定理 · PDF p.246-248 · `high`

**中文导读：** 这是“若尔当标准形”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Jordan normal form theorem tells us that every matrix can be decomposed into such blocks: that is, a matrix is in Jordan normal form if it is of the form ⎞ ⎛ B 1 · · · ⎟⎟⎟⎟⎟⎠ ⎜⎜⎜⎜⎜⎝ B 2 · · ·.............

### T4. 定理 · PDF p.246-248 · `high`

**中文导读：** 这是“若尔当标准形”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, there is an analogue of the theorem that applies to Abelian groups, which turns out to be the statement that every finite Abelian group can be decomposed as a direct product of cyclic groups.


## 数学概念清单

- **characteristic polyno — characteristic polyno-** · PDF p.247
- **mial — mial** · PDF p.247
- **any — any** · PDF p.247
- **nilpotent — nilpotent** · PDF p.247
- **能够 — can** · PDF p.247
- **generalized eigenvector — generalized eigenvector** · PDF p.247
- **若尔当标准形 — Jordan normal form** · PDF p.247
- **block — block** · PDF p.247
- **components — components** · PDF p.248
- **Isotopy — Isotopy** · PDF p.248
- **数 — number** · PDF p.248
- **prove — prove** · PDF p.248
- **congruent — congruent** · PDF p.248
- **不变量 — invariants** · PDF p.248
- **diagonalizable — diagonalizable** · PDF p.246

## 展开的原书交叉引用

### R1. Linear Maps and Matrices (I.3 §4.2)

- **对应英文:** Linear Maps and Matrices
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **出现次数:** 2
- **证据 PDF 页:** 246
> 原文在 PDF 第 246 页显式引用“Linear Maps and Matrices（I.3 §4.2）”。

### R2. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 246
> 原文在 PDF 第 246 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R3. 代数基本定理 (V.13)

- **对应英文:** The Fundamental Theorem of Algebra
- **图谱节点:** `result-fundamental-algebra`
- **出现次数:** 1
- **证据 PDF 页:** 247
> 原文在 PDF 第 247 页显式引用“代数基本定理（V.13）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
