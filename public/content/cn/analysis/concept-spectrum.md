---
id: concept-spectrum
lang: cn
name: 谱
name_other: Spectrum
name_cn: 谱
name_en: Spectrum
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 把特征值概念推广到无限维算子，描述可逆性、振动模式和能级。
summary_cn: 把特征值概念推广到无限维算子，描述可逆性、振动模式和能级。
summary_en: Spectrum is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- G. R. Allan
- 算子
- eigenvector
- eigenvalue
- characteristic poly
- nomial
- 连续线性算子
- supremum norm
- multiplication oper
- ator
- invertible
- injective
- surjective
- 连续
- 非
- finite-dimensional
- 谱
- bounded
- closed
- compact
- 厄米算子
- 引言 Hilbert 空间
- any
- 厄米
- every
- characters
- distinct
- 会
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.86
book_page: 294
book_page_end: 295
pdf_page: 317
pdf_page_end: 318
author: G. R. Allan
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 谱
- Spectrum
- III.86
- 分析
- Analysis
- G. R. Allan
- 算子
- eigenvector
- eigenvalue
- characteristic poly
- nomial
- 连续线性算子
- supremum norm
- multiplication oper
- ator
- invertible
- injective
- surjective
- 连续
- 非
- finite-dimensional
- bounded
- closed
- compact
- 厄米算子
- 引言 Hilbert 空间
- any
- 厄米
- every
- characters
- distinct
- 会
source_synopsis_en: Spectrum is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 8a2a6ad05702b89dace80a9e2eae8540272d9f8512c43a997ad5f282705b8c5a
source_character_count: null
content_path: cn/analysis/concept-spectrum.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 谱在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-compactness
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱”显式引用“紧致性与紧化（III.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - 'It is easy to show that the spectrum is always a bounded and closed (i.e., compact [III.9]) subset of C . A rather deeper
    fact is that it is never empty: that is,'
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱”显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - on a vector space [I.3 §2.3], the notions of eigenvalue and eigenvector [I.3 §4.3] play an important role. Recall that
    if V is a vector space (over R or C ) and
- target: result-fundamental-algebra
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱”显式引用“代数基本定理（V.13）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - stant complex polynomial has a root (the so-called fundamental theorem of algebra [V.13]), it follows that every linear
    operator on a finite-dimensional, complex
