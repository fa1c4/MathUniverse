---
id: section-concept-duality-6-duals-of-abelian-groups-a3d852c
lang: cn
name: 阿贝尔群的对偶
name_other: Duals of Abelian Groups
name_cn: 阿贝尔群的对偶
name_en: Duals of Abelian Groups
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“阿贝尔群的对偶”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。
summary_cn: 本节围绕“阿贝尔群的对偶”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。
summary_en: Within “Duality,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Duals of Abelian Groups.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit
  cross-reference detected in the book.
intuition: ''
objects:
- character
- dual 群
- 交数
- Poincaré 对偶性
- Pon
- 上同调
- tryagin 对偶性
- boundary 映射
- coboundary 映射
- 函数
- 傅里叶变换
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: III.19 §6
book_page: 189
book_page_end: 189
pdf_page: 212
pdf_page_end: 212
author: null
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 阿贝尔群的对偶
- Duals of Abelian Groups
- III.19 §6
- 对偶性
- Duality
- character
- dual 群
- 交数
- Poincaré 对偶性
- Pon
- 上同调
- tryagin 对偶性
- boundary 映射
- coboundary 映射
- 函数
- 傅里叶变换
source_synopsis_en: ''
outline: []
parent: concept-duality
parent_article: concept-duality
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: dd75f580c111b3c02d7bcd7ec2982a8a14a2f3833654ab94d5e6cf888eeb4d36
source_character_count: 2319
content_path: cn/algebra/section-concept-duality-6-duals-of-abelian-groups-a3d852c.md
relations:
- target: concept-duality
  type: belongs_to
  label: 归属
  note: “阿贝尔群的对偶”是“对偶性”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“阿贝尔群的对偶”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 212
  count: 1
  evidence_en:
  - useful in many areas of mathematics. (See, for example, fourier transforms [III.27] and representation theory [IV.9].)
    By contrast with some of the previous
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“阿贝尔群的对偶”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 212
  count: 1
  evidence_en:
  - g ∈ G pairing between a complex hilbert space [III.37] of functions on G and a Hilbert space of functions on ˆ
- target: field-representation-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“阿贝尔群的对偶”显式引用“表示论（IV.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 212
  count: 1
  evidence_en:
  - ple, fourier transforms [III.27] and representation theory [IV.9].) By contrast with some of the previous examples, it
    is not always easy to translate a state-
math_content_version: 0.5.0
source_catalog_id: section-concept-duality-6-duals-of-abelian-groups-a3d852c
definition_count: 2
theory_statement_count: 1
formula_count: 17
concept_marker_count: 11
expanded_reference_count: 3
formula_confidence:
  medium: 2
  high: 14
  low: 1
---

# 阿贝尔群的对偶

> English: **Duals of Abelian Groups**

## 概览

本节围绕“阿贝尔群的对偶”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“对偶性”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**III.19 §6**
- 书中页码：**189**
- PDF 页码：**212**
- 所属文章：**对偶性** / Duality

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **对偶性**：“阿贝尔群的对偶”是“对偶性”之下的原文章节节点。
- **书内交叉引用** → **傅里叶变换**：原书在“阿贝尔群的对偶”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“阿贝尔群的对偶”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **表示论**：原书在“阿贝尔群的对偶”中显式指向“表示论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Duals of Abelian Groups：完整数学理论卡

> English: **Duals of Abelian Groups**

## 来源与覆盖

- **原书位置:** III.19 §6
- **数学分支:** algebra
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 17
- **概念标记:** 11
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. tryagin 对偶性

- **英文术语:** tryagin duality
- **证据位置:** PDF p.212; confidence `high`

**中文结构化表述：** 原文将该对象命名为“tryagin 对偶性”；严格条件见英文陈述。

**原文严谨表述：**

> This form of duality between groups is called Pontryagin duality.

### D2. character

- **英文术语:** character
- **证据位置:** PDF p.212; confidence `high`

**中文结构化表述：** “character”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Note that there is an easily defined pairing between G and ˆ G : given an element g ∈ G and a character ψ ∈ ˆ G, we define ⟨ g, ψ ⟩ to be ψ(g).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.212 · `medium`

$$
(n -i)
$$

- **原始转写:** `(n -i)`
- **英文上下文:** an (n -i)-dimensional submanifold of X, respectively,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.212 · `high`

$$
H_{i}(X) \times H_{n - i} (X) to\mathbb{Z}
$$

- **原始转写:** `Hi(X) × Hn-i(X) to Z`
- **英文上下文:** the homology classes [IV.6 §4] of M and M′. Thus, An important example is when the group is itself T. It is not hard to show that the continuous homomorwrite Hr (X) for the rth homology group of X. This map
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.212 · `high`

$$
H_{r} (X)
$$

- **原始转写:** `Hr (X)`
- **英文上下文:** write Hr (X) for the rth homology group of X. This map
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.212 · `high`

$$
g \in G
$$

