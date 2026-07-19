---
id: concept-tensor-products
lang: cn
name: 张量积
name_other: Tensor Products
name_cn: 张量积
name_en: Tensor Products
kind: concept
kind_label: 数学概念
branch: algebra
branch_name: 代数
summary: 把双线性或多线性问题转化为线性问题的普遍构造。
summary_cn: 把双线性或多线性问题转化为线性问题的普遍构造。
summary_en: Tensor Products is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- bilinear 映射
- tensor product
- See
- 线性 combina
- tion
- universal 性质
- 线性
- 连续在
- 连续
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: III.89
book_page: 301
book_page_end: 301
pdf_page: 324
pdf_page_end: 324
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 张量积
- Tensor Products
- III.89
- 代数
- Algebra
- bilinear 映射
- tensor product
- See
- 线性 combina
- tion
- universal 性质
- 线性
- 连续在
- 连续
source_synopsis_en: Tensor Products is presented as a central concept associated with Algebra. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 44cf3cc11f5daf34646066f2ee4e82b4d2c5b3ed0438cdb8ae91346cfdf05ddf
source_character_count: null
content_path: cn/algebra/concept-tensor-products.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 张量积在本图中主要归入代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-representations
  type: constructs
  label: 构造
  note: 张量积用于组合表示并处理多线性结构。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-categories
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“张量积”显式引用“范畴（III.8）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 324
  count: 1
  evidence_en:
  - 'some other examples of universal properties. See also categories [III.8].) The property in question is the following:
    given any bilinear map φ from U × V to a space'
