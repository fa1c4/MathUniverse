---
id: section-concept-duality-4-dual-vector-spaces-0f418df
lang: cn
name: 对偶向量空间
name_other: Dual Vector Spaces
name_cn: 对偶向量空间
name_en: Dual Vector Spaces
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“对偶向量空间”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。
summary_cn: 本节围绕“对偶向量空间”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。
summary_en: Within “Duality,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Dual Vector Spaces.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- dual
- 空间
- 线性 functionals
- adjoint
- 连续
- 所有
- pairings
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: III.19 §4
book_page: 188
book_page_end: 189
pdf_page: 211
pdf_page_end: 212
author: null
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 对偶向量空间
- Dual Vector Spaces
- III.19 §4
- 对偶性
- Duality
- dual
- 空间
- 线性 functionals
- adjoint
- 连续
- 所有
- pairings
source_synopsis_en: ''
outline: []
parent: concept-duality
parent_article: concept-duality
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 85a2a072134e5bd1a64e8485b649548fdd0bd177e0a35e93b478ff4d8d1c2232
source_character_count: 3494
content_path: cn/algebra/section-concept-duality-4-dual-vector-spaces-0f418df.md
relations:
- target: concept-duality
  type: belongs_to
  label: 归属
  note: “对偶向量空间”是“对偶性”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-function-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“对偶向量空间”显式引用“函数空间（III.29）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 211
  count: 1
  evidence_en:
  - ple of a Banach space (such as one of the spaces discussed in function spaces [III.29]), it can be extremely useful to
    have an explicit description of the dual space.
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“对偶向量空间”显式引用“Linear Maps and Matrices（I.3 §4.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 211
  count: 1
  evidence_en:
  - space as well. Suppose that T is a linear map [I.3 §4.2] from a vector space V to a vector space W . If we are given an
    ele-
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“对偶向量空间”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 211
  count: 1
  evidence_en:
  - tion of the dual space may well change. For instance, if X is a real banach space [III.62], then X ∗ is defined to be
    the space of all continuous linear functionals
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“对偶向量空间”显式引用“Vector Spaces（I.3 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 211
  count: 1
  evidence_en:
  - Dual Vector Spaces Let V be a vector space [I.3 §2.3], over R , say. The dual space V ∗ is defined to be the set of all
    linear functionals
math_content_version: 0.5.0
source_catalog_id: section-concept-duality-4-dual-vector-spaces-0f418df
definition_count: 6
theory_statement_count: 1
formula_count: 18
concept_marker_count: 7
expanded_reference_count: 4
formula_confidence:
  high: 15
  low: 2
  medium: 1
---

# 对偶向量空间

> English: **Dual Vector Spaces**

## 概览

本节围绕“对偶向量空间”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**III.19 §4**
- 书中页码：**188**
- PDF 页码：**211**
- 所属文章：**对偶性** / Duality

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **对偶性**：“对偶向量空间”是“对偶性”之下的原文章节节点。
- **书内交叉引用** → **函数空间**：原书在“对偶向量空间”中显式指向“函数空间”（聚合 1 次）。
- **书内交叉引用** → **线性映射与矩阵**：原书在“对偶向量空间”中显式指向“线性映射与矩阵”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“对偶向量空间”中显式指向“赋范空间与巴拿赫空间”（聚合 1 次）。
- **书内交叉引用** → **向量空间**：原书在“对偶向量空间”中显式指向“向量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Dual Vector Spaces：完整数学理论卡

> English: **Dual Vector Spaces**

## 来源与覆盖

- **原书位置:** III.19 §4
- **数学分支:** algebra
- **定义陈述:** 6
- **理论陈述:** 1
- **公式:** 18
- **概念标记:** 7
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. 线性 functionals

- **英文术语:** linear functionals
- **证据位置:** PDF p.211-212; confidence `high`

**中文结构化表述：** “线性 functionals”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The dual space V ∗ is defined to be the set of all linear functionals on V : that is, linear maps from V to R.

### D2. Definition 2

- **英文术语:** Definition 2
- **证据位置:** PDF p.211-212; confidence `medium`

