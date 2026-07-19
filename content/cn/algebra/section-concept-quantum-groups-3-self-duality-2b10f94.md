---
id: section-concept-quantum-groups-3-self-duality-2b10f94
lang: cn
name: 自对偶性
name_other: Self-duality
name_cn: 自对偶性
name_en: Self-duality
kind: section
kind_label: 原文章节
branch: algebra
branch_name: 代数
summary: 本节围绕“自对偶性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“量子群”以及代数知识体系中的位置。
summary_cn: 本节围绕“自对偶性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“量子群”以及代数知识体系中的位置。
summary_en: Within “Quantum Groups,” this section develops the topic's definitions, questions, examples, and conceptual relationships
  for “Self-duality.” It is indexed as part of Algebra and connected to the source hierarchy and every explicit cross-reference
  detected in the book.
intuition: ''
objects:
- which 会非具有 be Abelian
- 量子群 Primer
- Poincaré 量子群
- monoidal
- tensor
- category
- 傅里叶变换 F：H → H ∗
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？
section: III.75 §3
book_page: 274
book_page_end: 275
pdf_page: 297
pdf_page_end: 298
author: Shahn Majid
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#f472b6'
keywords:
- 自对偶性
- Self-duality
- III.75 §3
- 量子群
- Quantum Groups
- which 会非具有 be Abelian
- 量子群 Primer
- Poincaré 量子群
- monoidal
- tensor
- category
- 傅里叶变换 F：H → H ∗
source_synopsis_en: ''
outline: []
parent: concept-quantum-groups
parent_article: concept-quantum-groups
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 6133cfe209643502b562b0610ae1bc433ff6647964529a83241505f968ba7134
source_character_count: 4190
content_path: cn/algebra/section-concept-quantum-groups-3-self-duality-2b10f94.md
relations:
- target: concept-quantum-groups
  type: belongs_to
  label: 归属
  note: “自对偶性”是“量子群”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-categories
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“自对偶性”显式引用“范畴（III.8）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 297
  count: 1
  evidence_en:
  - A third point of view is that Hopf algebras are the next simplest category [III.8] after Abelian groups of structures
    that admit a fourier transform [III.27]. It is not
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“自对偶性”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 297
  count: 1
  evidence_en:
  - simplest category [III.8] after Abelian groups of structures that admit a fourier transform [III.27]. It is not immediately
    obvious, but the axioms (i)-(iii) in the def-
math_content_version: 0.5.0
source_catalog_id: section-concept-quantum-groups-3-self-duality-2b10f94
definition_count: 2
theory_statement_count: 1
formula_count: 15
concept_marker_count: 7
expanded_reference_count: 2
formula_confidence:
  high: 11
  low: 4
---

# 自对偶性

> English: **Self-duality**

## 概览

本节围绕“自对偶性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“量子群”以及代数知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**代数**
- 原书位置：**III.75 §3**
- 书中页码：**274**
- PDF 页码：**297**
- 作者：**Shahn Majid**
- 所属文章：**量子群** / Quantum Groups

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？
- 不同结构何时同构？

## 直接联系

- **归属** → **量子群**：“自对偶性”是“量子群”之下的原文章节节点。
- **书内交叉引用** → **范畴**：原书在“自对偶性”中显式指向“范畴”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“自对偶性”中显式指向“傅里叶变换”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Self-duality：完整数学理论卡

> English: **Self-duality**

## 来源与覆盖

- **原书位置:** III.75 §3
- **数学分支:** algebra
- **定义陈述:** 2
- **理论陈述:** 1
- **公式:** 15
- **概念标记:** 7
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. 傅里叶变换 F：H → H ∗

- **英文术语:** Fourier transform F : H → H ∗
- **证据位置:** PDF p.297-298; confidence `high`

**中文结构化表述：** “傅里叶变换 F：H → H ∗”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The Fourier transform F : H → H ∗ is defined as ∑ f a e a h F (h) = a and has many remarkable properties.

### D2. monoidal

- **英文术语:** monoidal
- **证据位置:** PDF p.297-298; confidence `high`

**中文结构化表述：** 原文将该对象命名为“monoidal”；严格条件见英文陈述。

**原文严谨表述：**

> A category of objects with a coherent notion of “tensor product” is called a monoidal (or tensor) category, and we have seen that this is the case for representations of quantum groups.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.297 · `high`

$$
\eta : k \to H
$$

- **原始转写:** `η : k →H`
- **英文上下文:** in terms of linear maps m : H ⊗H →k and η : k →H
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.297 · `high`

$$
m : H \otimes H \to k
$$

