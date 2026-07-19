---
id: section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91
lang: cn
name: 同态、同构与自同构
name_other: Homomorphisms, Isomorphisms, and Automorphisms
name_cn: 同态、同构与自同构
name_en: Homomorphisms, Isomorphisms, and Automorphisms
kind: section
kind_label: 原文章节
branch: foundations
branch_name: 基础、逻辑与集合
summary: 本节围绕“同态、同构与自同构”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。
summary_cn: 本节围绕“同态、同构与自同构”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。
summary_en: Within “Some Fundamental Mathematical Definitions,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “Homomorphisms, Isomorphisms, and Automorphisms.” It is indexed as part of Foundations,
  Logic & Set Theory and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- isomorphic
- 非
- ho
- automorphism
- momorphism
- 伽罗瓦群
- ker
- nel
- quotient 映射
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？
section: I.3 §4.1
book_page: 27
book_page_end: 28
pdf_page: 50
pdf_page_end: 51
author: null
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#a78bfa'
keywords:
- 同态、同构与自同构
- Homomorphisms, Isomorphisms, and Automorphisms
- I.3 §4.1
- 若干基础数学定义
- Some Fundamental Mathematical Definitions
- isomorphic
- 非
- ho
- automorphism
- momorphism
- 伽罗瓦群
- ker
- nel
- quotient 映射
source_synopsis_en: ''
outline: []
parent: section-article-i-3-some-fundamental-mathematical-definitions-4-functions-between-algebraic-structures-831788c
parent_article: overview-fundamental-definitions
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 2f8cb5938f7a1f77aedaeba6c4d4a15aea3d4288ec7c465a03c7f2dd313829fe
source_character_count: 7971
content_path: cn/foundations/section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91.md
relations:
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-functions-between-algebraic-structures-831788c
  type: belongs_to
  label: 归属
  note: “同态、同构与自同构”是“代数结构之间的映射”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: core-homomorphism
  type: explains
  label: 解释
  note: 原文章节“同态、同构与自同构”直接解释或展开知识节点“同态”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: core-isomorphism
  type: explains
  label: 解释
  note: 原文章节“同态、同构与自同构”直接解释或展开知识节点“同构”。
  directed: true
  weight: 0.78
  hidden: false
  layer: source-alignment
- target: field-algebraic-numbers
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同态、同构与自同构”显式引用“代数数论（IV.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 51
  count: 1
  evidence_en:
  - quintic [V.21], as well as large parts of algebraic number theory [IV.1]. An important concept associated with a homomor-
- target: section-core-axiom-2-2-functions-2e3888a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同态、同构与自同构”显式引用“Functions（I.2 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 50
  count: 1
  evidence_en:
  - simply say that an isomorphism is a homomorphism that is also a bijection [I.2 §2.2]. That is, f is a one-toone correspondence
    between X and Y that preserves
- target: result-quintic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同态、同构与自同构”显式引用“五次方程不可根式求解（V.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 51
  count: 1
  evidence_en:
  - component of the proof of the insolubility of the quintic [V.21], as well as large parts of algebraic number theory [IV.1].
- target: concept-rings-ideals-modules
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“同态、同构与自同构”显式引用“环、理想与模（III.81）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 51
  count: 2
  evidence_en:
  - tient group G/H with kernel H . Similarly, the kernel of any ring homomorphism is an ideal [III.81], and every ideal I
    in a ring R is the kernel of a “quotient map”
  - from R to R/I . (This quotient construction is discussed in more detail in rings, ideals, and modules [III.81].) 4.2
math_content_version: 0.5.0
source_catalog_id: section-article-i-3-some-fundamental-mathematical-definitions-4-1-homomorphisms-isomorphisms-and-automorphisms-6e68d91
definition_count: 6
theory_statement_count: 4
formula_count: 27
concept_marker_count: 9
expanded_reference_count: 4
formula_confidence:
  high: 18
  medium: 1
  low: 8
---

# 同态、同构与自同构

> English: **Homomorphisms, Isomorphisms, and Automorphisms**

## 概览

本节围绕“同态、同构与自同构”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“若干基础数学定义”以及基础、逻辑与集合知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**基础、逻辑与集合**
- 原书位置：**I.3 §4.1**
- 书中页码：**27**
- PDF 页码：**50**
- 所属文章：**若干基础数学定义** / Some Fundamental Mathematical Definitions

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？
- 无限对象应如何组织？

## 直接联系