- target: concept-hilbert-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱”显式引用“希尔伯特空间（III.37）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  - 318
  count: 2
  evidence_en:
  - implication is no longer valid. Example 2. Let H be the hilbert space [III.37] ℓ 2 that consists of all sequences (ξ n
    ) n ⩾ 1 of complex numbers
  - to some (and hence every ) orthonormal basis [III.37], S is represented by a Hermitian matrix (i.e., a matrix A with A
    = ¯
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - invertible. That is proved by applying liouville’s theorem [I.3 §5.6] to the analytic operator-valued function λ ↦ (λI
    - T) - 1 , defined for λ not in the spectrum of T .
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱”显式引用“Linear Maps and Matrices（I.3 §4.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - G. R. Allan In the theory of linear maps [I.3 §4.2], or operators , on a vector space [I.3 §2.3], the notions of eigen-
- target: concept-linear-operators
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱”显式引用“线性算子及其性质（III.50）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - The linear operators that arise in analysis usually act on infinite-dimensional spaces (see [III.50]). We consider continuous
    linear operators acting on a complex
- target: concept-banach-spaces
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱”显式引用“赋范空间与巴拿赫空间（III.62）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - sider continuous linear operators acting on a complex banach space [III.62]; these will be referred to simply as operators
    (even though not all linear operators on
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“谱”显式引用“Vector Spaces（I.3 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 317
  count: 1
  evidence_en:
  - In the theory of linear maps [I.3 §4.2], or operators , on a vector space [I.3 §2.3], the notions of eigenvalue and eigenvector
    [I.3 §4.3] play an important
math_content_version: 0.5.0
source_catalog_id: concept-spectrum
definition_count: 7
theory_statement_count: 5
formula_count: 50
concept_marker_count: 28
expanded_reference_count: 9
formula_confidence:
  low: 13
  high: 29
  medium: 8
---

# 谱

> English: **Spectrum**

## 概览

把特征值概念推广到无限维算子，描述可逆性、振动模式和能级。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.86**
- 书中页码：**294**
- PDF 页码：**317**
- 作者：**G. R. Allan**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：谱在本图中主要归入分析。
- **书内交叉引用** → **紧致性与紧化**：原书在“谱”中显式指向“紧致性与紧化”（聚合 1 次）。
- **书内交叉引用** → **特征值与特征向量**：原书在“谱”中显式指向“特征值与特征向量”（聚合 1 次）。
- **书内交叉引用** → **代数基本定理**：原书在“谱”中显式指向“代数基本定理”（聚合 1 次）。
- **书内交叉引用** → **希尔伯特空间**：原书在“谱”中显式指向“希尔伯特空间”（聚合 2 次）。
- **书内交叉引用** → **全纯函数**：原书在“谱”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **线性映射与矩阵**：原书在“谱”中显式指向“线性映射与矩阵”（聚合 1 次）。
- **书内交叉引用** → **线性算子及其性质**：原书在“谱”中显式指向“线性算子及其性质”（聚合 1 次）。
- **书内交叉引用** → **赋范空间与巴拿赫空间**：原书在“谱”中显式指向“赋范空间与巴拿赫空间”（聚合 1 次）。
- **书内交叉引用** → **向量空间**：原书在“谱”中显式指向“向量空间”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 谱：完整数学理论卡

> English: **The Spectrum**

## 来源与覆盖

- **原书位置:** III.86
- **数学分支:** analysis
- **定义陈述:** 7
- **理论陈述:** 5
- **公式:** 50
- **概念标记:** 28
- **显式引用:** 9

## 严谨定义与定义性陈述

### D1. invertible

- **英文术语:** invertible
- **证据位置:** PDF p.317-318; confidence `high`

**中文结构化表述：** invertible 的充要条件为：there is some operator S on X for which ST = TS = I (here, ST is the composition of S and T, and I is the identity operator on X)。

**原文严谨表述：**

> Then T is said to be invertible if and only if there is some operator S on X for which ST = TS = I (here, ST is the composition of S and T, and I is the identity operator on X).

### D2. invertible

- **英文术语:** invertible
- **证据位置:** PDF p.317-318; confidence `medium`

**中文结构化表述：** invertible 的充要条件为：T is both injective (i.e., T(x) = 0 only for x = 0) and surjective (i.e., T(X) = X)。

**原文严谨表述：**

> It can be shown that T is invertible if and only if T is both injective (i.e., T(x) = 0 only for x = 0) and surjective (i.e., T(X) = X).

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.317-318; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Let H be the hilbert space [III.37] ℓ 2 that consists of all sequences (ξ n) n ⩾ 1 of complex numbers n ⩾ 1 | ξ n | 2 < ∞.

### D4. invertible

- **英文术语:** invertible
- **证据位置:** PDF p.317-318; confidence `medium`

**中文结构化表述：** “invertible”采用英文陈述中给出的记号。

**原文严谨表述：**

> The spectrum of T, denoted by Sp T (or σ(T)), is the set of all complex numbers λ such that T - λI is not invertible.

### D5. 连续

- **英文术语:** continuous
- **证据位置:** PDF p.317-318; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“连续”： ⟨ Tx, y ⟩= ⟨ x, Ty ⟩ for every x and y in H 。

**原文严谨表述：**

> A continuous linear operator T on H is called Hermitian if ⟨ Tx, y ⟩= ⟨ x, Ty ⟩ for every x and y in H.

### D6. 厄米

- **英文术语:** Hermitian
- **证据位置:** PDF p.317-318; confidence `medium`

**中文结构化表述：** “厄米”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (i) If H is finite dimensional, then a linear operator S on H is Hermitian if and only if, with respect to some (and hence every) orthonormal basis [III.37], S is represented by a Hermitian matrix (i.e., a matrix A with A = ¯ A T).

### D7. 厄米

- **英文术语:** Hermitian
- **证据位置:** PDF p.317-318; confidence `medium`

**中文结构化表述：** 厄米 的充要条件为：u is real-valued。

**原文严谨表述：**

> Then M u is Hermitian if and only if u is real-valued.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.317 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(t) =
```

- **原始转写:** `f(t) =`
- **英文上下文:** t. But then f(t) = 0 for all t ̸= λ, so that, since
- **转写说明:** expression appears truncated

### F2. equation-or-identity · PDF p.317 · `high`

$$
t \ne \lambda
$$

- **原始转写:** `t ̸= λ`
- **英文上下文:** t. But then f(t) = 0 for all t ̸= λ, so that, since
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.317 · `medium`

$$
f(t) \equiv
$$

- **原始转写:** `f(t) ≡`
- **英文上下文:** III. Mathematical Concepts t. But then f(t) = 0 for all t ̸= λ, so that, since So, for this choice of u, the operator Mu has no eigenvalue.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.317 · `high`

$$
TS = I
$$

- **原始转写:** `TS = I`
- **英文上下文:** TS = I (here, ST is the composition of S and T, and I
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.317 · `high`

$$
T : V \to V
$$

- **原始转写:** `T : V →V`
- **英文上下文:** if T : V →V is a linear mapping, then an eigenvector
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.317 · `high`

$$
T(e) = \lambda e
$$

- **原始转写:** `T(e) = λe`
- **英文上下文:** of T is a nonzero vector e in V such that T(e) = λe for
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.317 · `high`

$$
T(x) = 0
$$

- **原始转写:** `T(x) = 0`
- **英文上下文:** invertible if and only if T is both injective (i.e., T(x) = 0
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.317 · `high`

$$
T(X) = X
$$

- **原始转写:** `T(X) = X`
- **英文上下文:** only for x = 0) and surjective (i.e., T(X) = X). The part
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.317 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\chi (t) =
```

- **原始转写:** `χ(t) =`
- **英文上下文:** nomial χ(t) = det(tI -T) of T. Because every noncon-
- **转写说明:** expression appears truncated

### F10. mathematical-expression · PDF p.317 · `medium`

$$
(tI -T)
$$

- **原始转写:** `(tI -T)`
- **英文上下文:** nomial χ(t) = det(tI -T) of T. Because every noncon-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F11. mathematical-expression · PDF p.317 · `medium`

$$
T -\lambda I
$$

- **原始转写:** `T -λI`
- **英文上下文:** an eigenvalue of T precisely if T -λI is not injective.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.317 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\mathbb{R}^{2}).
```

- **原始转写:** `R2).`
- **英文上下文:** consider a rotation about the origin in R2).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. inequality · PDF p.317 · `high`

$$
(\xi _{n})_{n \ge 1}
$$

- **原始转写:** `(ξn)n⩾1`
- **英文上下文:** consists of all sequences (ξn)n⩾1 of complex numbers
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.317 · `high`

$$
|_{n \ge 1}\xi _{n}|^{2} < \infty
$$

- **原始转写:** `n⩾1|ξn|2 < ∞`
- **英文上下文:** n⩾1|ξn|2 < ∞. Let S be the “right-shift”
- **转写说明:** clean mathematical typography

### F15. definition · PDF p.317 · `high`

$$
S(\xi _{1}, \xi _{2}, \xi _{3},... ) = (0, \xi _{1}, \xi _{2},... ).
$$

- **原始转写:** `S(ξ1, ξ2, ξ3,...) = (0, ξ1, ξ2,...).`
- **英文上下文:** n⩾1|ξn|2 < ∞. Let S be the “right-shift” such that Then S is injective but not surjective. The “reverse shift” S∗, defined by S∗(ξ1, ξ2, ξ3,...) = (ξ2, ξ3,...),
- **转写说明:** clean mathematical typography

### F16. definition · PDF p.317 · `high`

$$
S^{\ast} (\xi _{1}, \xi _{2}, \xi _{3},... ) = (\xi _{2}, \xi _{3},... ),
$$

- **原始转写:** `S∗(ξ1, ξ2, ξ3,...) = (ξ2, ξ3,...),`
- **英文上下文:** operator defined by S(ξ1, ξ2, ξ3,...) = (0, ξ1, ξ2,...). Then S is injective but not surjective. The “reverse is surjective but not injective. With this example in mind, we make the following
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.317 · `medium`

$$
C[0, 1]
$$

- **原始转写:** `C[0, 1]`
- **英文上下文:** Example 1. Let X be the Banach space C[0, 1], consist-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.317 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** closed interval [0, 1] of the real line. The vector-space
- **转写说明:** fragment, residual prose, or long multi-line expression

### F19. mathematical-expression · PDF p.317 · `high`

$$
f, g \in X
$$

- **原始转写:** `f, g ∈X`
- **英文上下文:** structure is the “natural” one (e.g., for f, g ∈X the sum
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.317 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
T (or \sigma (T)
```

