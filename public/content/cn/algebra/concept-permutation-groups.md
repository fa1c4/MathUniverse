---
id: concept-permutation-groups
lang: cn
name: 置换群
name_other: Permutation Groups
name_cn: 置换群
name_en: Permutation Groups
kind: concept
kind_label: 数学概念
branch: algebra
branch_name: 代数
summary: 由集合上的双射组成的群，是有限群和对称性的具体模型。
summary_cn: 由集合上的双射组成的群，是有限群和对称性的具体模型。
summary_en: Permutation Groups is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Martin W. Liebeck
- inverse
- symmetric 群
- degree
- cycle notation
- cycle
- disjoint
- cycle-shape
- powers
- order
- even
- odd
- permutations
- odd permu
- tations
- signature
- every
- alternating
- degree的群
- simple
- 能够
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: III.68
book_page: 259
book_page_end: 261
pdf_page: 282
pdf_page_end: 284
author: Martin W. Liebeck
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 置换群
- Permutation Groups
- III.68
- 代数
- Algebra
- Martin W. Liebeck
- inverse
- symmetric 群
- degree
- cycle notation
- cycle
- disjoint
- cycle-shape
- powers
- order
- even
- odd
- permutations
- odd permu
- tations
- signature
- every
- alternating
- degree的群
- simple
- 能够
source_synopsis_en: Permutation Groups is presented as a central concept associated with Algebra. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: c124f612b26464c543c41cdf81e9428a0b7ced6d3cd18c707443f9fc9ec8fa4a
source_character_count: null
content_path: cn/algebra/concept-permutation-groups.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 置换群在本图中主要归入代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-core-axiom-2-4-binary-operations-6c87fa7
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“置换群”显式引用“Binary Operations（I.2 §2.4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 283
  count: 1
  evidence_en:
  - Thus, the set of all permutations of S , together with the binary operation [I.2 §2.4] of composition, satisfies the axioms
    for a group [I.3 §2.1]. In particular, S n is
- target: result-finite-simple-groups
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“置换群”显式引用“有限单群分类（V.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 284
  count: 1
  evidence_en:
  - are the identity subgroup and A n itself (see the classification of finite simple groups [V.7]). For example, A 5 is a
    simple group of size 60, and in fact is the
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“置换群”显式引用“Groups（I.3 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 283
  count: 1
  evidence_en:
  - the binary operation [I.2 §2.4] of composition, satisfies the axioms for a group [I.3 §2.1]. In particular, S n is a finite
    group of size n !, known as the symmetric group
