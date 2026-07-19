---
id: concept-galois-groups
lang: cn
name: 伽罗瓦群
name_other: Galois Groups
name_cn: 伽罗瓦群
name_en: Galois Groups
kind: concept
kind_label: 数学概念
branch: algebra
branch_name: 代数
summary: 记录域扩张中保持基域不变的自同构，从而把方程可解性转化为群结构。
summary_cn: 记录域扩张中保持基域不变的自同构，从而把方程可解性转化为群结构。
summary_en: Galois Groups is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- splitting 域
- Galois 群
- 复
- solvable radicals
- extend
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: III.30
book_page: 213
book_page_end: 213
pdf_page: 236
pdf_page_end: 236
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 伽罗瓦群
- Galois Groups
- III.30
- 代数
- Algebra
- splitting 域
- Galois 群
- 复
- solvable radicals
- extend
source_synopsis_en: Galois Groups is presented as a central concept associated with Algebra. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 93e2726956359907764455d7e316506bc4e824002992295a9c920e4ed8a16ac6
source_character_count: null
content_path: cn/algebra/concept-galois-groups.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 伽罗瓦群在本图中主要归入代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: result-quintic
  type: explains
  label: 解释
  note: 伽罗瓦群刻画一般五次方程为何不能用根式求解。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: section-field-algebraic-numbers-20-epilogue-594136e
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“伽罗瓦群”显式引用“Epilogue（IV.1 §20）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 236
  count: 1
  evidence_en:
  - For more details, see the insolubility of the quintic [V.21] and algebraic numbers [IV.1 §20].
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“伽罗瓦群”显式引用“Fields（I.3 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 236
  count: 1
  evidence_en:
  - cients, the splitting field of f is defined to be the smallest field [I.3 §2.2] that contains all rational numbers and
    all the roots of f . The Galois group of f is the
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“伽罗瓦群”显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 236
  count: 1
  evidence_en:
  - and all the roots of f . The Galois group of f is the group of all automorphisms [I.3 §4.1] of the splitting field. Each
    such automorphism permutes the roots of f ,
- target: result-quintic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“伽罗瓦群”显式引用“五次方程不可根式求解（V.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 236
  count: 1
  evidence_en:
  - For more details, see the insolubility of the quintic [V.21] and algebraic numbers [IV.1 §20].
- target: concept-permutation-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“伽罗瓦群”显式引用“置换群（III.68）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 236
  count: 1
  evidence_en:
  - so the Galois group can be thought of as a subset of the group of all permutations [III.68] of these roots. The structure
    and properties of the Galois group are closely
math_content_version: 0.5.0
source_catalog_id: concept-galois-groups
definition_count: 3
theory_statement_count: 2
formula_count: 9
concept_marker_count: 5
expanded_reference_count: 5
formula_confidence:
  high: 6
  low: 1
  medium: 2
---

# 伽罗瓦群

> English: **Galois Groups**

## 概览

记录域扩张中保持基域不变的自同构，从而把方程可解性转化为群结构。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**代数**
- 原书位置：**III.30**
- 书中页码：**213**
- PDF 页码：**236**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 直接联系

- **归属** → **代数**：伽罗瓦群在本图中主要归入代数。
- **解释** → **五次方程不可根式求解**：伽罗瓦群刻画一般五次方程为何不能用根式求解。
- **书内交叉引用** → **结语**：原书在“伽罗瓦群”中显式指向“结语”（聚合 1 次）。
- **书内交叉引用** → **域**：原书在“伽罗瓦群”中显式指向“域”（聚合 1 次）。
- **书内交叉引用** → **同态、同构与自同构**：原书在“伽罗瓦群”中显式指向“同态、同构与自同构”（聚合 1 次）。
- **书内交叉引用** → **五次方程不可根式求解**：原书在“伽罗瓦群”中显式指向“五次方程不可根式求解”（聚合 1 次）。
- **书内交叉引用** → **置换群**：原书在“伽罗瓦群”中显式指向“置换群”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 伽罗瓦群：完整数学理论卡

> English: **Galois Groups**

## 来源与覆盖

- **原书位置:** III.30
- **数学分支:** algebra
- **定义陈述:** 3
- **理论陈述:** 2
- **公式:** 9
- **概念标记:** 5
- **显式引用:** 5

## 严谨定义与定义性陈述

### D1. splitting 域

- **英文术语:** splitting field
- **证据位置:** PDF p.236; confidence `high`

**中文结构化表述：** “splitting 域”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> Given a polynomial function f with rational coefficients, the splitting field of f is defined to be the smallest field [I.3 §2.2] that contains all rational numbers and all the roots of f.

### D2. solvable radicals

- **英文术语:** solvable by radicals
- **证据位置:** PDF p.236; confidence `medium`

**中文结构化表述：** “solvable radicals”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The structure and properties of the Galois group are closely connected with the solubility of the polynomial: in particular, the Galois group can be used to show that not all polynomials are solvable by radicals (that is, solvable by means of a formula that involves the usual arithmetic operations together with the extraction of roots).

