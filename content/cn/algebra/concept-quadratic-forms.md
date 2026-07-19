---
id: concept-quadratic-forms
lang: cn
name: 二次型
name_other: Quadratic Forms
name_cn: 二次型
name_en: Quadratic Forms
kind: concept
kind_label: 数学概念
branch: algebra
branch_name: 代数
summary: 变量的二次齐次多项式，连接线性代数、数论和几何。
summary_cn: 变量的二次齐次多项式，连接线性代数、数论和几何。
summary_en: Quadratic Forms is presented as a central concept associated with Algebra. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- Euclidean distance
- inner product
- polarization identity
- defines
- signature
- positive definite
- theta series
- 所有
- 经典
- Ramanujan’s ternary form
- bit
- 一
- string
- 局部
key_ideas: []
questions:
- 对象具有怎样的结构？
- 怎样分类对称性？
section: III.73
book_page: 267
book_page_end: 269
pdf_page: 290
pdf_page_end: 292
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#f472b6'
keywords:
- 二次型
- Quadratic Forms
- III.73
- 代数
- Algebra
- Ben Green
- Euclidean distance
- inner product
- polarization identity
- defines
- signature
- positive definite
- theta series
- 所有
- 经典
- Ramanujan’s ternary form
- bit
- 一
- string
- 局部
source_synopsis_en: Quadratic Forms is presented as a central concept associated with Algebra. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 236cee4c3fe1ae203f752ca743afcbed313d84d9bd0ecfbb66c526239722fc1d
source_character_count: null
content_path: cn/algebra/concept-quadratic-forms.md
relations:
- target: branch-algebra
  type: belongs_to
  label: 归属
  note: 二次型在本图中主要归入代数。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: result-ergodic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“二次型”显式引用“遍历定理（V.9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 292
  count: 1
  evidence_en:
  - 3 | < ϵ. The proof uses techniques from ergodic theory [V.9], which in related contexts are proving very influential at
- target: result-quadratic-reciprocity
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“二次型”显式引用“从二次互反律到类域论（V.28）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 291
  count: 1
  evidence_en:
  - and interesting, and leads one to class field theory [V.28]. In 1770 lagrange [VI.22] showed that every number
- target: result-inequalities
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“二次型”显式引用“不等式（V.19）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 291
  count: 1
  evidence_en:
  - tant inequality in mathematics, the cauchy-schwarz inequality [V.19] |⟨ x , y ⟩| ⩽ | x | | y | .
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-8-lorentz-geometry-6e96ef0
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“二次型”显式引用“Lorentz Geometry（I.3 §6.8）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 291
  count: 1
  evidence_en:
  - ple, the form x 2 + y 2 + z 2 - t 2 is used to define minkowski space [I.3 §6.8], which plays a key role in special relativity.
- target: concept-modular-forms
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“二次型”显式引用“模形式（III.59）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 291
  count: 1
  evidence_en:
  - This formula can be explained using the theory of modular forms [III.59], one of the most important topics in number theory.
    Indeed, the generating series
math_content_version: 0.5.0
source_catalog_id: concept-quadratic-forms
definition_count: 7
theory_statement_count: 8
formula_count: 36
concept_marker_count: 15
expanded_reference_count: 5
formula_confidence:
  high: 35
  low: 1
---

# 二次型

> English: **Quadratic Forms**

## 概览

变量的二次齐次多项式，连接线性代数、数论和几何。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**代数**
- 原书位置：**III.73**
- 书中页码：**267**
- PDF 页码：**290**
- 作者：**Ben Green**

## 核心问题

- 对象具有怎样的结构？
- 怎样分类对称性？

## 直接联系

- **归属** → **代数**：二次型在本图中主要归入代数。
- **书内交叉引用** → **遍历定理**：原书在“二次型”中显式指向“遍历定理”（聚合 1 次）。
- **书内交叉引用** → **从二次互反律到类域论**：原书在“二次型”中显式指向“从二次互反律到类域论”（聚合 1 次）。
- **书内交叉引用** → **不等式**：原书在“二次型”中显式指向“不等式”（聚合 1 次）。
- **书内交叉引用** → **洛伦兹几何**：原书在“二次型”中显式指向“洛伦兹几何”（聚合 1 次）。
- **书内交叉引用** → **模形式**：原书在“二次型”中显式指向“模形式”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 二次型：完整数学理论卡