- **归属** → **代数结构之间的映射**：“同态、同构与自同构”是“代数结构之间的映射”之下的原文章节节点。
- **解释** → **同态**：原文章节“同态、同构与自同构”直接解释或展开知识节点“同态”。
- **解释** → **同构**：原文章节“同态、同构与自同构”直接解释或展开知识节点“同构”。
- **书内交叉引用** → **代数数论**：原书在“同态、同构与自同构”中显式指向“代数数论”（聚合 1 次）。
- **书内交叉引用** → **函数**：原书在“同态、同构与自同构”中显式指向“函数”（聚合 1 次）。
- **书内交叉引用** → **五次方程不可根式求解**：原书在“同态、同构与自同构”中显式指向“五次方程不可根式求解”（聚合 1 次）。
- **书内交叉引用** → **环、理想与模**：原书在“同态、同构与自同构”中显式指向“环、理想与模”（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Homomorphisms, Isomorphisms, and Automorphisms：完整数学理论卡

> English: **Homomorphisms, Isomorphisms, and Automorphisms**

## 来源与覆盖

- **原书位置:** I.3 §4.1
- **数学分支:** foundations
- **定义陈述:** 6
- **理论陈述:** 4
- **公式:** 27
- **概念标记:** 9
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. momorphism

- **英文术语:** momorphism
- **证据位置:** PDF p.50-51; confidence `high`

**中文结构化表述：** 原文将该对象命名为“momorphism”；严格条件见英文陈述。

**原文严谨表述：**

> A function that preserves structure is called a homomorphism, though homomorphisms of particular mathematical structures often have their own names: for example, a homomorphism of vector spaces is called a linear map.

### D2. isomorphic

- **英文术语:** isomorphic
- **证据位置:** PDF p.50-51; confidence `medium`

**中文结构化表述：** “isomorphic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (The proof depends on the fact that the zero in Y has no multiplicative inverse.) In general, if there is an isomorphism between two algebraic structures X and Y, then X and Y are said to be isomorphic (coming from the Greek words for “same” and “shape”).

### D3. isomorphic

- **英文术语:** isomorphic
- **证据位置:** PDF p.50-51; confidence `medium`

**中文结构化表述：** “isomorphic”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Loosely, the word “isomorphic” means “the same in all essential respects,” where what counts as essential is precisely the algebraic structure.

### D4. isomorphic

- **英文术语:** isomorphic
- **证据位置:** PDF p.50-51; confidence `medium`

**中文结构化表述：** “isomorphic”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> What is absolutely not essential is the nature of the objects that have the structure: for example, one group might consist of certain complex numbers, another of integers modulo a prime p, and a third of rotations of a geometrical figure, and they could all turn out to be isomorphic.

### D5. 伽罗瓦群

- **英文术语:** Galois groups
- **证据位置:** PDF p.50-51; confidence `medium`

**中文结构化表述：** “伽罗瓦群”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> The automorphism groups associated with certain field extensions are called Galois groups, and are a vital component of the proof of the insolubility of the quintic [V.21], as well as large parts of algebraic number theory [IV.1].

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.50-51; confidence `high`

**中文结构化表述：** “”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> This is defined to be the set of all elements x of X such that φ(x) is the identity element of Y (where this means the additive identity if X and Y are structures that involve both additive and multiplicative binary operations).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.50 · `high`

$$
f : X \to Y
$$

- **原始转写:** `f : X →Y`
- **英文上下文:** every homomorphism f : X →Y that is not identically
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.50 · `high`

$$
ab = c
$$

- **原始转写:** `ab = c`
- **英文上下文:** elements of X such that ab = c, then, if f is to preserve
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.50 · `medium`

$$
X, f(a)f(b)
$$

- **原始转写:** `X, f(a)f(b)`
- **英文上下文:** the algebraic structure of X, f(a)f(b) must equal f (c)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.50 · `high`

$$
\text{and} f(a)f(b) f(a) = + f(c) f(b) \text{\text{whenever}} = f(c) \text{\text{whenever}} ab = c a + b = c
$$

- **原始转写:** `and f(a)f(b) f(a) = + f(c) f(b) whenever = f(c) whenever ab = c a + b = c`
- **英文上下文:** tiplication, then a function f : X →Y will be interestintegers modulo a prime p, and a third of rotations of isomorphic. The idea that two mathematical construcspaces, the functions of interest are ones that preserve
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.50 · `high`

$$
af(v) + bf(w).
$$

- **原始转写:** `af(v) + bf(w).`
- **英文上下文:** linear combinations: if V and W are vector spaces, then in a deeper sense be “the same” is one of the most important in mathematics. A function that preserves structure is called a ho-
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.50 · `high`