### D3. Galois 群

- **英文术语:** Galois group
- **证据位置:** PDF p.236; confidence `medium`

**中文结构化表述：** “Galois 群”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This theorem, spectacular as it is, is by no means the only application of Galois groups: they play a central role in modern algebraic number theory.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.236 · `high`

$$
Γ (s) = [-x^{s - 1} e^{- x} ]^{\infty}
$$

- **原始转写:** `Γ (s) = [-xs-1e-x]∞`
- **英文上下文:** III.30 Galois Groups Given a polynomial function f with rational coeffi- As x tends to infinity, xs-1e-xtends to zero, and if
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.236 · `high`

$$
x^{s - 1}
$$

- **原始转写:** `xs-1`
- **英文上下文:** As x tends to infinity, xs-1e-xtends to zero, and if
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.236 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{s - 1} =
```

- **原始转写:** `xs-1=`
- **英文上下文:** xs-1= 0 when x = 0. Therefore, for such s, we can
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.236 · `medium`

$$
Γ (s -1)
$$

- **原始转写:** `Γ (s -1)`
- **英文上下文:** second one is simply the formula for Γ (s -1), so we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. equation-or-identity · PDF p.236 · `high`

$$
Γ (s) = (s -1)Γ (s -1)
$$

- **原始转写:** `Γ (s) = (s -1)Γ (s -1)`
- **英文上下文:** second one is simply the formula for Γ (s -1), so we field. Each such automorphism permutes the roots of f, so the Galois group can be thought of as a subset of the what we need if we want to think of Γ (s) as something
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.236 · `medium`

$$
(s -1)
$$

- **原始转写:** `(s -1)`
- **英文上下文:** what we need if we want to think of Γ (s) as something group of all permutations [III.68] of these roots. The structure and properties of the Galois group are closely It is not hard to show that the integral is in fact con-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. definition · PDF p.236 · `high`

$$
(s) \le
$$

- **原始转写:** `(s) ⩽`
- **英文上下文:** the definition. For example, when -1 < Re(s) ⩽0, we
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.236 · `high`

$$
(s + 1) >
$$

- **原始转写:** `(s + 1) >`
- **英文上下文:** does work for s + 1, since Re(s + 1) > 0. We would like
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.236 · `high`

$$
Γ (s +1)
$$

- **原始转写:** `Γ (s +1)`
- **英文上下文:** Γ (s +1) to equal sΓ (s), so it makes sense to define Γ (s)
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.236 · `medium`

**中文导读：** 这是“伽罗瓦群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The structure and properties of the Galois group are closely connected with the solubility of the polynomial: in particular, the Galois group can be used to show that not all polynomials are solvable by radicals (that is, solvable by means of a formula that involves the usual arithmetic operations together with the extraction of roots).

### T2. 定理 · PDF p.236 · `high`

**中文导读：** 这是“伽罗瓦群”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This theorem, spectacular as it is, is by no means the only application of Galois groups: they play a central role in modern algebraic number theory.


## 数学概念清单

- **splitting 域 — splitting field** · PDF p.236
- **Galois 群 — Galois group** · PDF p.236
- **复 — complex** · PDF p.236
- **solvable radicals — solvable by radicals** · PDF p.236
- **extend — extend** · PDF p.236

## 展开的原书交叉引用

### R1. Fields (I.3 §2.2)

- **对应英文:** Fields
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f`
- **出现次数:** 1
- **证据 PDF 页:** 236
> 原文在 PDF 第 236 页显式引用“Fields（I.3 §2.2）”。

### R2. Homomorphisms, Isomorphisms, and Automorphisms (I.3 §4.1)

- **对应英文:** Homomorphisms, Isomorphisms, and Automorphisms
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91`
- **出现次数:** 1
- **证据 PDF 页:** 236
> 原文在 PDF 第 236 页显式引用“Homomorphisms, Isomorphisms, and Automorphisms（I.3 §4.1）”。

### R3. 置换群 (III.68)

- **对应英文:** Permutation Groups
- **图谱节点:** `concept-permutation-groups`
- **出现次数:** 1
- **证据 PDF 页:** 236
> 原文在 PDF 第 236 页显式引用“置换群（III.68）”。

### R4. Epilogue (IV.1 §20)

- **对应英文:** Epilogue
- **图谱节点:** `section-field-algebraic-numbers-20-epilogue-594136e`
- **出现次数:** 1
- **证据 PDF 页:** 236
> 原文在 PDF 第 236 页显式引用“Epilogue（IV.1 §20）”。

### R5. 五次方程不可根式求解 (V.21)

- **对应英文:** The Insolubility of the Quintic
- **图谱节点:** `result-quintic`
- **出现次数:** 1
- **证据 PDF 页:** 236
> 原文在 PDF 第 236 页显式引用“五次方程不可根式求解（V.21）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