- target: section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“置换群”显式引用“Quotients（I.3 §3.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 284
  count: 1
  evidence_en:
  - because of the fact that, for n ⩾ 5, A n is a simple group—that is, its only normal subgroups [I.3 §3.3] are the identity
    subgroup and A n itself (see the clas-
math_content_version: 0.5.0
source_catalog_id: concept-permutation-groups
definition_count: 3
theory_statement_count: 2
formula_count: 43
concept_marker_count: 21
expanded_reference_count: 4
formula_confidence:
  high: 29
  low: 8
  medium: 6
---

# 置换群

> English: **Permutation Groups**

## 概览

由集合上的双射组成的群，是有限群和对称性的具体模型。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**代数**
- 原书位置：**III.68**
- 书中页码：**259**
- PDF 页码：**282**
- 作者：**Martin W. Liebeck**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 直接联系

- **归属** → **代数**：置换群在本图中主要归入代数。
- **书内交叉引用** → **二元运算**：原书在“置换群”中显式指向“二元运算”（聚合 1 次）。
- **书内交叉引用** → **有限单群分类**：原书在“置换群”中显式指向“有限单群分类”（聚合 1 次）。
- **书内交叉引用** → **群**：原书在“置换群”中显式指向“群”（聚合 1 次）。
- **书内交叉引用** → **商**：原书在“置换群”中显式指向“商”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 置换群：完整数学理论卡

> English: **Permutation Groups**

## 来源与覆盖

- **原书位置:** III.68
- **数学分支:** algebra
- **定义陈述:** 3
- **理论陈述:** 2
- **公式:** 43
- **概念标记:** 21
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. cycle notation

- **英文术语:** cycle notation
- **证据位置:** PDF p.282-284; confidence `medium`

**中文结构化表述：** “cycle notation”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This is the cycle notation for d; notice that the cycles have no symbols in common—they are called disjoint cycles.

### D2. cycle notation

- **英文术语:** cycle notation
- **证据位置:** PDF p.282-284; confidence `medium`

**中文结构化表述：** “cycle notation”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It is not too hard to see that every permutation in S n can be expressed as a product of disjoint cycles; this is what we mean by the cycle notation for a permutation.

### D3. order

- **英文术语:** order
- **证据位置:** PDF p.282-284; confidence `high`

**中文结构化表述：** “order”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The order of a permutation f ∈ S n is defined to be the smallest positive integer r such that f r = ι : that is, the smallest number of times we have to do f to send everything back to where it came from.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.283 · `high`

$$
ff^{- 1} = f^{- 1} f = \iota
$$

- **原始转写:** `ff-1= f-1f = ι`
- **英文上下文:** from and therefore satisfies ff-1= f-1f = ι. For
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.283 · `high`

$$
a \in S_{3}
$$

- **原始转写:** `a ∈S3`
- **英文上下文:** example, the inverse of the above permutation a ∈S3
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.283 · `high`

$$
f (gh) = (fg)h
$$

- **原始转写:** `f (gh) = (fg)h`
- **英文上下文:** is the permutation that sends 1 to 2, 2 to 3, and 3 to 1. Also, for any permutations f, g, h of S, we have Thus, the set of all permutations of S, together with the binary operation [I.2 §2.4] of composition, satis-
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.283 · `high`

$$
f(g(h(s))). s \in S to
$$

- **原始转写:** `f(g(h(s))). s ∈S to`
- **英文上下文:** is the permutation that sends 1 to 2, 2 to 3, and 3 to 1. Also, for any permutations f, g, h of S, we have Thus, the set of all permutations of S, together with the binary operation [I.2 §2.4] of composition, satis-
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.283 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1) (
```

- **原始转写:** `(1) (`
- **英文上下文:** tion is (1) (2 5 3) (4 6 7) (8). This has order 3, so the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.283 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) (8)
```

- **原始转写:** `) (8)`
- **英文上下文:** tion is (1) (2 5 3) (4 6 7) (8). This has order 3, so the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. mathematical-expression · PDF p.283 · `high`

$$
d \in S_{6}
$$

- **原始转写:** `d ∈S6`
- **英文上下文:** with an example. Let d ∈S6 be the permutation 1 ↦3,
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.283 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\mapsto 3 \mapsto 6 \mapsto
```

- **原始转写:** `↦3 ↦6 ↦`
- **英文上下文:** more economically by writing 1 ↦3 ↦6 ↦1, 2 ↦5 ↦
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.283 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) (4)
```

- **原始转写:** `) (4)`
- **英文上下文:** tion even further and write d = (1 3 6) (2 5) (4), indi-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. equation-or-identity · PDF p.283 · `high`

$$
\Delta = (x_{1} -x_{2})(x_{1} -x_{3})(x_{2} -x_{3})
$$

- **原始转写:** `Δ = (x1 -x2)(x1 -x3)(x2 -x3)`
- **英文上下文:** shall take the permutation (1 3 2) to send x1 to x3, x2 to x1, and x3 to x2. Now let Δ be the expression mutations in S3 to Δ in an obvious way: for example, (1 2 3) sends Δ to (x2 -x3)(x2 -x1)(x3 -x1). Notice
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.283 · `high`

$$
(1 2 3) sends \Delta to (x_{2} -x_{3})(x_{2} -x_{1})(x_{3} -x_{1})
$$

- **原始转写:** `(1 2 3) sends Δ to (x2 -x3)(x2 -x1)(x3 -x1)`
- **英文上下文:** Δ = (x1 -x2)(x1 -x3)(x2 -x3). We can apply permutations in S3 to Δ in an obvious way: for example, that this is just the expression for Δ with two of the brackets, (x1 -x2) and (x1 -x3), reversed. So (1 2 3)
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.283 · `medium`

$$
) (2), (
$$

- **原始转写:** `) (2), (`
- **英文上下文:** permutations of S3 are ι, (1 2) (3), (1 3) (2), (2 3) (1),
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. mathematical-expression · PDF p.283 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) (1),
```

- **原始转写:** `) (1),`
- **英文上下文:** permutations of S3 are ι, (1 2) (3), (1 3) (2), (2 3) (1),
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. mathematical-expression · PDF p.283 · `medium`

$$
) (3), (
$$

- **原始转写:** `) (3), (`
- **英文上下文:** permutations of S3 are ι, (1 2) (3), (1 3) (2), (2 3) (1),
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.283 · `high`

$$
(x_{1} -x_{3})
$$

- **原始转写:** `(x1 -x3)`
- **英文上下文:** brackets, (x1 -x2) and (x1 -x3), reversed. So (1 2 3)
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.283 · `high`

$$
(x_{1} -x_{2})
$$

- **原始转写:** `(x1 -x2)`
- **英文上下文:** brackets, (x1 -x2) and (x1 -x3), reversed. So (1 2 3)
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.283 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) (2)
```

- **原始转写:** `) (2)`
- **英文上下文:** first paragraph are (1 3 2) and (1 3) (2), respectively.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. mathematical-expression · PDF p.283 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) (3)
```

- **原始转写:** `) (3)`
- **英文上下文:** sends Δ to Δ. However, if we apply (1 2) (3) to Δ, we
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. equation-or-identity · PDF p.283 · `high`

$$
(x_{2} -x_{1})(x_{2} -x_{3})(x_{1} -x_{3}) = -\Delta
$$

- **原始转写:** `(x2 -x1)(x2 -x3)(x1 -x3) = -Δ`
- **英文上下文:** brackets, (x1 -x2) and (x1 -x3), reversed. So (1 2 3) sends Δ to Δ. However, if we apply (1 2) (3) to Δ, we that each permutation in S3 sends Δ to either +Δ or -Δ. Call those permutations that send Δ to +Δ even
- **转写说明:** clean mathematical typography

### F20. definition · PDF p.283 · `medium`

$$
(1 2) (3), (1 3) (2), \text{and} (2 3) (1)
$$

- **原始转写:** `(1 2) (3), (1 3) (2), and (2 3) (1)`
- **英文上下文:** permutations and those that send Δ to -Δ odd permutations. Check that ι, (1 2 3), and (1 3 2) are even, while The definition of even and odd permutations for general n is very similar to this example. Let x1,..., xn be
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. definition · PDF p.283 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 6 3) (2 4) (5 8) (7) (9) in S_{9} is (3, 2, 2, 1, 1)
```