$$
f (av + bw)
$$

- **原始转写:** `f (av + bw)`
- **英文上下文:** linear combinations: if V and W are vector spaces, then in a deeper sense be “the same” is one of the most important in mathematics. A function that preserves structure is called a ho-
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.50 · `high`

$$
g : Y \to X
$$

- **原始转写:** `g : Y →X`
- **英文上下文:** groups, f : X →Y is a homomorphism with inverse g : Y →X, and
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.50 · `high`

$$
uv = w
$$

- **原始转写:** `uv = w`
- **英文上下文:** u, v, and w are elements of Y with uv = w, then we must show that
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.50 · `high`

$$
\text{since} f \text{and} g a = g(u), b = g(v), \text{and} d = g(w).
$$

- **原始转写:** `Since f and g a = g(u), b = g(v), and d = g(w).`
- **英文上下文:** u, v, and w are elements of Y with uv = w, then we must show that example. Let X and Y be groups and let f : X →Y be the homomorphism. But then f(c) = f(d), which implies that c = d (just f preserves the structure of X, since whenever ab = c,
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.50 · `high`

$$
g(u)g(v) = g(w)
$$

- **原始转写:** `g(u)g(v) = g(w)`
- **英文上下文:** u, v, and w are elements of Y with uv = w, then we must show that example. Let X and Y be groups and let f : X →Y be the homomorphism. But then f(c) = f(d), which implies that c = d (just f preserves the structure of X, since whenever ab = c,
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.50 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
w f(a) = u, f(b) = v, and f(d) =
```

- **原始转写:** `w f(a) = u, f(b) = v, and f(d) =`
- **英文上下文:** u, v, and w are elements of Y with uv = w, then we must show that example. Let X and Y be groups and let f : X →Y be the homomorphism. But then f(c) = f(d), which implies that c = d (just f preserves the structure of X, since whenever ab = c,
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.50 · `high`

$$
c = ab. \text{then} w = uv = f(a)f(b) = f(c), \text{since} f
$$

- **原始转写:** `c = ab. Then w = uv = f(a)f(b) = f(c), since f`
- **英文上下文:** u, v, and w are elements of Y with uv = w, then we must show that example. Let X and Y be groups and let f : X →Y be the homomorphism. But then f(c) = f(d), which implies that c = d (just f preserves the structure of X, since whenever ab = c,
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.50 · `high`

$$
f(c) = f(d)
$$

- **原始转写:** `f(c) = f(d)`
- **英文上下文:** homomorphism. But then f(c) = f(d), which implies that c = d (just
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.50 · `high`

$$
ab = c,
$$

- **原始转写:** `ab = c,`
- **英文上下文:** f preserves the structure of X, since whenever ab = c,
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.50 · `high`

$$
ab = d
$$

- **原始转写:** `ab = d`
- **英文上下文:** apply the function g to f(c) and f(d)). Therefore ab = d, which tells
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.50 · `high`

$$
f(a)f(b) = ee = e = f(c)
$$

- **原始转写:** `f(a)f(b) = ee = e = f(c)`
- **英文上下文:** f preserves the structure of X, since whenever ab = c, apply the function g to f(c) and f(d)). Therefore ab = d, which tells us that g(u)g(v) = g(w), as we needed to show.
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.51 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2). If f :
```

- **原始转写:** `2). If f :`
- **英文上下文:** √ To illustrate, let us take the example of Q(
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. equation-or-identity · PDF p.51 · `high`

$$
f(1) = 1.
$$

- **原始转写:** `f(1) = 1.`
- **英文上下文:** √ (This follows easily from the fact that 1 is the only multiplicative identity.) It follows that f(2) = f(1 + 1) =
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.51 · `high`

$$
\mathbb{Q}( 2) \to \mathbb{Q}( 2)
$$

- **原始转写:** `Q(2) →Q(2)`
- **英文上下文:** √ (This follows easily from the fact that 1 is the only multiplicative identity.) It follows that f(2) = f(1 + 1) =
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.51 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(2) = f(1 + 1) =
```

- **原始转写:** `f(2) = f(1 + 1) =`
- **英文上下文:** tiplicative identity.) It follows that f(2) = f(1 + 1) =
- **转写说明:** expression appears truncated

### F21. equation-or-identity · PDF p.51 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (1) + f(1) = 1 + 1 =
```

- **原始转写:** `f (1) + f(1) = 1 + 1 =`
- **英文上下文:** f (1) + f(1) = 1 + 1 = 2. Continuing like this, we
- **转写说明:** expression appears truncated

### F22. equation-or-identity · PDF p.51 · `high`

$$
f(n) = n
$$

- **原始转写:** `f(n) = n`
- **英文上下文:** can show that f(n) = n for every positive integer n.
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.51 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (-n) f(n) = - +f(n) f( = --n) =n. Finally, f(n + f(p/q) (-n)) = = f( f (p)/f (q)0) = 0, so =
```

- **原始转写:** `f (-n) f(n) = - +f(n) f(= --n) =n. Finally, f(n + f(p/q) (-n)) = = f(f (p)/f (q)0) = 0, so =`
- **英文上下文:** f (1) + f(1) = 1 + 1 = 2. Continuing like this, we can show that f(n) = n for every positive integer n. p/q when p and q are integers with q ̸= 0. So f takes every rational number to itself. What can we say about
- **转写说明:** expression appears truncated

### F24. equation-or-identity · PDF p.51 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2) = f(2) = 2,
```

- **原始转写:** `2) = f(2) = 2,`
- **英文上下文:** 2) = f(2 · f (√
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F25. equation-or-identity · PDF p.51 · `high`

$$
2)? Well, f( 2)f( 2) = f(
$$

- **原始转写:** `2)? Well, f(2)f(2) = f(`
- **英文上下文:** √ 2 · 2) = f(2) = 2,
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.51 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(a+b
```

- **原始转写:** `f(a+b`
- **英文上下文:** is the “trivial” one, f(a+b
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. equation-or-identity · PDF p.51 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2) = a+b 2) = a -b
```

- **原始转写:** `2) = a+b2) = a -b`
- **英文上下文:** √ is the more interesting one, f(a + b This observation demonstrates that there is no alge-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.50-51 · `medium`

**中文导读：** 这是“Homomorphisms, Isomorphisms, and Automorphisms”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Let X and Y be groups and let f : X → Y be the function that takes every element of X to the identity element e of Y.

### T2. 理论陈述 · PDF p.50-51 · `medium`

**中文导读：** 这是“Homomorphisms, Isomorphisms, and Automorphisms”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But then f(c) = f(d), which implies that c = d (just apply the function g to f(c) and f(d)).

### T3. 公式性陈述 · PDF p.50-51 · `medium`

**中文导读：** 这是“Homomorphisms, Isomorphisms, and Automorphisms”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (This follows easily from the fact that 1 is the only multiplicative identity.) It follows that f(2) = f(1 + 1) = f (1) + f(1) = 1 + 1 = 2.

### T4. 公式性陈述 · PDF p.50-51 · `medium`

**中文导读：** 这是“Homomorphisms, Isomorphisms, and Automorphisms”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is defined to be the set of all elements x of X such that φ(x) is the identity element of Y (where this means the additive identity if X and Y are structures that involve both additive and multiplicative binary operations).


## 数学概念清单

- **isomorphic — isomorphic** · PDF p.50
- **非 — not** · PDF p.50
- **ho — ho-** · PDF p.50
- **automorphism — automorphism** · PDF p.50
- **momorphism — momorphism** · PDF p.50
- **伽罗瓦群 — Galois groups** · PDF p.51
- **ker — ker-** · PDF p.51
- **nel — nel** · PDF p.51
- **quotient 映射 — quotient map** · PDF p.51

## 展开的原书交叉引用

### R1. 环、理想与模 (III.81)

- **对应英文:** Rings, Ideals, and Modules
- **图谱节点:** `concept-rings-ideals-modules`
- **出现次数:** 2
- **证据 PDF 页:** 51
> 原文在 PDF 第 51 页显式引用“环、理想与模（III.81）”。

### R2. Functions (I.2 §2.2)

- **对应英文:** Functions
- **图谱节点:** `section-core-axiom-2-2-functions-2e3888a`
- **出现次数:** 1
- **证据 PDF 页:** 50
> 原文在 PDF 第 50 页显式引用“Functions（I.2 §2.2）”。

### R3. 代数数论 (IV.1)

- **对应英文:** Algebraic Numbers
- **图谱节点:** `field-algebraic-numbers`
- **出现次数:** 1
- **证据 PDF 页:** 51
> 原文在 PDF 第 51 页显式引用“代数数论（IV.1）”。

### R4. 五次方程不可根式求解 (V.21)

- **对应英文:** The Insolubility of the Quintic
- **图谱节点:** `result-quintic`
- **出现次数:** 1
- **证据 PDF 页:** 51
> 原文在 PDF 第 51 页显式引用“五次方程不可根式求解（V.21）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