- **原始转写:** `T (or σ(T)`
- **英文上下文:** Sp T (or σ(T)), is the set of all complex numbers λ such
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. equation-or-identity · PDF p.317 · `high`

$$
(f + g)(t) = f(t) + g(t)
$$

- **原始转写:** `(f + g)(t) = f(t) + g(t)`
- **英文上下文:** closed interval [0, 1] of the real line. The vector-space structure is the “natural” one (e.g., for f, g ∈X the sum each t and the norm is the supremum norm, that is, the largest value of any |f(t)|).
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.317 · `high`

$$
f + g
$$

- **原始转写:** `f + g`
- **英文上下文:** closed interval [0, 1] of the real line. The vector-space structure is the “natural” one (e.g., for f, g ∈X the sum each t and the norm is the supremum norm, that is, the largest value of any |f(t)|).
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.317 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|f(t)|).
```

- **原始转写:** `|f(t)|).`
- **英文上下文:** largest value of any |f(t)|).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. mathematical-expression · PDF p.317 · `high`

$$
M_{u}(f)
$$

- **原始转写:** `Mu(f)`
- **英文上下文:** Mu(f) be the function that takes t to u(t)f (t). It is
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.317 · `medium`

$$
u(t) \equiv k
$$

- **原始转写:** `u(t) ≡k`
- **英文上下文:** (i) Let u be the constant function u(t) ≡k. Then
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. equation-or-identity · PDF p.317 · `high`

$$
u(t) = t
$$

- **原始转写:** `u(t) = t`
- **英文上下文:** (ii) Let u(t) = t for all t. Suppose that the complex
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.317 · `high`

$$
f \in C[0, 1]
$$

- **原始转写:** `f ∈C[0, 1]`
- **英文上下文:** some f ∈C[0, 1], not identically zero, such that
- **转写说明:** clean mathematical typography

### F28. definition · PDF p.317 · `high`

$$
\lambda \mapsto (\lambda I -T)^{- 1}
$$

- **原始转写:** `λ ↦(λI -T)-1`
- **英文上下文:** λ ↦(λI -T)-1, defined for λ not in the spectrum of T.
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.317 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(t -\lambda )f (t) =
```