- target: field-geometric-group-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“张量积”显式引用“几何与组合群论（IV.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 324
  count: 1
  evidence_en:
  - to say that U ⊗ V has a universal property . (See geometric and combinatorial group theory [IV.10] for some other examples
    of universal properties. See also
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“张量积”显式引用“希尔伯特空间（III.37）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 324
  count: 1
  evidence_en:
  - Many important maps, such as inner products [III.37], are bilinear. The tensor product U ⊗ V of two vector spaces U and
    V is a way of capturing the idea
- target: concept-irrational-transcendental
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“张量积”显式引用“无理数与超越数（III.41）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 324
  count: 1
  evidence_en:
  - See irrational and transcendental numbers [III.41]
- target: section-concept-rings-ideals-modules-3-modules-0f643ec
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“张量积”显式引用“Modules（III.81 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 324
  count: 1
  evidence_en:
  - any algebraic structure for which some notion of bilinearity makes sense, such as a module [III.81 §3] or a C ∗ -algebra
    [IV.15 §3]. Sometimes the tensor product
- target: field-operator-algebras
  type: cross_reference
  label: 书内交叉引用
  note: 原书在“张量积”中显式指向“算子代数”（聚合 1 次）。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 324
  count: 1
- target: concept-quantum-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“张量积”显式引用“量子群（III.75）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 324
  count: 1
  evidence_en:
  - texts. For a good example, see quantum groups [III.75]. Transcendental Numbers
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“张量积”显式引用“Vector Spaces（I.3 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 324
  count: 1
  evidence_en:
  - If U , V , and W are vector spaces [I.3 §2.3] over some field, then a bilinear map from U × V to W is a map φ
math_content_version: 0.5.0
source_catalog_id: concept-tensor-products
definition_count: 1
theory_statement_count: 0
formula_count: 15
concept_marker_count: 9
expanded_reference_count: 7
formula_confidence:
  high: 13
  medium: 2
---

# 张量积

> English: **Tensor Products**

## 概览

把双线性或多线性问题转化为线性问题的普遍构造。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**代数**
- 原书位置：**III.89**
- 书中页码：**301**
- PDF 页码：**324**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 直接联系

- **归属** → **代数**：张量积在本图中主要归入代数。
- **构造** → **表示**：张量积用于组合表示并处理多线性结构。
- **书内交叉引用** → **范畴**：原书在“张量积”中显式指向“范畴”（聚合 1 次）。
- **书内交叉引用** → **几何与组合群论**：原书在“张量积”中显式指向“几何与组合群论”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“张量积”中显式指向“希尔伯特空间”（聚合 1 次）。
- **书内交叉引用** → **无理数与超越数**：原书在“张量积”中显式指向“无理数与超越数”（聚合 1 次）。
- **书内交叉引用** → **模**：原书在“张量积”中显式指向“模”（聚合 1 次）。
- **书内交叉引用** → **算子代数**：原书在“张量积”中显式指向“算子代数”（聚合 1 次）。
- **书内交叉引用** → **量子群**：原书在“张量积”中显式指向“量子群”（聚合 1 次）。
- **书内交叉引用** → **向量空间**：原书在“张量积”中显式指向“向量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 张量积：完整数学理论卡

> English: **Tensor Products**

## 来源与覆盖

- **原书位置:** III.89
- **数学分支:** algebra
- **定义陈述:** 1
- **理论陈述:** 0
- **公式:** 15
- **概念标记:** 9
- **显式引用:** 7

## 严谨定义与定义性陈述

### D1. bilinear 映射

- **英文术语:** bilinear map
- **证据位置:** PDF p.324; confidence `medium`

**中文结构化表述：** “bilinear 映射”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To get an idea of what this might mean, let us try to imagine a “completely arbitrary” bilinear map from U × V to a “completely arbitrary” vector space W, and let us use the notation u ⊗ v instead of φ(u, v).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.324 · `high`

$$
\phi (\lambda u + \mu u^{\\text{prime}}, v) = \lambda \phi (u, v) + \mu \phi (u^{\\text{prime}}, v)
$$

- **原始转写:** `φ(λu + μu′, v) = λφ(u, v) + μφ(u′, v)`
- **英文上下文:** properties of the tensor product are that it is commutative and associative, in the sense that U ⊗V is naturally isomorphic to V ⊗U and U ⊗(V ⊗W) is naturally and
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.324 · `medium`

$$
U \otimes (V \otimes W)
$$

- **原始转写:** `U ⊗(V ⊗W)`
- **英文上下文:** rally isomorphic to V ⊗U and U ⊗(V ⊗W) is naturally
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.324 · `medium`

$$
(U \otimes V) \otimes W.
$$

- **原始转写:** `(U ⊗V) ⊗W.`
- **英文上下文:** rally isomorphic to V ⊗U and U ⊗(V ⊗W) is naturally and We have been discussing tensor products of vector φ(u, λv + μv′) = λφ(u, v) + μφ(u, v′).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. definition · PDF p.324 · `high`

$$
\phi (u, \lambda v + \mu v^{\\text{prime}}) = \lambda \phi (u, v) + \mu \phi (u, v^{\\text{prime}}).
$$

- **原始转写:** `φ(u, λv + μv′) = λφ(u, v) + μφ(u, v′).`
- **英文上下文:** isomorphic to (U ⊗V) ⊗W. We have been discussing tensor products of vector spaces, but the definition can easily be generalized to That is, it is linear in each variable separately.
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.324 · `high`

$$
\mathbb{Z}_{n} \times \mathbb{Q}
$$

- **原始转写:** `Zn × Q`
- **英文上下文:** every bilinear map from Zn × Q must be the zero map.
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.324 · `high`

$$
u\otimes v_{1}+u\otimes v_{2} = u\otimes (v_{1}+v_{2})
$$

- **原始转写:** `u⊗v1+u⊗v2 = u⊗(v1+v2)`
- **英文上下文:** [III.75]. the fact that it is bilinear. For example, we know that Transcendental Numbers gest that all elements of U ⊗V are of the form u ⊗v,
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.324 · `high`

$$
u_{1} \otimes v_{1} + u_{2} \otimes v_{2}
$$

- **原始转写:** `u1 ⊗v1 + u2 ⊗v2`
- **英文上下文:** as u1 ⊗v1 + u2 ⊗v2. (This reflects the fact that the set
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.324 · `high`

$$
(u_{1}+2u_{2})\otimes (v_{1}-v_{2})
$$

- **原始转写:** `(u1+2u2)⊗(v1-v2)`
- **英文上下文:** property: for instance, (u1+2u2)⊗(v1-v2) will always
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.324 · `high`

$$
f :\mathbb{R} \to \mathbb{R}
$$

- **原始转写:** `f : R →R`
- **英文上下文:** for a function f : R →R to be continuous. Suppose
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.324 · `high`

$$
u_{1} \otimes v_{1} + 2u_{2} \otimes v_{1} -u_{1} \otimes v_{2} -2u_{2} \otimes v_{2}.
$$

- **原始转写:** `u1 ⊗v1 + 2u2 ⊗v1 -u1 ⊗v2 -2u2 ⊗v2.`
- **英文上下文:** be equal to for a function f : R →R to be continuous. Suppose that f(x) = y. Then f is continuous at x provided that f(x′) is close to y whenever x′is close to x. Of
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.324 · `high`

$$
f(x) = y
$$

- **原始转写:** `f(x) = y`
- **英文上下文:** that f(x) = y. Then f is continuous at x provided
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.324 · `high`

$$
f(x^{\\text{prime}})
$$

- **原始转写:** `f(x′)`
- **英文上下文:** that f(x′) is close to y whenever x′is close to x. Of
- **转写说明:** clean mathematical typography

### F13. inequality · PDF p.324 · `high`

$$
y \text{if} |f(x^{\\text{prime}})-f(x)| < \varepsilon,
$$

- **原始转写:** `y if |f(x′)-f(x)| < ε,`
- **英文上下文:** we have to be precise about the meaning of “close.” We metric and combinatorial group theory [IV.10] for some other examples of universal properties. See also where ε > 0 is some small positive constant. And we
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.324 · `high`

$$
|x -x^{\\text{prime}}| < \delta,
$$

- **原始转写:** `|x -x′| < δ,`
- **英文上下文:** could deem x to be close to x′whenever |x -x′| < δ,
- **转写说明:** clean mathematical typography

### F15. definition · PDF p.324 · `high`

$$
\phi (u, v) = \alpha (u \otimes v)
$$

- **原始转写:** `φ(u, v) = α(u ⊗v)`
- **英文上下文:** W, we can find a linear map α from U ⊗V to W such We say that f is continuous at x if an appropriate δ can be found, regardless of how small ε was chosen to every bilinear map φ defined on U ×V is naturally asso-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

本条目未检测到显式定理性陈述。

## 数学概念清单

- **bilinear 映射 — bilinear map** · PDF p.324
- **tensor product — tensor product** · PDF p.324
- **See — See** · PDF p.324
- **线性 combina — linear combina-** · PDF p.324
- **tion — tion** · PDF p.324
- **universal 性质 — universal property** · PDF p.324
- **线性 — linear** · PDF p.324
- **连续在 — continuous at** · PDF p.324
- **连续 — continuous** · PDF p.324

## 展开的原书交叉引用

### R1. Vector Spaces (I.3 §2.3)

- **对应英文:** Vector Spaces
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **出现次数:** 1
- **证据 PDF 页:** 324
> 原文在 PDF 第 324 页显式引用“Vector Spaces（I.3 §2.3）”。

### R2. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 324
> 原文在 PDF 第 324 页显式引用“希尔伯特空间（III.37）”。

### R3. 无理数与超越数 (III.41)

- **对应英文:** Irrational and Transcendental Numbers
- **图谱节点:** `concept-irrational-transcendental`
- **出现次数:** 1
- **证据 PDF 页:** 324
> 原文在 PDF 第 324 页显式引用“无理数与超越数（III.41）”。

### R4. 量子群 (III.75)

- **对应英文:** Quantum Groups
- **图谱节点:** `concept-quantum-groups`
- **出现次数:** 1
- **证据 PDF 页:** 324
> 原文在 PDF 第 324 页显式引用“量子群（III.75）”。

### R5. 范畴 (III.8)

- **对应英文:** Categories
- **图谱节点:** `concept-categories`
- **出现次数:** 1
- **证据 PDF 页:** 324
> 原文在 PDF 第 324 页显式引用“范畴（III.8）”。

### R6. Modules (III.81 §3)

- **对应英文:** Modules
- **图谱节点:** `section-concept-rings-ideals-modules-3-modules-0f643ec`
- **出现次数:** 1
- **证据 PDF 页:** 324
> 原文在 PDF 第 324 页显式引用“Modules（III.81 §3）”。

### R7. 几何与组合群论 (IV.10)

- **对应英文:** Geometric and Combinatorial Group Theory
- **图谱节点:** `field-geometric-group-theory`
- **出现次数:** 1
- **证据 PDF 页:** 324
> 原文在 PDF 第 324 页显式引用“几何与组合群论（IV.10）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