- **原始转写:** `g ∈G`
- **英文上下文:** with some of our other examples, many concepts assoing between G and ^ ciated with homology have dual concepts: for examcharacter ψ ∈^
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.212 · `medium`

$$
\psi (g).
$$

- **原始转写:** `ψ(g).`
- **英文上下文:** ciated with homology have dual concepts: for examcharacter ψ ∈^ ple, in homology one has a boundary map, whereas in Under suitable conditions, this pairing extends to
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. integral · PDF p.212 · `high`

$$
|G|^{- 1} \int
$$

- **原始转写:** `|G|-1`
- **英文上下文:** |G|-1
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.212 · `high`

$$
H_{i}(Y),
$$

- **原始转写:** `Hi(Y),`
- **英文上下文:** homology group Hi(X) to the homology group Hi(Y),
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.212 · `high`

$$
H_{i}(X)
$$

- **原始转写:** `Hi(X)`
- **英文上下文:** homology group Hi(X) to the homology group Hi(Y),
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.212 · `high`

$$
|G|^{- 1}
$$

- **原始转写:** `|G|-1`
- **英文上下文:** from X to Y gives rise to a homomorphism from the then we can define ⟨f, F⟩to be the complex number homology group Hi(X) to the homology group Hi(Y), Gf(g)F(ψ). In general, one obtains a
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.212 · `high`

$$
f(g)F(\psi )_{G}
$$

- **原始转写:** `Gf(g)F(ψ)`
- **英文上下文:** |G|-1 homology group Hi(X) to the homology group Hi(Y), and also to a homomorphism from the cohomology pairing between a complex hilbert space [III.37] of
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.212 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
g\in G \psi \in ^
```

- **原始转写:** `g∈Gψ∈^`
- **英文上下文:** |G|-1 homology group Hi(X) to the homology group Hi(Y), and also to a homomorphism from the cohomology pairing between a complex hilbert space [III.37] of
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.212 · `high`

$$
H^{i}(X).
$$

- **原始转写:** `Hi(X).`
- **英文上下文:** group Hi(Y) to the cohomology group Hi(X).
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.212 · `high`

$$
H^{i}(Y)
$$

- **原始转写:** `Hi(Y)`
- **英文上下文:** group Hi(Y) to the cohomology group Hi(X).
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.212 · `high`

$$
L^{2}(T),
$$

- **原始转写:** `L2(T),`
- **英文上下文:** duality. Given a function in the Hilbert space L2(T),
- **转写说明:** clean mathematical typography

### F15. transform · PDF p.212 · `high`

$$
f^ \in ℓ_{2}(\mathbb{Z})
$$

- **原始转写:** `f^ ∈ℓ2(Z)`
- **英文上下文:** its Fourier transform is the function f^ ∈ℓ2(Z) that
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.212 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(n)^ =
```

- **原始转写:** `f(n)^ =`
- **英文上下文:** instance, the article on differential forms [III.16] disf(eiθ)e-inθdθ. 2π cusses a pairing, and hence a duality, between k-forms
- **转写说明:** expression appears truncated

### F17. mathematical-expression · PDF p.212 · `high`

$$
f(e^{i \theta} )e^{- i n\theta} d\theta.
$$

- **原始转写:** `f(eiθ)e-inθdθ.`
- **英文上下文:** 2π instance, the article on differential forms [III.16] disf(n)^ =
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.212 · `medium`

**中文导读：** 这是“Duals of Abelian Groups”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Given a function in the Hilbert space L 2 (T), its Fourier transform is the function f ˆ ∈ ℓ 2 (Z) that is defined by the formula 2 π f(e i θ) e - i nθ d θ. f(n) ˆ = 2 π The Fourier transform, which can be defined similarly for functions on other Abelian groups, is immensely useful in many areas of mathematics.


## 数学概念清单

- **character — character** · PDF p.212
- **dual 群 — dual group** · PDF p.212
- **交数 — intersection number** · PDF p.212
- **Poincaré 对偶性 — Poincaré duality** · PDF p.212
- **Pon — Pon-** · PDF p.212
- **上同调 — cohomology** · PDF p.212
- **tryagin 对偶性 — tryagin duality** · PDF p.212
- **boundary 映射 — boundary map** · PDF p.212
- **coboundary 映射 — coboundary map** · PDF p.212
- **函数 — functions** · PDF p.212
- **傅里叶变换 — Fourier transform** · PDF p.212

## 展开的原书交叉引用

### R1. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 212
> 原文在 PDF 第 212 页显式引用“傅里叶变换（III.27）”。

### R2. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 212
> 原文在 PDF 第 212 页显式引用“希尔伯特空间（III.37）”。

### R3. 表示论 (IV.9)

- **对应英文:** Representation Theory
- **图谱节点:** `field-representation-theory`
- **出现次数:** 1
- **证据 PDF 页:** 212
> 原文在 PDF 第 212 页显式引用“表示论（IV.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
