---
id: concept-quantum-groups
lang: cn
name: 量子群
name_other: Quantum Groups
name_cn: 量子群
name_en: Quantum Groups
kind: concept
kind_label: 数学概念
branch: algebra
branch_name: 代数
summary: 经典群或包络代数的非交换变形，连接表示论、可积系统和结理论。
summary_cn: 经典群或包络代数的非交换变形，连接表示论、可积系统和结理论。
summary_en: Quantum Groups is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Shahn Majid
- algebras
- coproduct
- counit
- antipode
- Hopf 代数
- noncommutative
- 群代数
- which 会非具有 be Abelian
- 量子群 Primer
- Poincaré 量子群
- monoidal
- tensor
- category
- 群 SL 2 ( C
- 傅里叶变换 F：H → H ∗
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: III.75
book_page: 272
book_page_end: 275
pdf_page: 295
pdf_page_end: 298
author: Shahn Majid
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 量子群
- Quantum Groups
- III.75
- 代数
- Algebra
- Shahn Majid
- algebras
- coproduct
- counit
- antipode
- Hopf 代数
- noncommutative
- 群代数
- which 会非具有 be Abelian
- 量子群 Primer
- Poincaré 量子群
- monoidal
- tensor
- category
- 群 SL 2 ( C
- 傅里叶变换 F：H → H ∗
source_synopsis_en: Quantum Groups is presented as a central concept associated with Algebra. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: Quantum Geometry
  title_cn: 量子几何
  pdf_page: 295
  book_page: 272
- number: '2'
  title_en: Quantum Symmetry
  title_cn: 量子对称性
  pdf_page: 296
  book_page: 273
- number: '3'
  title_en: Self-duality
  title_cn: 自对偶性
  pdf_page: 297
  book_page: 274
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: d5094b2dfc90e5773cf42a312b2414e9c1ae6474d03e9a05d56baddf881625b3
source_character_count: null
content_path: cn/algebra/concept-quantum-groups.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 量子群在本图中主要归入代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-braid-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“辫群（III.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 297
  count: 1
  evidence_en:
  - or Yang-Baxter relations among any three representations (see braid groups [III.4]). As a result, these quantum groups
    lead to knot and 3 - manifold invariants
- target: concept-categories
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“范畴（III.8）”，聚合 1 次。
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
- target: section-field-arithmetic-geometry-3-2-coordinate-rings-8d197d3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“Coordinate Rings（IV.5 §3.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
  evidence_en:
  - tion is discussed in detail in arithmetic geometry [IV.5 §3.2].) Let us call the resulting algebra C [ SL 2 ] . We can
    do the same for any subset X ⊂ C n that
- target: concept-curvature
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“曲率（III.13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 296
  count: 1
  evidence_en:
  - while the symmetric group S 3 naturally has constant curvature [III.13], much like a 3-sphere. Quantum Symmetry
- target: concept-differential-forms
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“微分形式与积分（III.16）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 296
  count: 1
  evidence_en:
  - dimensional Hopf algebras. Likewise, the notion of a complex of differential forms [III.16] (Ω, d ) makes sense over any
    algebra H as a proxy for a differential
- target: concept-duality
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“对偶性（III.19）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
  evidence_en:
  - tions (see, for example, the discussion of adjoint maps in duality [III.19]), a suitable map from X to Y gives rise to
    a map from C [Y] to C [X] . More precisely, the
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“傅里叶变换（III.27）”，聚合 1 次。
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
- target: section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“Homology Groups and the Cohomology Ring（IV.6 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 296
  count: 1
  evidence_en:
  - sense that involves the coproduct Δ . In this case both Ω and its cohomology [IV.6 §4] as a complex are super (or graded)
    quantum groups. The axioms of a (graded)
- target: section-concept-rings-ideals-modules-2-ideals-df68032
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“Ideals（III.81 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
  evidence_en:
  - the algebra of polynomials in four variables a , b , c , and d and quotient [I.3 §3.3] by the ideal [III.81 §2] generated
    by the polynomial ad - bc - 1. (This construc-
- target: concept-knot-polynomials
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“结多项式（III.44）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 297
  count: 1
  evidence_en:
  - III. Mathematical Concepts [III.44] (the Jones knot invariant comes from the example U q ( sl 2 ) , where sl 2 is the
    Lie algebra of the group
- target: section-concept-lie-theory-1-lie-groups-cacc2b5
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“Lie Groups（III.48 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
  evidence_en:
  - examples such as spheres, tori, and so forth, which are lie groups [III.48 §1] or objects closely related to Lie groups.
    If one wants to “quantize” geometry,
- target: section-field-operator-algebras-5-noncommutative-geometry-65f1726
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“Noncommutative Geometry（IV.15 §5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
  evidence_en:
  - approach to noncommutative geometry is discussed in operator algebras [IV.15 §5]. However, another approach is to note
    that geometry really grew out of
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“Quotients（I.3 §3.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
  evidence_en:
  - the algebra of polynomials in four variables a , b , c , and d and quotient [I.3 §3.3] by the ideal [III.81 §2] generated
    by the polynomial ad - bc - 1. (This construc-
- target: concept-tensor-products
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“张量积（III.89）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
  evidence_en:
  - and so on. Thus, Δ is defined on the generators by a sort of mixture of tensor products [III.89] and matrix multiplication.
- target: concept-varieties
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“量子群”显式引用“代数簇（III.95）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 295
  count: 1
  evidence_en:
  - a subset of C 4 , and indeed not just a subset but a variety [III.95]. The natural class of functions associated with
    this variety is the set of polynomials in four vari-
math_content_version: 0.5.0
source_catalog_id: concept-quantum-groups
definition_count: 8
theory_statement_count: 6
formula_count: 52
concept_marker_count: 16
expanded_reference_count: 15
formula_confidence:
  medium: 4
  high: 32
  low: 16
---

# 量子群

> English: **Quantum Groups**

## 概览

经典群或包络代数的非交换变形，连接表示论、可积系统和结理论。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**代数**
- 原书位置：**III.75**
- 书中页码：**272**
- PDF 页码：**295**
- 作者：**Shahn Majid**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 原文章节结构

- **1 量子几何** （PDF p.295）
- **2 量子对称性** （PDF p.296）
- **3 自对偶性** （PDF p.297）

## 直接联系

- **归属** → **代数**：量子群在本图中主要归入代数。
- **书内交叉引用** → **辫群**：原书在“量子群”中显式指向“辫群”（聚合 1 次）。
- **书内交叉引用** → **范畴**：原书在“量子群”中显式指向“范畴”（聚合 1 次）。
- **书内交叉引用** → **坐标环**：原书在“量子群”中显式指向“坐标环”（聚合 1 次）。
- **书内交叉引用** → **曲率**：原书在“量子群”中显式指向“曲率”（聚合 1 次）。
- **书内交叉引用** → **微分形式与积分**：原书在“量子群”中显式指向“微分形式与积分”（聚合 1 次）。
- **书内交叉引用** → **对偶性**：原书在“量子群”中显式指向“对偶性”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“量子群”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **同调群与上同调环**：原书在“量子群”中显式指向“同调群与上同调环”（聚合 1 次）。
- **书内交叉引用** → **理想**：原书在“量子群”中显式指向“理想”（聚合 1 次）。
- **书内交叉引用** → **结多项式**：原书在“量子群”中显式指向“结多项式”（聚合 1 次）。
- **书内交叉引用** → **李群**：原书在“量子群”中显式指向“李群”（聚合 1 次）。
- **书内交叉引用** → **非交换几何**：原书在“量子群”中显式指向“非交换几何”（聚合 1 次）。
- **书内交叉引用** → **商**：原书在“量子群”中显式指向“商”（聚合 1 次）。
- **书内交叉引用** → **张量积**：原书在“量子群”中显式指向“张量积”（聚合 1 次）。
- **书内交叉引用** → **代数簇**：原书在“量子群”中显式指向“代数簇”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 量子群：完整数学理论卡

> English: **Quantum Groups**

## 来源与覆盖

- **原书位置:** III.75
- **数学分支:** algebra
- **定义陈述:** 8
- **理论陈述:** 6
- **公式:** 52
- **概念标记:** 16
- **显式引用:** 15

## 严谨定义与定义性陈述

### D1. 群 SL 2 (C

- **英文术语:** group SL 2 (C
- **证据位置:** PDF p.295-298; confidence `high`

**中文结构化表述：** “群 SL 2 (C”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> For example, the group SL 2 (C) is defined as the set of 2 × 2 matrices (α β γ δ) of complex numbers such that αδ - βγ = 1.

### D2. coproduct

- **英文术语:** coproduct
- **证据位置:** PDF p.295-298; confidence `medium`

**中文结构化表述：** “coproduct”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The set SL 2 (C) × SL 2 (C) is a variety in C 8 and the matrix product depends in a polynomial way on the entries in the matrices, so we obtain an algebra homomorphism Δ : C [SL 2] → C [SL 2] ⊗ C [SL 2], which is known as the coproduct.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.295-298; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To understand what these expressions mean, bear in mind that Δ takes elements of C [SL 2] to elements of C [SL 2] ⊗ C [SL 2].

### D4. noncommutative

- **英文术语:** noncommutative
- **证据位置:** PDF p.295-298; confidence `high`

**中文结构化表述：** “noncommutative”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> For example, the quantum group C q [SL 2] is defined as the free associative noncommutative algebra on symbols a, b, c, and d modulo the relations ba = qab, bc = cb, ca = qac, dc = qcd, db = qbd, da = ad + (q - q - 1)bc, ad - q - 1 bc = 1.

### D5. tensor

- **英文术语:** tensor
- **证据位置:** PDF p.295-298; confidence `medium`

**中文结构化表述：** “tensor”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Extrapolating from these two examples, a general “quantum symmetry” means an algebra H equipped with further structure Δ that allows one to form a tensor product V ⊗ W of any two representations V, W of the algebra in an associative manner.

### D6. algebras

- **英文术语:** algebras
- **证据位置:** PDF p.295-298; confidence `medium`

**中文结构化表述：** “algebras”采用英文陈述中给出的记号。

**原文严谨表述：**

> This happens for a large class of examples, denoted by U q (g) and associated with all complex simple Lie algebras.

### D7. 傅里叶变换 F：H → H ∗

- **英文术语:** Fourier transform F : H → H ∗
- **证据位置:** PDF p.295-298; confidence `high`

**中文结构化表述：** “傅里叶变换 F：H → H ∗”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The Fourier transform F : H → H ∗ is defined as ∑ f a e a h F (h) = a and has many remarkable properties.

### D8. monoidal

- **英文术语:** monoidal
- **证据位置:** PDF p.295-298; confidence `high`

**中文结构化表述：** 原文将该对象命名为“monoidal”；严格条件见英文陈述。

**原文严谨表述：**

> A category of objects with a coherent notion of “tensor product” is called a monoidal (or tensor) category, and we have seen that this is the case for representations of quantum groups.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.295 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
ad -bc -
```

- **原始转写:** `ad -bc -`
- **英文上下文:** erated by the polynomial ad -bc -1. (This construc-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.295 · `high`

$$
X \subset \mathbb{C}^{n}
$$

- **原始转写:** `X ⊂Cn`
- **英文上下文:** We can do the same for any subset X ⊂Cnthat
- **转写说明:** clean mathematical typography

### F3. definition · PDF p.295 · `high`

$$
\phi ^{\ast}(p)(x) = p(\phi x)
$$

- **原始转写:** `φ∗(p)(x) = p(φx)`
- **英文上下文:** sense) and the resulting map from C[Y] to C[X] is an algebra homomorphism φ∗that satisfies the formula Going back to our example, the set SL2(C) has a group structure SL2(C) × SL2(C) →SL2(C) defined by the
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.295 · `high`

$$
x \in X \text{and} p \in \mathbb{C}[Y].
$$

- **原始转写:** `x ∈X and p ∈C[Y].`
- **英文上下文:** sense) and the resulting map from C[Y] to C[X] is an algebra homomorphism φ∗that satisfies the formula Going back to our example, the set SL2(C) has a group structure SL2(C) × SL2(C) →SL2(C) defined by the
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.295 · `high`

$$
(_{2}\mathbb{C})
$$

- **原始转写:** `2(C)`
- **英文上下文:** Going back to our example, the set SL2(C) has a group
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.295 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(_{2}\mathbb{C}) \to
```

- **原始转写:** `2(C) →`
- **英文上下文:** structure SL2(C) × SL2(C) →SL2(C) defined by the
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.295 · `low`

$$
(_{2}\mathbb{C}) \times
$$

- **原始转写:** `2(C) ×`
- **英文上下文:** structure SL2(C) × SL2(C) →SL2(C) defined by the
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.295 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\Delta :\mathbb{C}[
```

- **原始转写:** `Δ : C[`
- **英文上下文:** homomorphism Δ : C[SL2] →C[SL2]⊗C[SL2], which is
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F9. mathematical-expression · PDF p.295 · `high`

$$
]_{2}\otimes \mathbb{C}[
$$

- **原始转写:** `2]⊗C[`
- **英文上下文:** homomorphism Δ : C[SL2] →C[SL2]⊗C[SL2], which is
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.295 · `high`

$$
]_{2} \to \mathbb{C}[
$$

- **原始转写:** `2] →C[`
- **英文上下文:** homomorphism Δ : C[SL2] →C[SL2]⊗C[SL2], which is
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.295 · `high`

$$
\Delta a = a \otimes a + b \otimes c,
$$

- **原始转写:** `Δa = a ⊗a + b ⊗c,`
- **英文上下文:** is a shorthand way of saying that Δa = a ⊗a + b ⊗c,
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.295 · `high`

$$
)\Delta = (
$$

- **原始转写:** `)Δ = (`
- **英文上下文:** that (Δ ⊗id)Δ = (id ⊗Δ)Δ. To understand what these
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.295 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\otimes \Delta )\Delta
```

- **原始转写:** `⊗Δ)Δ`
- **英文上下文:** that (Δ ⊗id)Δ = (id ⊗Δ)Δ. To understand what these
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. definition · PDF p.295 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{\gamma \delta}
```

- **原始转写:** `γ δ)`
- **英文上下文:** corresponding algebras. For example, the group SL2(C) is defined as the set of 2 × 2 matrices (α β numbers such that αδ-βγ = 1. We can think of this as a subset of C4, and indeed not just a subset but a vari-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.295 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\alpha \delta -\beta \gamma =
```

- **原始转写:** `αδ-βγ =`
- **英文上下文:** numbers such that αδ-βγ = 1. We can think of this as
- **转写说明:** expression appears truncated

### F16. equation-or-identity · PDF p.296 · `high`

$$
\Omega ^{0} = H
$$

- **原始转写:** `Ω0= H`
- **英文上下文:** ciative algebra generated by Ω0= H and Ω1, but one
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.296 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
ϵ :\mathbb{C}[
```

- **原始转写:** `ϵ : C[`
- **英文上下文:** C[SL2]. There is a counit map ϵ : C[SL2] →k, which
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. mathematical-expression · PDF p.296 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
]_{2} \to k
```

- **原始转写:** `2] →k`
- **英文上下文:** C[SL2]. There is a counit map ϵ : C[SL2] →k, which
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. mathematical-expression · PDF p.296 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S :\mathbb{C}[
```

- **原始转写:** `S : C[`
- **英文上下文:** S : C[SL2] →C[SL2], which corresponds to the group
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. definition · PDF p.296 · `medium`

$$
(H, \Delta, ϵ, S)
$$

- **原始转写:** `(H, Δ, ϵ, S)`
- **英文上下文:** Definition. A Hopf algebra over a field k is a quadruple in 1947 precisely to express the structure of the cohomology ring of a group, so this result brings us back full circle to the origins of the subject. For most quan-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.296 · `high`

$$
\mathbb{C}_{q}[G]
$$

- **原始转写:** `Cq[G]`
- **英文上下文:** tum groups, including all the Cq[G], one has a natural
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.296 · `high`

$$
\Delta : H \to H \otimes H, ϵ : H \to k
$$

- **原始转写:** `Δ : H →H ⊗H, ϵ : H →k`
- **英文上下文:** (ii) Δ : H →H ⊗H, ϵ : H →k are algebra homo-
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.296 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(ϵ \otimes id)\Delta = (id \otimes ϵ)\Delta =
```

- **原始转写:** `(ϵ ⊗id)Δ = (id ⊗ϵ)Δ =`
- **英文上下文:** morphisms such that (Δ ⊗id)Δ = (id ⊗Δ)Δ and not merely a Hopf algebra but has additional structure analogous to that of a Lie group. (iii) S : H →H is a linear map such that m(id ⊗S)Δ =
- **转写说明:** expression appears truncated

### F24. mathematical-expression · PDF p.296 · `high`

$$
S : H \to H
$$

- **原始转写:** `S : H →H`
- **英文上下文:** (iii) S : H →H is a linear map such that m(id ⊗S)Δ =
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.296 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\otimes S)\Delta =
```

- **原始转写:** `⊗S)Δ =`
- **英文上下文:** (iii) S : H →H is a linear map such that m(id ⊗S)Δ =
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. equation-or-identity · PDF p.296 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)\Delta = 1ϵ
```

- **原始转写:** `)Δ = 1ϵ`
- **英文上下文:** m(S⊗id)Δ = 1ϵ, where m is the product operation
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. equation-or-identity · PDF p.296 · `high`

$$
(\Delta f )(g, h) = f(gh) \text{for} f \in k(G) \text{and} g, h \in G
$$

- **原始转写:** `(Δf)(g, h) = f(gh) for f ∈k(G) and g, h ∈G`
- **英文上下文:** tions on G with pointwise product and a coproduct sense over any field. The second is that nowhere did derived from a group, then it certainly is commutative into a function of two variables, and one may check
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.296 · `medium`

$$
k(G)\otimes k(G) \text{and} k(G\times G)
$$

- **原始转写:** `k(G)⊗k(G) and k(G×G)`
- **英文上下文:** tions on G with pointwise product and a coproduct sense over any field. The second is that nowhere did derived from a group, then it certainly is commutative into a function of two variables, and one may check
- **转写说明:** fragment, residual prose, or long multi-line expression

### F29. mathematical-expression · PDF p.296 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\Omega ^{1},
```

- **原始转写:** `(Ω1,`
- **英文上下文:** translation-invariant complexes (Ω1, d) on any finite
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F30. equation-or-identity · PDF p.296 · `medium`

$$
db =ba qbd, da = qab, bc = ad = + cb, ca (q -q^{-} =^{1})bc, ad qac, dc - =q qcd,^{- 1}bc = 1.
$$

- **原始转写:** `db =ba qbd, da = qab, bc = ad = + cb, ca (q -q- =1)bc, ad qac, dc - =q qcd,-1bc = 1.`
- **英文上下文:** while the symmetric group S3 naturally has constant curvature [III.13], much like a 3-sphere. This forms a Hopf algebra with Δ given by the same Symmetry in mathematics is usually expressed as the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F31. mathematical-expression · PDF p.296 · `high`

$$
: H \to k
$$

- **原始转写:** `: H →k`
- **英文上下文:** answer is that one begins by observing that a group G gration is a linear map can act on several objects at the same time. If a group invariant in a certain sense that involves Δ. If it exists,
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.296 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X \times Y, with g(x, y) = (gx, gy)
```

- **原始转写:** `X × Y, with g(x, y) = (gx, gy)`
- **英文上下文:** acts on two objects X and Y, then it also acts on their it is unique up to a scalar multiple, and it does indeed exist in most cases of interest, including all finitewe are making implicit use of a diagonal or “duplica-
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.296 · `high`

$$
\Delta : G \to G \times G
$$

- **原始转写:** `Δ : G →G × G`
- **英文上下文:** tion” map Δ : G →G × G, which duplicates a group
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.297 · `high`

$$
(_{2}\mathbb{C})
$$

- **原始转写:** `2(C)`
- **英文上下文:** SL2(C)). The parameter q can usefully be regarded here
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.297 · `high`

$$
\Delta g = g \otimes g
$$

- **原始转写:** `Δg = g ⊗g`
- **英文上下文:** from Δg = g ⊗g on the basis elements to a map from
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.297 · `high`

$$
\eta : k \to H
$$

- **原始转写:** `η : k →H`
- **英文上下文:** in terms of linear maps m : H ⊗H →k and η : k →H
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.297 · `high`

$$
m : H \otimes H \to k
$$

- **原始转写:** `m : H ⊗H →k`
- **英文上下文:** in terms of linear maps m : H ⊗H →k and η : k →H
- **转写说明:** clean mathematical typography

### F38. equation-or-identity · PDF p.297 · `high`

$$
\Delta \xi = \xi \otimes 1 + 1 \otimes \xi
$$

- **原始转写:** `Δξ = ξ ⊗1 + 1 ⊗ξ`
- **英文上下文:** coproduct Δξ = ξ ⊗1 + 1 ⊗ξ “sharing out” an element
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.297 · `high`

$$
h(v \otimes w) = (\Delta h)(v \otimes w)
$$

- **原始转写:** `h(v ⊗w) = (Δh)(v ⊗w)`
- **英文上下文:** sor product V ⊗W of any two representations V, W of the algebra in an associative manner. An element h ∈H acts on v ∈V and another part on w ∈W. This is a second route to the Hopf algebra axioms we gave in
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.297 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(kG)^{\ast} =
```

- **原始转写:** `(kG)∗=`
- **英文上下文:** above are dually paired, while if G is finite then (kG)∗=
- **转写说明:** expression appears truncated

### F41. mathematical-expression · PDF p.297 · `high`

$$
{f^{a} }
$$

- **原始转写:** `{fa}`
- **英文上下文:** basis {ea}, let H∗have a dual basis {fa}, and let
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.297 · `high`

$$
{e_{a}}
$$

- **原始转写:** `{ea}`
- **英文上下文:** basis {ea}, let H∗have a dual basis {fa}, and let
- **转写说明:** clean mathematical typography

### F43. definition · PDF p.297 · `high`

$$
F : H \to H^{\ast}
$$

- **原始转写:** `F : H →H∗`
- **英文上下文:** Fourier transform F : H →H∗is defined as
- **转写说明:** clean mathematical typography

### F44. equation-or-identity · PDF p.297 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(h) =
```

- **原始转写:** `F(h) =`
- **英文上下文:** fa eah a and has many remarkable properties. A special case is
- **转写说明:** expression appears truncated

### F45. transform · PDF p.297 · `high`

$$
F : k(G) \to kG
$$

- **原始转写:** `F : k(G) →kG`
- **英文上下文:** a Fourier transform F : k(G) →kG for any finite group
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.297 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
kG ≊k(^
```

- **原始转写:** `kG ≊k(^`
- **英文上下文:** be Abelian, then kG ≊k(^
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F47. transform · PDF p.297 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
kG ≊k(
```

- **原始转写:** `kG ≊k(`
- **英文上下文:** a Fourier transform F : k(G) →kG for any finite group G, which does not have to be Abelian. If G happens to G), where ^ G is the group of
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F48. equation-or-identity · PDF p.298 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= -^{2}1.
```

- **原始转写:** `2= -1.`
- **英文上下文:** the last equality following from the fact that i2= -1.
- **转写说明:** clean mathematical typography

### F49. definition · PDF p.298 · `high`

$$
\mathbb{C}[\mathbb{R}^{3}>◁\mathbb{R}]_{\lambda} ▶◁U(so(1, 3)),
$$

- **原始转写:** `C[R3>◁R]λ ▶◁U(so(1, 3)),`
- **英文上下文:** mechanics. An example, which is written fundamental theorem of algebra [V.13]. Another way to define a complex number is to say is the so-called Poincaré quantum group of a certain
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.298 · `high`

$$
(a, b)+(c, d) = (a+c, b+d)
$$

- **原始转写:** `(a, b)+(c, d) = (a+c, b+d)`
- **英文上下文:** numbers is simple, and exactly what one does when This quantum group can also be interpreted as the quantization of a particle moving in a curved geomever, it is less obvious how to multiply: the product of
- **转写说明:** clean mathematical typography

### F51. definition · PDF p.298 · `high`

$$
(a, b) \text{and} (c, d) is (ac -bd, ad + bc)
$$

- **原始转写:** `(a, b) and (c, d) is (ac -bd, ad + bc)`
- **英文上下文:** ever, it is less obvious how to multiply: the product of etry with black-hole-like features. In essence, the selfduality of quantum groups provides a paradigm for an odd definition unless one goes back to thinking of
- **转写说明:** clean mathematical typography

### F52. definition · PDF p.298 · `high`

$$
(a, b) \text{and} (c, d) as a + ib \text{and} c + id.
$$

- **原始转写:** `(a, b) and (c, d) as a + ib and c + id.`
- **英文上下文:** an odd definition unless one goes back to thinking of “toy models” of the unification of gravity (as spacetime geometry) and quantum theory. Nevertheless, the second definition draws our atten-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.295-298 · `medium`

**中文导读：** 这是“量子群”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This noncommutativity underlies Heisenberg’s “uncertainty principle,” but it also suggests the need for a more general notion of geometry in which coordinates need not commute.

### T2. 公式性陈述 · PDF p.295-298 · `medium`

**中文导读：** 这是“量子群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More precisely, the map φ from X to Y has to be polynomial (in a suitable sense) and the resulting map from C [Y] to C [X] is an algebra homomorphism φ ∗ that satisfies the formula φ ∗ (p)(x) = p(φx) for every x ∈ X and p ∈ C [Y].

### T3. 公式性陈述 · PDF p.295-298 · `medium`

**中文导读：** 这是“量子群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (The algebra C [SL 2] ⊗ C [SL 2] is isomorphic to C [SL 2 × SL 2].) It turns out that Δ can be expressed by the formula a b a b a b. Δ = ⊗ c d c d c d This formula needs a word or two of explanation: the variables a, b, c, and d are the four generators of the algebra of polynomials in four variables (and hence of its quotient by ad - bc - 1), and the right-hand side is a shorthand way of saying that Δ a = a ⊗ a + b ⊗ c, and so on.

### T4. 公式性陈述 · PDF p.295-298 · `medium`

**中文导读：** 这是“量子群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> There is a counit map ϵ : C [SL 2] → k, which corresponds to the group identity, and an antipode map S : C [SL 2] → C [SL 2], which corresponds to the group inversion.

### T5. 公式性陈述 · PDF p.295-298 · `medium`

**中文导读：** 这是“量子群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This forms a Hopf algebra with Δ given by the same formula as it is for C [SL 2] and with suitable maps ϵ and S.

### T6. 公式性陈述 · PDF p.295-298 · `medium`

**中文导读：** 这是“量子群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One can write out the requirement (i) of a unital algebra H in terms of linear maps m : H ⊗ H → k and η : k → H (here η specifies the identity element of H as the image of 1 ∈ k) that have to obey some straightforward commutative diagrams.


## 数学概念清单

- **Shahn Majid — Shahn Majid** · PDF p.295
- **algebras — algebras** · PDF p.295
- **coproduct — coproduct** · PDF p.295
- **counit — counit** · PDF p.296
- **antipode — antipode** · PDF p.296
- **Hopf 代数 — Hopf algebra** · PDF p.296
- **noncommutative — noncommutative** · PDF p.296
- **群代数 — group algebra** · PDF p.297
- **which 会非具有 be Abelian — which does not have to be Abelian** · PDF p.297
- **量子群 Primer — A Quantum Groups Primer** · PDF p.298
- **Poincaré 量子群 — Poincaré quantum group** · PDF p.298
- **monoidal — monoidal** · PDF p.298
- **tensor — tensor** · PDF p.298
- **category — category** · PDF p.298
- **群 SL 2 (C — group SL 2 (C** · PDF p.295
- **傅里叶变换 F：H → H ∗ — Fourier transform F : H → H ∗** · PDF p.295

## 展开的原书交叉引用

### R1. Quotients (I.3 §3.3)

- **对应英文:** Quotients
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b`
- **出现次数:** 1
- **证据 PDF 页:** 295
> 原文在 PDF 第 295 页显式引用“Quotients（I.3 §3.3）”。

### R2. 曲率 (III.13)

- **对应英文:** Curvature
- **图谱节点:** `concept-curvature`
- **出现次数:** 1
- **证据 PDF 页:** 296
> 原文在 PDF 第 296 页显式引用“曲率（III.13）”。

### R3. 微分形式与积分 (III.16)

- **对应英文:** Differential Forms and Integration
- **图谱节点:** `concept-differential-forms`
- **出现次数:** 1
- **证据 PDF 页:** 296
> 原文在 PDF 第 296 页显式引用“微分形式与积分（III.16）”。

### R4. 对偶性 (III.19)

- **对应英文:** Duality
- **图谱节点:** `concept-duality`
- **出现次数:** 1
- **证据 PDF 页:** 295
> 原文在 PDF 第 295 页显式引用“对偶性（III.19）”。

### R5. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 297
> 原文在 PDF 第 297 页显式引用“傅里叶变换（III.27）”。

### R6. 辫群 (III.4)

- **对应英文:** Braid Groups
- **图谱节点:** `concept-braid-groups`
- **出现次数:** 1
- **证据 PDF 页:** 297
> 原文在 PDF 第 297 页显式引用“辫群（III.4）”。

### R7. 结多项式 (III.44)

- **对应英文:** Knot Polynomials
- **图谱节点:** `concept-knot-polynomials`
- **出现次数:** 1
- **证据 PDF 页:** 297
> 原文在 PDF 第 297 页显式引用“结多项式（III.44）”。

### R8. Lie Groups (III.48 §1)

- **对应英文:** Lie Groups
- **图谱节点:** `section-concept-lie-theory-1-lie-groups-cacc2b5`
- **出现次数:** 1
- **证据 PDF 页:** 295
> 原文在 PDF 第 295 页显式引用“Lie Groups（III.48 §1）”。

### R9. 范畴 (III.8)

- **对应英文:** Categories
- **图谱节点:** `concept-categories`
- **出现次数:** 1
- **证据 PDF 页:** 297
> 原文在 PDF 第 297 页显式引用“范畴（III.8）”。

### R10. Ideals (III.81 §2)

- **对应英文:** Ideals
- **图谱节点:** `section-concept-rings-ideals-modules-2-ideals-df68032`
- **出现次数:** 1
- **证据 PDF 页:** 295
> 原文在 PDF 第 295 页显式引用“Ideals（III.81 §2）”。

### R11. 张量积 (III.89)

- **对应英文:** Tensor Products
- **图谱节点:** `concept-tensor-products`
- **出现次数:** 1
- **证据 PDF 页:** 295
> 原文在 PDF 第 295 页显式引用“张量积（III.89）”。

### R12. 代数簇 (III.95)

- **对应英文:** Varieties
- **图谱节点:** `concept-varieties`
- **出现次数:** 1
- **证据 PDF 页:** 295
> 原文在 PDF 第 295 页显式引用“代数簇（III.95）”。

### R13. Noncommutative Geometry (IV.15 §5)

- **对应英文:** Noncommutative Geometry
- **图谱节点:** `section-field-operator-algebras-5-noncommutative-geometry-65f1726`
- **出现次数:** 1
- **证据 PDF 页:** 295
> 原文在 PDF 第 295 页显式引用“Noncommutative Geometry（IV.15 §5）”。

### R14. Coordinate Rings (IV.5 §3.2)

- **对应英文:** Coordinate Rings
- **图谱节点:** `section-field-arithmetic-geometry-3-2-coordinate-rings-8d197d3`
- **出现次数:** 1
- **证据 PDF 页:** 295
> 原文在 PDF 第 295 页显式引用“Coordinate Rings（IV.5 §3.2）”。

### R15. Homology Groups and the Cohomology Ring (IV.6 §4)

- **对应英文:** Homology Groups and the Cohomology Ring
- **图谱节点:** `section-field-algebraic-topology-4-homology-groups-and-the-cohomology-ring-66693a7`
- **出现次数:** 1
- **证据 PDF 页:** 296
> 原文在 PDF 第 296 页显式引用“Homology Groups and the Cohomology Ring（IV.6 §4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