- **原始转写:** `(1 6 3) (2 4) (5 8) (7) (9) in S9 is (3, 2, 2, 1, 1)`
- **英文上下文:** disjoint cycles in the cycle notation for g, in decreasing order. For example, the cycle-shape of the permutation One can define the powers of a permutation f ∈Sn in a natural way—namely, f1= f, f2= ff, f3= f2f,
- **转写说明:** clean mathematical typography

### F22. definition · PDF p.283 · `high`

$$
(3, 2^{2}, 1^{2}).
$$

- **原始转写:** `(3, 22, 12).`
- **英文上下文:** disjoint cycles in the cycle notation for g, in decreasing order. For example, the cycle-shape of the permutation One can define the powers of a permutation f ∈Sn in a natural way—namely, f1= f, f2= ff, f3= f2f,
- **转写说明:** clean mathematical typography

### F23. definition · PDF p.283 · `high`

$$
f \in S_{n}
$$

- **原始转写:** `f ∈Sn`
- **英文上下文:** One can define the powers of a permutation f ∈Sn
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.283 · `high`

$$
f^{1} = f, f^{2} = ff, f^{3} = f^{2}f,
$$

- **原始转写:** `f1= f, f2= ff, f3= f2f,`
- **英文上下文:** in a natural way—namely, f1= f, f2= ff, f3= f2f,
- **转写说明:** clean mathematical typography