- **原始转写:** `m : H ⊗H →k`
- **英文上下文:** in terms of linear maps m : H ⊗H →k and η : k →H
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.297 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(kG)^{\ast} =
```

- **原始转写:** `(kG)∗=`
- **英文上下文:** above are dually paired, while if G is finite then (kG)∗=
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.297 · `high`

$$
{f^{a} }
$$

- **原始转写:** `{fa}`
- **英文上下文:** basis {ea}, let H∗have a dual basis {fa}, and let
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.297 · `high`

$$
{e_{a}}
$$

- **原始转写:** `{ea}`
- **英文上下文:** basis {ea}, let H∗have a dual basis {fa}, and let
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.297 · `high`

$$
F : H \to H^{\ast}
$$

- **原始转写:** `F : H →H∗`
- **英文上下文:** Fourier transform F : H →H∗is defined as
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.297 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(h) =
```

- **原始转写:** `F(h) =`
- **英文上下文:** fa eah a and has many remarkable properties. A special case is
- **转写说明:** expression appears truncated

### F8. transform · PDF p.297 · `high`

$$
F : k(G) \to kG
$$

- **原始转写:** `F : k(G) →kG`
- **英文上下文:** a Fourier transform F : k(G) →kG for any finite group
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.297 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
kG ≊k(^
```

- **原始转写:** `kG ≊k(^`
- **英文上下文:** be Abelian, then kG ≊k(^
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. transform · PDF p.297 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
kG ≊k(
```

- **原始转写:** `kG ≊k(`
- **英文上下文:** a Fourier transform F : k(G) →kG for any finite group G, which does not have to be Abelian. If G happens to G), where ^ G is the group of
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. equation-or-identity · PDF p.298 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -^{2}1.
```

- **原始转写:** `2= -1.`
- **英文上下文:** the last equality following from the fact that i2= -1.
- **转写说明:** clean mathematical typography

### F12. definition · PDF p.298 · `high`

$$
\mathbb{C}[\mathbb{R}^{3}>◁\mathbb{R}]_{\lambda} ▶◁U(so(1, 3)),
$$

- **原始转写:** `C[R3>◁R]λ ▶◁U(so(1, 3)),`
- **英文上下文:** mechanics. An example, which is written fundamental theorem of algebra [V.13]. Another way to define a complex number is to say is the so-called Poincaré quantum group of a certain
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.298 · `high`

$$
(a, b)+(c, d) = (a+c, b+d)
$$

- **原始转写:** `(a, b)+(c, d) = (a+c, b+d)`
- **英文上下文:** numbers is simple, and exactly what one does when This quantum group can also be interpreted as the quantization of a particle moving in a curved geomever, it is less obvious how to multiply: the product of
- **转写说明:** clean mathematical typography

### F14. definition · PDF p.298 · `high`

$$
(a, b) \text{and} (c, d) is (ac -bd, ad + bc)
$$

- **原始转写:** `(a, b) and (c, d) is (ac -bd, ad + bc)`
- **英文上下文:** ever, it is less obvious how to multiply: the product of etry with black-hole-like features. In essence, the selfduality of quantum groups provides a paradigm for an odd definition unless one goes back to thinking of
- **转写说明:** clean mathematical typography

### F15. definition · PDF p.298 · `high`

$$
(a, b) \text{and} (c, d) as a + ib \text{and} c + id.
$$

- **原始转写:** `(a, b) and (c, d) as a + ib and c + id.`
- **英文上下文:** an odd definition unless one goes back to thinking of “toy models” of the unification of gravity (as spacetime geometry) and quantum theory. Nevertheless, the second definition draws our atten-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.297-298 · `medium`

**中文导读：** 这是“Self-duality”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One can write out the requirement (i) of a unital algebra H in terms of linear maps m : H ⊗ H → k and η : k → H (here η specifies the identity element of H as the image of 1 ∈ k) that have to obey some straightforward commutative diagrams.


## 数学概念清单

- **which 会非具有 be Abelian — which does not have to be Abelian** · PDF p.297
- **量子群 Primer — A Quantum Groups Primer** · PDF p.298
- **Poincaré 量子群 — Poincaré quantum group** · PDF p.298
- **monoidal — monoidal** · PDF p.298
- **tensor — tensor** · PDF p.298
- **category — category** · PDF p.298
- **傅里叶变换 F：H → H ∗ — Fourier transform F : H → H ∗** · PDF p.297

## 展开的原书交叉引用

### R1. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 297
> 原文在 PDF 第 297 页显式引用“傅里叶变换（III.27）”。

### R2. 范畴 (III.8)

- **对应英文:** Categories
- **图谱节点:** `concept-categories`
- **出现次数:** 1
- **证据 PDF 页:** 297
> 原文在 PDF 第 297 页显式引用“范畴（III.8）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