- **原始转写:** `(t -λ)f (t) =`
- **英文上下文:** number λ is an eigenvalue of Mu. Then there is some f ∈C[0, 1], not identically zero, such that III. Mathematical Concepts t. But then f(t) = 0 for all t ̸= λ, so that, since
- **转写说明:** expression appears truncated

### F30. equation-or-identity · PDF p.317 · `high`

$$
u(t)f(t) = \lambda f(t)
$$

- **原始转写:** `u(t)f(t) = λf(t)`
- **英文上下文:** number λ is an eigenvalue of Mu. Then there is some f ∈C[0, 1], not identically zero, such that III. Mathematical Concepts t. But then f(t) = 0 for all t ̸= λ, so that, since
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.318 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
tation T = T =
```

- **原始转写:** `tation T = T =`
- **英文上下文:** basis of eigenvectors. But, very importantly, the rep- Example 1 continued. We have already seen that not they do have an easily described spectrum. Let Mu be “projection-valued measure” on the spectrum of T.
- **转写说明:** expression appears truncated

### F32. equation-or-identity · PDF p.318 · `high`

$$
\mu = u(t_{0})
$$

- **原始转写:** `μ = u(t0)`
- **英文上下文:** taken by the function u. Let μ = u(t0) be one of these
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.318 · `high`

$$
M_{u} -\mu I
$$

- **原始转写:** `Mu -μI`
- **英文上下文:** values and consider the operator Mu -μI. Given any
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.318 · `high`

$$
(M_{u} -\mu I)f
$$

- **原始转写:** `(Mu -μI)f`
- **英文上下文:** function f in C[0, 1], the value of (Mu -μI)f at t0 is
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.318 · `high`

$$
u(t_{0})f(t_{0}) -\mu f (t_{0}) = 0. It follows that M_{u} -\mu I
$$

- **原始转写:** `u(t0)f(t0) -μf (t0) = 0. It follows that Mu -μI`
- **英文上下文:** function f in C[0, 1], the value of (Mu -μI)f at t0 is The technicalities are much simpler than in the general case, involving an infinite sum, rather than an integral. surjective (for instance, the range of Mu -μI does not
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.318 · `high`

$$
u(z) = z
$$

- **原始转写:** `u(z) = z`
- **英文上下文:** on K, for each z ∈K, let u(z) = z, and let T be the
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.318 · `medium`

$$
[0, 1].
$$

- **原始转写:** `[0, 1].`
- **英文上下文:** was the set [0, 1].
- **转写说明:** fragment, residual prose, or long multi-line expression

### F38. definition · PDF p.318 · `high`

$$
\langle Tx, y\rangle = \langle x, Ty\rangle
$$

- **原始转写:** `⟨Tx, y⟩= ⟨x, Ty⟩`
- **英文上下文:** continuous linear operator T on H is called Hermitian on the real line is as an equivalent function F defined on T, the unit circle in the complex plane. A typical point on the circle has the form eiθ, and we define F(eiθ) to
- **转写说明:** clean mathematical typography

### F39. mathematical-expression · PDF p.318 · `high`

$$
(\theta +2\pi )
$$

- **原始转写:** `(θ+2π)`
- **英文上下文:** not change because eiθ= ei(θ+2π)and f(θ) does not
- **转写说明:** clean mathematical typography

### F40. definition · PDF p.318 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
then f(\theta ) F(z) = =
```