### F25. mathematical-expression · PDF p.283 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) \in S_{4}
```

- **原始转写:** `) ∈S4`
- **英文上下文:** and so on. For example, if e = (1 2 3 4) ∈S4, then
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. definition · PDF p.283 · `high`

$$
x_{i} -x_{j}
$$

- **原始转写:** `xi -xj`
- **英文上下文:** 1, 2,..., n. Define Δ to be the product of all xi -xj
- **转写说明:** clean mathematical typography

### F27. definition · PDF p.283 · `high`

$$
e^{2} = (1 3) (2 4), e^{3} = (1 4 3 2), \text{and} e^{4} = \iota
$$

- **原始转写:** `e2= (1 3) (2 4), e3= (1 4 3 2), and e4= ι`
- **英文上下文:** in a natural way—namely, f1= f, f2= ff, f3= f2f, and so on. For example, if e = (1 2 3 4) ∈S4, then of a permutation f ∈Sn is defined to be the smallest positive integer r such that fr= ι: that is, the smallest
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.283 · `high`

$$
g \in S_{n}
$$

- **原始转写:** `g ∈Sn`
- **英文上下文:** permutation g ∈Sn to Δ, and the result will be either
- **转写说明:** clean mathematical typography

### F29. equation-or-identity · PDF p.283 · `high`

$$
f^{r} = \iota
$$

- **原始转写:** `fr= ι`
- **英文上下文:** positive integer r such that fr= ι: that is, the smallest
- **转写说明:** clean mathematical typography

### F30. definition · PDF p.283 · `high`

$$
g(\Delta ) = sgn(g)\Delta
$$

- **原始转写:** `g(Δ) = sgn(g)Δ`
- **英文上下文:** permutation g ∈Sn to Δ, and the result will be either +Δ or -Δ. Define the signature of g to be the numdefines the signature function sgn : Sn →{+1, -1}.
- **转写说明:** clean mathematical typography

### F31. definition · PDF p.283 · `high`

$$
(g) \in {+1, -1}
$$

- **原始转写:** `(g) ∈{+1, -1}`
- **英文上下文:** permutation g ∈Sn to Δ, and the result will be either +Δ or -Δ. Define the signature of g to be the numdefines the signature function sgn : Sn →{+1, -1}.
- **转写说明:** clean mathematical typography

### F32. definition · PDF p.283 · `high`

$$
S_{n} \to {+1, -1}.
$$

- **原始转写:** `Sn →{+1, -1}.`
- **英文上下文:** defines the signature function sgn : Sn →{+1, -1}.
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.284 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(g) = +
```

- **原始转写:** `(g) = +`
- **英文上下文:** Then a permutation g ∈Sn is even if sgn(g) = +1, and
- **转写说明:** expression appears truncated

### F34. definition · PDF p.284 · `high`

$$
(g) = -1.
$$

- **原始转写:** `(g) = -1.`
- **英文上下文:** π Then a permutation g ∈Sn is even if sgn(g) = +1, and III.70 It follows easily from the definition that
- **转写说明:** clean mathematical typography

### F35. definition · PDF p.284 · `high`

$$
(gh) = sgn(g) sgn(h)
$$

- **原始转写:** `(gh) = sgn(g) sgn(h)`
- **英文上下文:** It follows easily from the definition that What makes one number more fundamental and important, mathematically speaking, than another? Why, for for any g, h ∈Sn, and also that the signature of any
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.284 · `high`

$$
g, h \in S_{n}
$$

- **原始转写:** `g, h ∈Sn`
- **英文上下文:** for any g, h ∈Sn, and also that the signature of any
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.284 · `high`

$$
(a_{1} a_{2} \cdot \cdot \cdot a_{r} )
$$

- **原始转写:** `(a1 a2 · · · ar)`
- **英文上下文:** 2-cycle is -1. Since an r-cycle (a1 a2 · · · ar) can be
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.284 · `high`

$$
(a_{1} a_{r} )(a_{1} a_{r - 1} ) \cdot \cdot \cdot (a_{1} a_{2})
$$

- **原始转写:** `(a1 ar)(a1 ar-1) · · · (a1 a2)`
- **英文上下文:** 2-cycle is -1. Since an r-cycle (a1 a2 · · · ar) can be important than43 really matters about a number is its properties, and in 2-cycles, the signature of the r-cycle is (-1)r-1. Hence,
- **转写说明:** clean mathematical typography

### F39. mathematical-expression · PDF p.284 · `high`

$$
(-1)^{r - 1}
$$

- **原始转写:** `(-1)r-1`
- **英文上下文:** 2-cycles, the signature of the r-cycle is (-1)r-1. Hence,
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.284 · `medium`