**中文结构化表述：** “”采用英文陈述中给出的记号。

**原文严谨表述：**

> This map, which is denoted by T ∗ w ∗, is easily checked to be linear.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.211-212; confidence `medium`

**中文结构化表述：** 的充要条件为：T ∗ is a surjection, and vice versa。

**原文严谨表述：**

> If V and W are finite dimensional, then (T ∗) ∗ = T, so in this case we find that T is an injection if and only if T ∗ is a surjection, and vice versa.

### D4. 线性 functionals

- **英文术语:** linear functionals
- **证据位置:** PDF p.211-212; confidence `high`

**中文结构化表述：** “线性 functionals”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> For instance, if X is a real banach space [III.62], then X ∗ is defined to be the space of all continuous linear functionals from X to R, rather than the space of all linear functionals.

### D5. 连续

- **英文术语:** continuous
- **证据位置:** PDF p.211-212; confidence `high`

**中文结构化表述：** “连续”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> This space is also a Banach space: the norm of a continuous linear functional f is defined to be sup {| f(x) | : x ∈ X, ∥ x ∥ ⩽ 1}.

### D6. pairings

- **英文术语:** pairings
- **证据位置:** PDF p.211-212; confidence `medium`

**中文结构化表述：** “pairings”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Functions like β are called pairings.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.211 · `high`

$$
v \ne v^{\\text{prime}},
$$

- **原始转写:** `v ̸= v′,`
- **英文上下文:** Suppose that T∗is a surjection. Then if v ̸= v′,
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.211 · `high`

$$
v^{\ast} (v) \ne v^{\ast} (v^{\\text{prime}})
$$

- **原始转写:** `v∗(v) ̸= v∗(v′)`
- **英文上下文:** g from the dual of B to the dual of A. Suppose that T∗is a surjection. Then if v ̸= v′, implies that Tv ̸= Tv′, which proves that T is an injection. We can also prove that if T∗is an injection, then
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.211 · `high`

$$
T^{\ast} w^{\ast} = v^{\ast}
$$

- **原始转写:** `T∗w∗= v∗`
- **英文上下文:** g from the dual of B to the dual of A. Suppose that T∗is a surjection. Then if v ̸= v′, implies that Tv ̸= Tv′, which proves that T is an injection. We can also prove that if T∗is an injection, then
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.211 · `high`

$$
w^{\ast} \in W^{\ast}
$$

- **原始转写:** `w∗∈W∗`
- **英文上下文:** g from the dual of B to the dual of A. Suppose that T∗is a surjection. Then if v ̸= v′, implies that Tv ̸= Tv′, which proves that T is an injection. We can also prove that if T∗is an injection, then
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.211 · `low`

$$
T_{\ast} w_{\ast} (v_{\\text{prime}}) T^{\ast} w^{\ast} (v) \ne
$$

- **原始转写:** `T∗w∗(v′) T∗w∗(v) ̸=`
- **英文上下文:** g from the dual of B to the dual of A. Suppose that T∗is a surjection. Then if v ̸= v′, implies that Tv ̸= Tv′, which proves that T is an injection. We can also prove that if T∗is an injection, then
- **转写说明:** expression appears truncated

### F6. equation-or-identity · PDF p.211 · `high`

$$
w^{\ast} (Tv) \ne w^{\ast} (Tv^{\\text{prime}})
$$

- **原始转写:** `w∗(Tv) ̸= w∗(Tv′)`
- **英文上下文:** g from the dual of B to the dual of A. Suppose that T∗is a surjection. Then if v ̸= v′, implies that Tv ̸= Tv′, which proves that T is an injection. We can also prove that if T∗is an injection, then
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.211 · `high`

$$
Tv \ne Tv^{\\text{prime}}
$$

- **原始转写:** `Tv ̸= Tv′`
- **英文上下文:** implies that Tv ̸= Tv′, which proves that T is an injec-
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.211 · `high`

$$
w^{\ast} (Tv) = 0
$$