> English: **Quadratic Forms**

## 来源与覆盖

- **原书位置:** III.73
- **数学分支:** algebra
- **定义陈述:** 7
- **理论陈述:** 8
- **公式:** 36
- **概念标记:** 15
- **显式引用:** 5

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.290-292; confidence `medium`

**中文结构化表述：** 的充要条件为：it leaves remainder 1 on division by 4 。

**原文严谨表述：**

> An odd prime p can be written as the sum of two squares if and only if it leaves remainder 1 on division by 4.

### D2. inner product

- **英文术语:** inner product
- **证据位置:** PDF p.290-292; confidence `medium`

**中文结构化表述：** inner product 的充要条件为：x = 0。

**原文严谨表述：**

> The inner product satisfies the relations (i) ⟨ x, x ⟩ ⩾ 0 for all x ∈ R d, with equality if and only if x = 0.

### D3. inner product

- **英文术语:** inner product
- **证据位置:** PDF p.290-292; confidence `high`

**中文结构化表述：** 原文将该对象命名为“inner product”；严格条件见英文陈述。

**原文严谨表述：**

> More generally, any function φ(x, y) that satisfies these relations is called an inner product.

### D4. signature

- **英文术语:** signature
- **证据位置:** PDF p.290-292; confidence `high`

**中文结构化表述：** 原文将该对象命名为“signature”；严格条件见英文陈述。

**原文严谨表述：**

> The quantity s - t is called the signature of the form.

### D5. Euclidean distance

- **英文术语:** Euclidean distance
- **证据位置:** PDF p.290-292; confidence `medium`

**中文结构化表述：** 当满足以下条件时，称该对象为“Euclidean distance”： s = d (as is the case for the form defining the Euclidean distance) the form is said to be positive definite 。

**原文严谨表述：**

> When s = d (as is the case for the form defining the Euclidean distance) the form is said to be positive definite.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.290-292; confidence `medium`

**中文结构化表述：** 的充要条件为：n does not have the form 4 t (8 k + 7) for integers t and k 。

**原文严谨表述：**

> Quadratic forms in three variables are more difficult to treat. gauss [VI.26] proved that n = x 2 1 + x 2 2 + x 2 if and only if n does not have the form 4 t (8 k + 7) for integers t and k.

### D7. Ramanujan’s ternary form

- **英文术语:** Ramanujan’s ternary form
- **证据位置:** PDF p.290-292; confidence `medium`

**中文结构化表述：** “Ramanujan’s ternary form”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> It is still not known exactly which integers can be written as x 2 1 + x 2 2 + 10 x 2 3 (this is known as Ramanujan’s ternary form).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.290 · `high`

$$
-_{1}3x_{1}x_{2} + 4x^{2}
$$

- **原始转写:** `1-3x1x2 + 4x2`
- **英文上下文:** Quadratic Forms Ben Green 3. Here,
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.291 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|x -z| \le |x -y| + |y -z|.
```

- **原始转写:** `|x -z| ⩽|x -y| + |y -z|.`
- **英文上下文:** then the distances between them satisfy the triangle inequality Theorem 2. An odd prime p can be written as the sum of two squares if and only if it leaves remainder 1 on
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.291 · `high`

$$
-_{s}x\frac{2}{s}_{+ 1} -\cdot \cdot \cdot -x^{2}
$$

- **原始转写:** `s-xs2+1-· · · -x2`
- **英文上下文:** we may always choose a basis in such a way that q(x) = x2 1+ · · · + x2 t
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.291 · `high`

$$
q(x) = x^{2}
$$

- **原始转写:** `q(x) = x2`
- **英文上下文:** ratic form can be made to look particularly pleasant: we may always choose a basis in such a way that s-x2 s+1-· · · -x2
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.291 · `high`

$$
+ \cdot \cdot \cdot +_{1} x^{2}
$$

- **原始转写:** `1+ · · · + x2`
- **英文上下文:** s-x2 s+1-· · · -x2 t for some s and t satisfying 0 ⩽s ⩽t ⩽d. Here
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.291 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le s \le t \le d
```

- **原始转写:** `⩽s ⩽t ⩽d`
- **英文上下文:** for some s and t satisfying 0 ⩽s ⩽t ⩽d. Here
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.291 · `high`

$$
|x| =_{1} + \cdot \cdot \cdot + x^{2}
$$