- **原始转写:** `then f(θ) F(z) = =`
- **英文上下文:** change because f is periodic with period 2π.) S on H is Hermitian if and only if, with respect [III.37], S is represented by a Hermitian matrix (i.e., functions defined on T rather than periodic functions
- **转写说明:** expression appears truncated

### F41. definition · PDF p.318 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A with A =
```

- **原始转写:** `A with A =`
- **英文上下文:** [III.37], S is represented by a Hermitian matrix (i.e., functions defined on T rather than periodic functions AT). defined on R, then Fourier analysis decomposes our
- **转写说明:** expression appears truncated

### F42. mathematical-expression · PDF p.318 · `high`

$$
L_{2}[0, 1]
$$

- **原始转写:** `L2[0, 1]`
- **英文上下文:** (ii) On the Hilbert space L2[0, 1], let Mu be the oper-
- **转写说明:** clean mathematical typography

### F43. definition · PDF p.318 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\phi (zw) =
```

- **原始转写:** `φ(zw) =`
- **英文上下文:** tions defined on T that satisfy the relation φ(zw) =
- **转写说明:** expression appears truncated

### F44. definition · PDF p.318 · `medium`

$$
\phi (z)\phi (w)
$$

- **原始转写:** `φ(z)φ(w)`
- **英文上下文:** tions defined on T that satisfy the relation φ(zw) = operator on H, then H has an orthonormal basis consisting of eigenvectors of T (a “diagonal basis”). Now imagine that F is a function defined not on T
- **转写说明:** fragment, residual prose, or long multi-line expression

### F45. definition · PDF p.318 · `high`

$$
\lambda _{j = 1 j}P_{j}, \text{where} {\lambda _{1},..., \lambda _{k}}
$$

- **原始转写:** `j=1λjPj, where {λ1,..., λk}`
- **英文上下文:** but on the two-dimensional set S2, which is the unit Equivalently, T = sphere in R3(defined as the set of points (x, y, z) such distinct eigenvalues of T and Pj is the orthogonal pro-
- **转写说明:** clean mathematical typography

### F46. equation-or-identity · PDF p.318 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + y^{2} + z^{2} =
```

- **原始转写:** `x2+ y2+ z2=`
- **英文上下文:** that x2+ y2+ z2= 1). More generally, how about
- **转写说明:** expression appears truncated

### F47. definition · PDF p.318 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\equiv {x \in H :
```

- **原始转写:** `≡{x ∈H :`
- **英文上下文:** that x2+ y2+ z2= 1). More generally, how about jection of H onto the eigenspace Ej functions F defined on Sd-1(defined as the set of Tx = λjx}.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F48. definition · PDF p.318 · `high`

$$
S^{d - 1}
$$

- **原始转写:** `Sd-1`
- **英文上下文:** functions F defined on Sd-1(defined as the set of
- **转写说明:** clean mathematical typography

### F49. definition · PDF p.318 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Tx = \lambda _{j}x}.
```

- **原始转写:** `Tx = λjx}.`
- **英文上下文:** ≡{x ∈H : functions F defined on Sd-1(defined as the set of points (x1,..., xd) such that x2 If H is infinite dimensional and T is a Hermitian oper-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F50. definition · PDF p.318 · `high`

$$
(x_{1},..., x_{d})
$$

- **原始转写:** `(x1,..., xd)`
- **英文上下文:** functions F defined on Sd-1(defined as the set of Tx = λjx}. If H is infinite dimensional and T is a Hermitian operator on H, then it is not generally true that H has a
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.317-318 · `high`

**中文导读：** 这是“谱”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Because every nonconstant complex polynomial has a root (the so-called fundamental theorem of algebra [V.13]), it follows that every linear operator on a finite-dimensional, complex vector space has at least one eigenvalue.

### T2. 公式性陈述 · PDF p.317-318 · `medium`

**中文导读：** 这是“谱”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Then T is said to be invertible if and only if there is some operator S on X for which ST = TS = I (here, ST is the composition of S and T, and I is the identity operator on X).

### T3. 理论陈述 · PDF p.317-318 · `medium`

**中文导读：** 这是“谱”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that T is invertible if and only if T is both injective (i.e., T(x) = 0 only for x = 0) and surjective (i.e., T(X) = X).

### T4. 定理 · PDF p.317-318 · `high`

**中文导读：** 这是“谱”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That is proved by applying liouville’s theorem [I.3 §5.6] to the analytic operator-valued function λ ↦ (λI - T) - 1, defined for λ not in the spectrum of T.

### T5. 定理 · PDF p.317-318 · `high`

**中文导读：** 这是“谱”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We shall briefly mention a result about Hilbert space operators, known as the spectral theorem (there are a number of variations).


## 数学概念清单

- **G. R. Allan — G. R. Allan** · PDF p.317
- **算子 — operators** · PDF p.317
- **eigenvector — eigenvector** · PDF p.317
- **eigenvalue — eigenvalue** · PDF p.317
- **characteristic poly — characteristic poly-** · PDF p.317
- **nomial — nomial** · PDF p.317
- **连续线性算子 — continuous linear operators** · PDF p.317
- **supremum norm — supremum norm** · PDF p.317
- **multiplication oper — multiplication oper-** · PDF p.317
- **ator — ator** · PDF p.317
- **invertible — invertible** · PDF p.317
- **injective — injective** · PDF p.317
- **surjective — surjective** · PDF p.317
- **连续 — continuous** · PDF p.317
- **非 — not** · PDF p.317
- **finite-dimensional — finite-dimensional** · PDF p.317
- **谱 — spectrum** · PDF p.317
- **bounded — bounded** · PDF p.317
- **closed — closed** · PDF p.317
- **compact — compact** · PDF p.318
- **厄米算子 — Hermitian operators** · PDF p.318
- **引言 Hilbert 空间 — An Introduction to Hilbert Space** · PDF p.318
- **any — any** · PDF p.318
- **厄米 — Hermitian** · PDF p.318
- **every — every** · PDF p.318
- **characters — characters** · PDF p.318
- **distinct — distinct** · PDF p.318
- **会 — does** · PDF p.318

## 展开的原书交叉引用

### R1. 希尔伯特空间 (III.37)

- **对应英文:** Hilbert Spaces
- **图谱节点:** `concept-hilbert-spaces`
- **出现次数:** 2
- **证据 PDF 页:** 317, 318
> 原文在 PDF 第 317 页显式引用“希尔伯特空间（III.37）”。
> 原文在 PDF 第 318 页显式引用“希尔伯特空间（III.37）”。

### R2. Vector Spaces (I.3 §2.3)

- **对应英文:** Vector Spaces
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-3-vector-spaces-106b051`
- **出现次数:** 1
- **证据 PDF 页:** 317
> 原文在 PDF 第 317 页显式引用“Vector Spaces（I.3 §2.3）”。

### R3. Linear Maps and Matrices (I.3 §4.2)

- **对应英文:** Linear Maps and Matrices
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-2-linear-maps-and-matrices-10518ab`
- **出现次数:** 1
- **证据 PDF 页:** 317
> 原文在 PDF 第 317 页显式引用“Linear Maps and Matrices（I.3 §4.2）”。

### R4. Eigenvalues and Eigenvectors (I.3 §4.3)

- **对应英文:** Eigenvalues and Eigenvectors
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **出现次数:** 1
- **证据 PDF 页:** 317
> 原文在 PDF 第 317 页显式引用“Eigenvalues and Eigenvectors（I.3 §4.3）”。

### R5. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 317
> 原文在 PDF 第 317 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R6. 线性算子及其性质 (III.50)

- **对应英文:** Linear Operators and Their Properties
- **图谱节点:** `concept-linear-operators`
- **出现次数:** 1
- **证据 PDF 页:** 317
> 原文在 PDF 第 317 页显式引用“线性算子及其性质（III.50）”。

### R7. 赋范空间与巴拿赫空间 (III.62)

- **对应英文:** Normed Spaces and Banach Spaces
- **图谱节点:** `concept-banach-spaces`
- **出现次数:** 1
- **证据 PDF 页:** 317
> 原文在 PDF 第 317 页显式引用“赋范空间与巴拿赫空间（III.62）”。

### R8. 紧致性与紧化 (III.9)

- **对应英文:** Compactness and Compactification
- **图谱节点:** `concept-compactness`
- **出现次数:** 1
- **证据 PDF 页:** 317
> 原文在 PDF 第 317 页显式引用“紧致性与紧化（III.9）”。

### R9. 代数基本定理 (V.13)

- **对应英文:** The Fundamental Theorem of Algebra
- **图谱节点:** `result-fundamental-algebra`
- **出现次数:** 1
- **证据 PDF 页:** 317
> 原文在 PDF 第 317 页显式引用“代数基本定理（V.13）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