$$
g \in Ssgn^{n} has cycle-shape(g) = (-1)^{r 1 - 1} (r(-^{1}1, r)^{r}\frac{2}{2}^{-},..., r^{1}\cdot \cdot \cdot ^{k} ()-, then1)^{r k - 1}.
$$

- **原始转写:** `g ∈Ssgnn has cycle-shape(g) = (-1)r1-1 (r(-11, r)r22-,..., r1· · ·k ()-, then1)rk-1.`
- **英文上下文:** 2-cycles, the signature of the r-cycle is (-1)r-1. Hence, particular any interesting properties it might have that now have to decide what counts as an interesting property: for example, why do we not regard it as interesting
- **转写说明:** fragment, residual prose, or long multi-line expression

### F41. mathematical-expression · PDF p.284 · `high`

$$
(1^{5}), (2^{2}, 1), (3, 1^{2})
$$

- **原始转写:** `(15), (22, 1), (3, 12)`
- **英文上下文:** those that have cycle-shape (15), (22, 1), (3, 12), or (5).
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.284 · `medium`

$$
(5).
$$

- **原始转写:** `(5).`
- **英文上下文:** those that have cycle-shape (15), (22, 1), (3, 12), or (5).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F43. inequality · PDF p.284 · `high`

$$
n \ge 5, A_{n}
$$

- **原始转写:** `n ⩾5, An`
- **英文上下文:** because of the fact that, for n ⩾5, An is a simple
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.282-284 · `medium`

**中文导读：** 这是“置换群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For any set S, the identity function ι : S → S, defined by ι(s) = s for all s ∈ S, is a permutation of S; and if f is a permutation of S, then there is an inverse permutation f - 1 that sends everything back to where it came from and therefore satisfies ff - 1 = f - 1 f = ι.

### T2. 公式性陈述 · PDF p.282-284 · `medium`

**中文导读：** 这是“置换群”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The alternating groups are very important examples of finite groups, because of the fact that, for n ⩾ 5, A n is a simple group—that is, its only normal subgroups [I.3 §3.3] are the identity subgroup and A n itself (see the classification of finite simple groups [V.7]).


## 数学概念清单

- **Martin W. Liebeck — Martin W. Liebeck** · PDF p.282
- **inverse — inverse** · PDF p.283
- **symmetric 群 — symmetric group** · PDF p.283
- **degree — of degree** · PDF p.283
- **cycle notation — cycle notation** · PDF p.283
- **cycle — cycle** · PDF p.283
- **disjoint — disjoint** · PDF p.283
- **cycle-shape — cycle-shape** · PDF p.283
- **powers — powers** · PDF p.283
- **order — order** · PDF p.283
- **even — even** · PDF p.283
- **odd — odd** · PDF p.283
- **permutations — permutations** · PDF p.283
- **odd permu — odd permu-** · PDF p.283
- **tations — tations** · PDF p.283
- **signature — signature** · PDF p.283
- **every — every** · PDF p.284
- **alternating — alternating** · PDF p.284
- **degree的群 — group of degree** · PDF p.284
- **simple — simple** · PDF p.284
- **能够 — can** · PDF p.284

## 展开的原书交叉引用

### R1. Binary Operations (I.2 §2.4)

- **对应英文:** Binary Operations
- **图谱节点:** `section-core-axiom-2-4-binary-operations-6c87fa7`
- **出现次数:** 1
- **证据 PDF 页:** 283
> 原文在 PDF 第 283 页显式引用“Binary Operations（I.2 §2.4）”。

### R2. Groups (I.3 §2.1)

- **对应英文:** Groups
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **出现次数:** 1
- **证据 PDF 页:** 283
> 原文在 PDF 第 283 页显式引用“Groups（I.3 §2.1）”。

### R3. Quotients (I.3 §3.3)

- **对应英文:** Quotients
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-3-3-quotients-95f999b`
- **出现次数:** 1
- **证据 PDF 页:** 284
> 原文在 PDF 第 284 页显式引用“Quotients（I.3 §3.3）”。

### R4. 有限单群分类 (V.7)

- **对应英文:** The Classification of Finite Simple Groups
- **图谱节点:** `result-finite-simple-groups`
- **出现次数:** 1
- **证据 PDF 页:** 284
> 原文在 PDF 第 284 页显式引用“有限单群分类（V.7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