- **原始转写:** `|x| =1+ · · · + x2`
- **英文上下文:** x2 d is a quadratic form over the real numbers R (here, the
- **转写说明:** clean mathematical typography

### F8. definition · PDF p.291 · `high`

$$
x^{2} + y^{2} + z^{2} -t^{2}
$$

- **原始转写:** `x2+ y2+ z2-t2`
- **英文上下文:** ple, the form x2+ y2+ z2-t2is used to define
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.291 · `high`

$$
\langle x, y\rangle = x_{1}y_{1} + \cdot \cdot \cdot + x_{d}y_{d}
$$

- **原始转写:** `⟨x, y⟩= x1y1 + · · · + xdyd`
- **英文上下文:** xi are the coordinates of x). This form is derived from the inner product by taking |x|2to be ⟨x, x⟩. The inner product satisfies the relations
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.291 · `high`

$$
|x|^{2}
$$

- **原始转写:** `|x|2`
- **英文上下文:** by taking |x|2to be ⟨x, x⟩. The inner product satisfies
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.291 · `high`

$$
x \in \mathbb{R}^{d}
$$

- **原始转写:** `x ∈Rd`
- **英文上下文:** (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.291 · `high`

$$
(i) \langle x, x\rangle \ge
$$

- **原始转写:** `(i) ⟨x, x⟩⩾`
- **英文上下文:** (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.291 · `high`

$$
(ii) \langle x x, y = + 0. z\rangle = \langle x, y\rangle + \langle x, z\rangle
$$

- **原始转写:** `(ii) ⟨x x, y = + 0. z⟩= ⟨x, y⟩+ ⟨x, z⟩`
- **英文上下文:** the relations (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only More generally, any function φ(x, y) that satisfies these relations is called an inner product. The triangle
- **转写说明:** clean mathematical typography

### F14. definition · PDF p.291 · `high`

$$
(iii) \langle \lambda x, y\rangle = \langle x, \lambda y\rangle = \lambda \langle x, y\rangle x, y, z \in \mathbb{R}^{d}.
$$

- **原始转写:** `(iii) ⟨λx, y⟩= ⟨x, λy⟩= λ⟨x, y⟩ x, y, z ∈Rd.`
- **英文上下文:** the relations (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only More generally, any function φ(x, y) that satisfies these relations is called an inner product. The triangle
- **转写说明:** clean mathematical typography

### F15. mathematical-expression · PDF p.291 · `high`

$$
x^{2} + 2y^{2}
$$

- **原始转写:** `x2+ 2y2`
- **英文上下文:** for other binary quadratic forms such as x2+ 2y2and
- **转写说明:** clean mathematical typography

### F16. definition · PDF p.291 · `high`

$$
(iv) \langle xx, y, y \in \rangle = \langle \mathbb{R}^{d}.y, x\rangle \lambda \in \mathbb{R} \text{and}
$$

- **原始转写:** `(iv) ⟨xx, y, y ∈⟩= ⟨Rd.y, x⟩ λ ∈R and`
- **英文上下文:** the relations (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only More generally, any function φ(x, y) that satisfies these relations is called an inner product. The triangle
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.291 · `high`

$$
x^{2} + 3y^{2}
$$

- **原始转写:** `x2+ 3y2`
- **英文上下文:** x2+ 3y2. In general, however, the question of which
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.291 · `high`

$$
x^{2}+ny^{2}
$$

- **原始转写:** `x2+ny2`
- **英文上下文:** primes are represented by x2+ny2is extremely subtle
- **转写说明:** clean mathematical typography

### F19. definition · PDF p.291 · `high`

$$
x, y \in \mathbb{R}^{d}.
$$

- **原始转写:** `x, y ∈Rd.`
- **英文上下文:** the relations (i) ⟨x, x⟩⩾0 for all x ∈Rd, with equality if and only More generally, any function φ(x, y) that satisfies these relations is called an inner product. The triangle
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.291 · `high`

$$
n, r_{4}(n)
$$

- **原始转写:** `n, r4(n)`
- **英文上下文:** number of such representations of n, r4(n), is given by
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.291 · `high`

$$
r_{4}(n) =_{d | n}
$$

- **原始转写:** `r4(n) =d|n`
- **英文上下文:** the formula \sum 4∤d This formula can be explained using the theory of mod-
- **转写说明:** clean mathematical typography

### F22. inequality · PDF p.291 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|⟨x, y⟩| \le |x| |y|.
```

- **原始转写:** `|⟨x, y⟩| ⩽|x| |y|.`
- **英文上下文:** tant inequality in mathematics, the cauchy-schwarz inequality [V.19] Not all quadratic forms on Rdcome from inner products, but they do all come from symmetric bilinear
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.291 · `high`

$$
g :\mathbb{R}^{d} \times \mathbb{R}^{d} \to \mathbb{R}
$$

- **原始转写:** `g : Rd× Rd→R`
- **英文上下文:** forms g : Rd× Rd→R. These are functions of two
- **转写说明:** clean mathematical typography

### F24. transform · PDF p.291 · `high`

$$
f(z) =_{n = 0} r_{4}(n)e^{2 \pi i nz}
$$

- **原始转写:** `f(z) =n=0r4(n)e2πinz`
- **英文上下文:** ∞ \sum is a theta series, as a result of which it satisfies certain transformations that identify it as a modular form.
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.291 · `high`

$$
q(x) = g(x, x)
$$

- **原始转写:** `q(x) = g(x, x)`
- **英文上下文:** a quadratic form q(x) = g(x, x), one may recover g
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.291 · `high`

$$
g(x, y) =\frac{1}{2}(q(x + y) -q(x) -q(y)).
$$

- **原始转写:** `g(x, y) =12(q(x + y) -q(x) -q(y)).`
- **英文上下文:** a quadratic form q(x) = g(x, x), one may recover g using the polarization identity This correspondence between quadratic forms and symmetric bilinear forms works just as well when R
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.291 · `high`

$$
+_{1} a_{2}x\frac{2}{2}+ a_{3}x^{2}
$$

- **原始转写:** `1+ a2x22+ a3x2`
- **英文上下文:** A remarkable theorem of Conway and Schneeberger states that if a quadratic form a1x2 3+ a4x2
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.291 · `high`

$$
a_{1},..., a_{4} \in \mathbb{N}
$$

- **原始转写:** `a1,..., a4 ∈N`
- **英文上下文:** 4with a1,..., a4 ∈N represents all the positive
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.292 · `high`

$$
+_{1} 2x\frac{2}{2}+ 4x\frac{2}{3}+ 13x^{2}
$$

- **原始转写:** `1+ 2x22+ 4x32+ 13x2`
- **英文上下文:** the complete list. For example, every positive integer can be written as x2 ics at all. (Similarly, and for similar reasons, one could 4.
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.292 · `high`

$$
n = x^{2}
$$

- **原始转写:** `n = x2`
- **英文上下文:** to treat. gauss [VI.26] proved that n = x2
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.292 · `high`

$$
+_{1} x\frac{2}{2}+ x^{2}
$$

- **原始转写:** `1+ x22+ x2`
- **英文上下文:** Quadratic forms in three variables are more difficult to treat. gauss [VI.26] proved that n = x2 puter science without having the slightest idea what a transistor is or how it works.)
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.292 · `high`

$$
(^{t}8k + 7)
$$

- **原始转写:** `t(8k + 7)`
- **英文上下文:** if and only if n does not have the form 4t(8k + 7) for
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.292 · `high`

$$
+_{1} x\frac{2}{2}+ 10x^{2}
$$

- **原始转写:** `1+ x22+ 10x2`
- **英文上下文:** integers t and k. It is still not known exactly which integers can be written as x2 look at two other models of computation. The notion of 3(this is known as
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.292 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\sigma _{i} = \sigma _{j} =
```

- **原始转写:** `σi = σj =`
- **英文上下文:** bit σk of the current state σ to 1 if σi = σj = 1 and
- **转写说明:** expression appears truncated

### F35. inequality · PDF p.292 · `high`

$$
0 < |x\frac{2}{1}+ x^{2} 2 -x^{2} 3| < ϵ.
$$

- **原始转写:** `0 < |x12+ x22 -x23| < ϵ.`
- **英文上下文:** √ bits of σ (in this case it depends on two bits and affects one). The “state space” of a classical computer, in this
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.292 · `high`

$$
{0, 1}^{n}
$$

- **原始转写:** `{0, 1}n`
- **英文上下文:** model, is the set {0, 1}nof all possible n-bit strings,
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.290-292 · `high`

**中文导读：** 这是“二次型”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is not at first sight clear why theorem 1 has anything to do with quadratic forms.

### T2. 公理 · PDF p.290-292 · `medium`

**中文导读：** 这是“二次型”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> These are functions of two variables that satisfy all the axioms of an inner product except possibly (i), the positivity criterion.

### T3. 公式性陈述 · PDF p.290-292 · `medium`

**中文导读：** 这是“二次型”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Given a quadratic form q(x) = g(x, x), one may recover g using the polarization identity g(x, y) = 1 2 (q(x + y) - q(x) - q(y)).

### T4. 公式性陈述 · PDF p.290-292 · `medium`

**中文导读：** 这是“二次型”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This correspondence between quadratic forms and symmetric bilinear forms works just as well when R is replaced by any field k, except that there are some serious technical issues when k has characteristic two 2 in the above (due to the presence of the fraction formula).

### T5. 定理 · PDF p.290-292 · `high`

**中文导读：** 这是“二次型”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first is theorem 2, mentioned at the start of the article.

### T6. 公式性陈述 · PDF p.290-292 · `medium`

**中文导读：** 这是“二次型”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, the number of such representations of n, r 4 (n), is given by the formula ∑ r 4 (n) = d. d | n 4 ∤ d This formula can be explained using the theory of modular forms [III.59], one of the most important topics in number theory.

### T7. 定理 · PDF p.290-292 · `high`

**中文导读：** 这是“二次型”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A remarkable theorem of Conway and Schneeberger states that if a quadratic form a 1 x 2 1 + a 2 x 2 2 + a 3 x 2 3 + a 4 x 2 4 with a 1,..., a 4 ∈ N represents all the positive integers less than or equal to 15, then it represents all positive integers. ramanujan [VI.82] listed fifty-five such forms; actually, one of his forms did not represent 15, but the remaining fifty-four forms constitute III.74.

### T8. 猜想 · PDF p.290-292 · `high`

**中文导读：** 这是“二次型”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In particular, let us mention a beautiful result of Margulis, which confirmed a conjecture of Oppenheim.


## 数学概念清单

- **Ben Green — Ben Green** · PDF p.290
- **Euclidean distance — Euclidean distance** · PDF p.291
- **inner product — inner product** · PDF p.291
- **polarization identity — polarization identity** · PDF p.291
- **defines — defines** · PDF p.291
- **signature — signature** · PDF p.291
- **positive definite — positive definite** · PDF p.291
- **theta series — theta series** · PDF p.291
- **所有 — all** · PDF p.291
- **经典 — classical** · PDF p.292
- **Ramanujan’s ternary form — Ramanujan’s ternary form** · PDF p.292
- **bit — -bit** · PDF p.292
- **一 — one** · PDF p.292
- **string — string** · PDF p.292
- **局部 — local** · PDF p.292

## 展开的原书交叉引用

### R1. Lorentz Geometry (I.3 §6.8)

- **对应英文:** Lorentz Geometry
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-6-8-lorentz-geometry-6e96ef0`
- **出现次数:** 1
- **证据 PDF 页:** 291
> 原文在 PDF 第 291 页显式引用“Lorentz Geometry（I.3 §6.8）”。

### R2. 模形式 (III.59)

- **对应英文:** Modular Forms
- **图谱节点:** `concept-modular-forms`
- **出现次数:** 1
- **证据 PDF 页:** 291
> 原文在 PDF 第 291 页显式引用“模形式（III.59）”。

### R3. 不等式 (V.19)

- **对应英文:** Inequalities
- **图谱节点:** `result-inequalities`
- **出现次数:** 1
- **证据 PDF 页:** 291
> 原文在 PDF 第 291 页显式引用“不等式（V.19）”。

### R4. 从二次互反律到类域论 (V.28)

- **对应英文:** From Quadratic Reciprocity to Class Field Theory
- **图谱节点:** `result-quadratic-reciprocity`
- **出现次数:** 1
- **证据 PDF 页:** 291
> 原文在 PDF 第 291 页显式引用“从二次互反律到类域论（V.28）”。

### R5. 遍历定理 (V.9)

- **对应英文:** Ergodic Theorems
- **图谱节点:** `result-ergodic`
- **出现次数:** 1
- **证据 PDF 页:** 292
> 原文在 PDF 第 292 页显式引用“遍历定理（V.9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