- **原始转写:** `w∗(Tv) = 0`
- **英文上下文:** a nonzero linear functional w∗such that w∗(Tv) = 0
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.211 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
T^{\ast} w^{\ast} =
```

- **原始转写:** `T∗w∗=`
- **英文上下文:** for every v ∈V, and hence such that T∗w∗= 0, which
- **转写说明:** expression appears truncated

### F10. equation-or-identity · PDF p.211 · `high`

$$
(T^{\ast} )^{\ast} = T
$$

- **原始转写:** `(T∗)∗= T`
- **英文上下文:** dimensional, then (T∗)∗= T, so in this case we find
- **转写说明:** clean mathematical typography

### F11. definition · PDF p.211 · `high`

$$
{|f(x)| : x \in X, ∥x∥\le 1}. \text{if} X
$$

- **原始转写:** `{|f(x)| : x ∈X, ∥x∥⩽1}. If X`
- **英文上下文:** tionals. This space is also a Banach space: the norm of a continuous linear functional f is defined to be ple of a Banach space (such as one of the spaces discussed in function spaces [III.29]), it can be extremely
- **转写说明:** clean mathematical typography

### F12. definition · PDF p.211 · `high`

$$
y \in Y.
$$

- **原始转写:** `y ∈Y.`
- **英文上下文:** functional φy defined on X, in such a way that every continuous linear functional is equal to φy for some From this perspective, it is more natural to regard X and Y as having the same status. We can reflect this in
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.211 · `high`

$$
\phi _{y}(x)
$$

- **原始转写:** `φy(x)`
- **英文上下文:** our notation by writing ⟨x, y⟩instead of φy(x). If we
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.211 · `medium`

$$
\langle \cdot, \cdot \rangle
$$

- **原始转写:** `⟨·, ·⟩`
- **英文上下文:** the map ⟨·, ·⟩, which takes the pair (x, y) to the real
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.211 · `high`

$$
w^{\ast} (Tv)
$$

- **原始转写:** `w∗(Tv)`
- **英文上下文:** that takes v to the real number w∗(Tv). This map,
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.211 · `high`

$$
T^{\ast} w^{\ast}
$$

- **原始转写:** `T∗w∗`
- **英文上下文:** which is denoted by T∗w∗, is easily checked to be lin-
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.211 · `high`

$$
\beta : A \times B \to S
$$

- **原始转写:** `β : A × B →S`
- **英文上下文:** a function β : A × B →S that is a structure-preserving
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.211 · `high`

$$
V^{\ast}.
$$

- **原始转写:** `V∗.`
- **英文上下文:** ear. The function T∗is itself a linear map, called the adjoint of T, and it takes elements of W∗to elements III. Mathematical Concepts
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.211-212 · `medium`

**中文导读：** 这是“Dual Vector Spaces”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This implies that Tv ̸= Tv ′, which proves that T is an injection.


## 数学概念清单

- **dual — dual** · PDF p.211
- **空间 — space** · PDF p.211
- **线性 functionals — linear functionals** · PDF p.211
- **adjoint — adjoint** · PDF p.211
- **连续 — continuous** · PDF p.211
- **所有 — all** · PDF p.211
- **pairings — pairings** · PDF p.212

## 展开的原书交叉引用

### R1. Vector Spaces (I.3 §2.3)

- **对应英文:** Vector Spaces
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **出现次数:** 1
- **证据 PDF 页:** 211
> 原文在 PDF 第 211 页显式引用“Vector Spaces（I.3 §2.3）”。

### R2. Linear Maps and Matrices (I.3 §4.2)

- **对应英文:** Linear Maps and Matrices
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **出现次数:** 1
- **证据 PDF 页:** 211
> 原文在 PDF 第 211 页显式引用“Linear Maps and Matrices（I.3 §4.2）”。

### R3. 函数空间 (III.29)

- **对应英文:** Function Spaces
- **图谱节点:** `concept-function-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 211
> 原文在 PDF 第 211 页显式引用“函数空间（III.29）”。

### R4. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 211
> 原文在 PDF 第 211 页显式引用“赋范空间与巴拿赫空间（III.62）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
