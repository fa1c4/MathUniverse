---
id: section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611
lang: cn
name: 算术级数中的素数
name_other: Primes in Arithmetic Progressions
name_cn: 算术级数中的素数
name_en: Primes in Arithmetic Progressions
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“算术级数中的素数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“算术级数中的素数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Primes in Arithmetic Progressions.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- Dirichlet) characters
- character
- periodic
- multiplicative
- principal character
- Legendre symbol
- 二次 residue
- Dirichlet
- 函数
- Legendre-Jacobi
- symbol
- Euler product
- Siegel
- zeros
- Deuring-Heilbronn phenomenon
- class 数
- class 数
- 公式
- terms
- first counterexample
- Barban-Davenport-Halberstam 定理
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.2 §4
book_page: 338
book_page_end: 341
pdf_page: 361
pdf_page_end: 364
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 算术级数中的素数
- Primes in Arithmetic Progressions
- IV.2 §4
- 解析数论
- Analytic Number Theory
- Dirichlet) characters
- character
- periodic
- multiplicative
- principal character
- Legendre symbol
- 二次 residue
- Dirichlet
- 函数
- Legendre-Jacobi
- symbol
- Euler product
- Siegel
- zeros
- Deuring-Heilbronn phenomenon
- class 数
- 公式
- terms
- first counterexample
- Barban-Davenport-Halberstam 定理
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a33dd66b48b1f00d455f7e51a717a1759af8149e4b78bc35bed315904b55af44
source_character_count: 13137
content_path: cn/number-theory/section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: 归属
  note: “算术级数中的素数”是“解析数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-field-algebraic-numbers-7-class-numbers-and-the-unique-factorization-prope-7135c62
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算术级数中的素数”显式引用“Class Numbers and the Unique Factorization Property（IV.1 §7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 363
  count: 1
  evidence_en:
  - and class numbers , which are defined and discussed in algebraic numbers [IV.1 §7]. Dirichlet’s class number q )) = πh
    - q / √ q for q > 6,
- target: concept-l-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算术级数中的素数”显式引用“L 函数（III.47）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 363
  count: 1
  evidence_en:
  - 'Deuring-Heilbronn phenomenon : that zeros of L -functions [III.47] repel each other, rather like similarly charged particles.
    (This phenomenon is akin to the'
- target: concept-modular-arithmetic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“算术级数中的素数”显式引用“模算术（III.58）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 361
  count: 1
  evidence_en:
  - congruent to a mod q . (If you do not know what this means, see modular arithmetic [III.58].) Let us write π(x ; q, a)
    for this quantity. To start with, note that
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611
definition_count: 6
theory_statement_count: 19
formula_count: 63
concept_marker_count: 21
expanded_reference_count: 3
formula_confidence:
  medium: 11
  high: 31
  low: 21
---

# 算术级数中的素数

> English: **Primes in Arithmetic Progressions**

## 概览

本节围绕“算术级数中的素数”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.2 §4**
- 书中页码：**338**
- PDF 页码：**361**
- 作者：**Andrew Granville**
- 所属文章：**解析数论** / Analytic Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **解析数论**：“算术级数中的素数”是“解析数论”之下的原文章节节点。
- **书内交叉引用** → **类数与唯一分解性质**：原书在“算术级数中的素数”中显式指向“类数与唯一分解性质”（聚合 1 次）。
- **书内交叉引用** → **L 函数**：原书在“算术级数中的素数”中显式指向“L 函数”（聚合 1 次）。
- **书内交叉引用** → **模算术**：原书在“算术级数中的素数”中显式指向“模算术”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Primes in Arithmetic Progressions：完整数学理论卡

> English: **Primes in Arithmetic Progressions**

## 来源与覆盖

- **原书位置:** IV.2 §4
- **数学分支:** number-theory
- **定义陈述:** 6
- **理论陈述:** 19
- **公式:** 63
- **概念标记:** 21
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.361-364; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> (If you do not know what this means, see modular arithmetic [III.58].) Let us write π(x; q, a) for this quantity.

### D2. 二次 residue

- **英文术语:** quadratic residue
- **证据位置:** PDF p.361-364; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“二次 residue”： n is congruent mod q to a perfect square.) If q is composite, then a function known as the Legendre-Jacobi symbol (· q), which generalizes the Legendre symbol, is also a character。

**原文严谨表述：**

> (An integer n is called a quadratic residue mod q if n is congruent mod q to a perfect square.) If q is composite, then a function known as the Legendre-Jacobi symbol (· q), which generalizes the Legendre symbol, is also a character.

### D3. Definition 3

- **英文术语:** Definition 3
- **证据位置:** PDF p.361-364; confidence `medium`

**中文结构化表述：** 的充要条件为：L(1, (· q)) is small。

**原文严谨表述：**

> Another immediately implies that L(1, (· consequence is that h - q is small if and only if L(1, (· q)) is small.

### D4. Siegel

- **英文术语:** Siegel
- **证据位置:** PDF p.361-364; confidence `medium`

**中文结构化表述：** Siegel 的充要条件为：L(s, (· q)) has a real zero close to 1, that is, a Siegel zero β 。

**原文严谨表述：**

> This implies that L(1, (· q)) is small if and only if L(s, (· q)) has a real zero close to 1, that is, a Siegel zero β.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.361-364; confidence `medium`

**中文结构化表述：** 的充要条件为：h - q = 1, where q = 4 p - 1。

**原文严谨表述：**

> If we ask the more restricted question of when the polynomial x 2 + x + p is prime for x = 0, 1, 2,..., p - 2, then the answer, given by Rabinowitch, is rather surprising: it happens if and only if h - q = 1, where q = 4 p - 1.

### D6. Definition 6

- **英文术语:** Definition 6
- **证据位置:** PDF p.361-364; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> “Almost all” means that, out of all q less than √ x/(log x) 2, the proportion for which (11) does not hold for every a with (a, q) = 1 tends to 0 as x →∞.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.361 · `medium`

$$
\pi (x; q, a)
$$

- **原始转写:** `π(x; q, a)`
- **英文上下文:** π(x; q, a) for this quantity. To start with, note that
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.362 · `medium`

$$
2, -1 \text{if} n \equiv 4, -i \text{if} n \equiv 3, \text{and} 1 \text{if} n \equiv
$$

- **原始转写:** `2, -1 if n ≡4, -i if n ≡3, and 1 if n ≡`
- **英文上下文:** IV.2. Analytic Number Theory there is only one prime congruent to 2 mod 4, and indeed there can be no more than one prime in any
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.362 · `high`

$$
a, a + q, a + 2q,... \text{if} a \text{and} q
$$

- **原始转写:** `a, a + q, a + 2q,... if a and q`
- **英文上下文:** indeed there can be no more than one prime in any see that this is a character, note that the powers of 2 mod 5 are 2, 4, 3, 1, 2, 4, 3, 1,..., while the powers of have a common factor greater than 1. Let φ(q) denote
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.362 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, -1, -i, 1, i, -1, -i, 1, . . . .
```

- **原始转写:** `, -1, -i, 1, i, -1, -i, 1,....`
- **英文上下文:** 2 mod 5 are 2, 4, 3, 1, 2, 4, 3, 1,..., while the powers of have a common factor greater than 1. Let φ(q) denote the number of integers a, 1 ⩽a ⩽q, such that (a, q) = It can be shown that there are precisely φ(q) distinct
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. inequality · PDF p.362 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le a \le q
```

- **原始转写:** `⩽a ⩽q`
- **英文上下文:** the number of integers a, 1 ⩽a ⩽q, such that (a, q) =
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.362 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(a, q) =
```

- **原始转写:** `(a, q) =`
- **英文上下文:** the number of integers a, 1 ⩽a ⩽q, such that (a, q) =
- **转写说明:** expression appears truncated

### F7. inequality · PDF p.362 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a, a + q, a + 2q, . . . with 1 \le a < q
```

- **原始转写:** `a, a + q, a + 2q,... with 1 ⩽a < q`
- **英文上下文:** of the infinitely many primes belong to the φ(q) arithmula, in which the sum is over all characters mod q and ¯χ(a) denotes the complex conjugate of χ(a): and (a, q) = 1. Calculation reveals that the primes seem
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.362 · `medium`

$$
n \equiv a (\operatorname{mod} q),
$$

- **原始转写:** `n ≡a (mod q),`
- **英文上下文:** ⎨ \sum χ(a)χ(n)¯ = ⎩
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. equation-or-identity · PDF p.362 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\phi (q) \chi (a)\chi (n)¯ =
```

- **原始转写:** `φ(q)χ(a)χ(n)¯ =`
- **英文上下文:** \sum if n ≡a (mod q), otherwise. χ
- **转写说明:** expression appears truncated

### F10. mathematical-expression · PDF p.362 · `high`

$$
x \to \infty,
$$

- **原始转写:** `x →∞,`
- **英文上下文:** is, whenever (a, q) = 1, we might conjecture that, as ing the set of integers congruent to a mod q is equivalent to understanding the function that takes the value π(x; q, a) ∼π(x)
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.362 · `medium`

$$
\pi (x; q, a) ∼\pi (x)\phi (q).
$$

- **原始转写:** `π(x; q, a) ∼π(x)φ(q).`
- **英文上下文:** x →∞, lent to understanding the function that takes the value (11) 1 if n ≡a (mod q) and 0 otherwise. This function
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.362 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n \equiv a (
```

- **原始转写:** `n ≡a (`
- **英文上下文:** 1 if n ≡a (mod q) and 0 otherwise. This function
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. inequality · PDF p.362 · `high`

$$
pp prime_{m}\equiv a (\operatorname{mod}, m\ge q)1
$$

- **原始转写:** `pp primem≡a (mod, m⩾ q)1`
- **英文上下文:** is a function χ from Z to C with the following three properties (in ascending order of interest): (i) χ(n) = 0 whenever n and q have a common factor greater than 1;
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.362 · `high`

$$
p^{m} \le x
$$

- **原始转写:** `pm⩽x`
- **英文上下文:** \sum log p
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.362 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(i) \chi (n) =
```

- **原始转写:** `(i) χ(n) =`
- **英文上下文:** (i) χ(n) = 0 whenever n and q have a common factor
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.362 · `high`

$$
\chi (p^{m} ) \log p.
$$

- **原始转写:** `χ(pm) log p.`
- **英文上下文:** \sum χ(a)¯ =
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.362 · `medium`

$$
\phi (q) \chi (a)¯
$$

- **原始转写:** `φ(q)χ(a)¯`
- **英文上下文:** \sum χ(pm) log p. p prime, m⩾1 χ (mod q)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. equation-or-identity · PDF p.362 · `high`

$$
\chi (n + q) = \chi (n)
$$

- **原始转写:** `χ(n + q) = χ(n)`
- **英文上下文:** (ii) χ is periodic mod q (that is, χ(n + q) = χ(n) for
- **转写说明:** clean mathematical typography

### F19. inequality · PDF p.362 · `high`

$$
\chi (\operatorname{mod} q) p \text{prime}, m\ge 1
$$

- **原始转写:** `χ (mod q)p prime, m⩾1`
- **英文上下文:** = φ(q) pm⩽x \sum
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.362 · `high`

$$
\chi (mn) = \chi (m)\chi (n)
$$

- **原始转写:** `χ(mn) = χ(m)χ(n)`
- **英文上下文:** (iii) χ is multiplicative (that is, χ(mn) = χ(m)χ(n) for
- **转写说明:** clean mathematical typography

### F21. inequality · PDF p.362 · `high`

$$
\frac{\text{prime}}{p}_{p m \le}\frac{, m}{x}_{\ge 1} \chi (p^{m} ) \log p.
$$

- **原始转写:** `p primepm⩽, mx⩾1χ(pm) log p.`
- **英文上下文:** pm⩽x \sum χ(n)
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.362 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(n, q) =
```

- **原始转写:** `(n, q) =`
- **英文上下文:** (n, q) = 1 and 0 otherwise. If q is prime, then another
- **转写说明:** expression appears truncated

### F23. inequality · PDF p.362 · `high`

$$
L(s, \chi ) =_{n \ge 1} \chi (n)
$$

- **原始转写:** `L(s, χ) =n⩾1χ(n)`
- **英文上下文:** pm⩽x \sum -1
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.362 · `medium`

$$
1 -\chi (p)
$$

- **原始转写:** `1 -χ(p)`
- **英文上下文:** χ(n). (12)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F25. mathematical-expression · PDF p.362 · `medium`

$$
\chi (n)
$$

- **原始转写:** `χ(n)`
- **英文上下文:** \sum 1 -χ(p).
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. equation-or-identity · PDF p.362 · `high`

$$
q = 5. Set \chi (n) to be 0 \text{if} n \equiv 0 (\operatorname{mod} 5), i \text{if} n \equiv
$$

- **原始转写:** `q = 5. Set χ(n) to be 0 if n ≡0 (mod 5), i if n ≡`
- **英文上下文:** exception rather than the rule. Here is an example of a genuinely complex-valued character in the case ⎧ ⎨
- **转写说明:** clean mathematical typography

### F27. inequality · PDF p.362 · `high`

$$
n\ge 1
$$

- **原始转写:** `n⩾1`
- **英文上下文:** ns ps p prime
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(\rho , \chi ) =
```

- **原始转写:** `L(ρ, χ) =`
- **英文上下文:** of L(ρ, χ) = 0 in the critical strip satisfy Re(ρ) =
- **转写说明:** expression appears truncated

### F29. equation-or-identity · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(\rho ) =
```

- **原始转写:** `(ρ) =`
- **英文上下文:** of L(ρ, χ) = 0 in the critical strip satisfy Re(ρ) =
- **转写说明:** expression appears truncated

### F30. equation-or-identity · PDF p.363 · `high`

$$
\pi (x; q, a) =\pi (x)
$$

- **原始转写:** `π(x; q, a) =π(x)`
- **英文上下文:** that are congruent to a mod q can be estimated as √ x log2(qx)). φ(q)+ O(
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.363 · `high`

$$
\phi (q)+ O( x \log^{2}(qx)).
$$

- **原始转写:** `φ(q)+ O(x log2(qx)).`
- **英文上下文:** √ π(x; q, a) =π(x) (13) Therefore, the generalized Riemann hypothesis implies
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)x_{q}^{\beta}/\beta \phi (q).
```

- **原始转写:** `q)xβ/βφ(q).`
- **英文上下文:** it turns out that in the explicit formula there are now two obviously large terms: x/φ(q) and -(a When (a q) = 1 it appears that they might almost cancel
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F33. equation-or-identity · PDF p.363 · `high`

$$
x -a\beta = (x -x^{\beta}) + x^{\beta}
$$

- **原始转写:** `x -aβ= (x -xβ) + xβ`
- **英文上下文:** xβ 1 -1 ∼x(1 -β) log x. q
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.363 · `medium`

$$
∼x(1 -\beta ) \log x.
$$

- **原始转写:** `∼x(1 -β) log x.`
- **英文上下文:** x -a β= (x -xβ) + xβ q β
- **转写说明:** fragment, residual prose, or long multi-line expression

### F35. equation-or-identity · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{q} = -
```

- **原始转写:** `q) = -`
- **英文上下文:** q) = -1, the same two terms tell us that
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. mathematical-expression · PDF p.363 · `medium`

$$
(1 -\beta )
$$

- **原始转写:** `(1 -β)`
- **英文上下文:** if (1 -β) log x is small, then there are twice as many
- **转写说明:** fragment, residual prose, or long multi-line expression

### F37. definition · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
))_{q} = \pi h_{- q} /\sqrt{}q for q > 6,
```

- **原始转写:** `q)) = πh-q/√q for q > 6,`
- **英文上下文:** and class numbers, which are defined and discussed in algebraic numbers [IV.1 §7]. Dirichlet’s class number formula states that L(1, (· where h-q is the class number of the field Q(√-q). A
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. mathematical-expression · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(1, (^{\cdot}
```

- **原始转写:** `L(1, (·`
- **英文上下文:** formula states that L(1, (·
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. mathematical-expression · PDF p.363 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\mathbb{Q}(\sqrt{}-q)
```

- **原始转写:** `Q(√-q)`
- **英文上下文:** where h-q is the class number of the field Q(√-q). A
- **转写说明:** clean mathematical typography

### F40. inequality · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
))_{q} \ge \pi /\sqrt{}q. Another_{q}))
```

- **原始转写:** `q)) ⩾π/√q. Anotherq))`
- **英文上下文:** where h-q is the class number of the field Q(√-q). A class number is always a positive integer, so this result is small. The reason this gives us information about Siegel zeros is that one can show that the derivative
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F41. mathematical-expression · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L^{′}(\sigma , (^{\cdot}
```

- **原始转写:** `L′(σ, (·`
- **英文上下文:** is small. The reason this gives us information about Siegel zeros is that one can show that the derivative q)) is positive (and not too small) for real numbers σ close to 1. This implies that L(1, (·
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F42. mathematical-expression · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
))_{q}
```

- **原始转写:** `q))`
- **英文上下文:** q)) is positive (and not too small) for real numbers σ close to 1. This implies that L(1, (· if and only if L(s, (· q)) has a real zero close to 1, that
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F43. mathematical-expression · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
L(s, (^{\cdot}
```

- **原始转写:** `L(s, (·`
- **英文上下文:** bers σ close to 1. This implies that L(1, (· q)) is small q)) has a real zero close to 1, that is, a Siegel zero β. When h-q = 1, the link is more
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F44. equation-or-identity · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
h_{- q} =
```

- **原始转写:** `h-q =`
- **英文上下文:** is, a Siegel zero β. When h-q = 1, the link is more
- **转写说明:** expression appears truncated

### F45. mathematical-expression · PDF p.363 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-6/(\pi \sqrt{}q)
```

- **原始转写:** `-6/(π√q)`
- **英文上下文:** imately 1-6/(π√q). (There are also more complicated
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
h_{- q} .)
```

- **原始转写:** `h-q.)`
- **英文上下文:** formulas for larger values of h-q.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F47. inequality · PDF p.363 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\beta > 1 -c/\sqrt{}q
```

- **原始转写:** `β > 1 -c/√q`
- **英文上下文:** numbers with β > 1 -c/√q; they can be shown to be
- **转写说明:** clean mathematical typography

### F48. inequality · PDF p.363 · `high`

$$
c_{\varepsilon} > 0
$$

- **原始转写:** `cε > 0`
- **英文上下文:** that for any ε > 0 there exists a constant cε > 0
- **转写说明:** clean mathematical typography

### F49. inequality · PDF p.363 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
))_{q} \ge c_{\varepsilon}q^{- \varepsilon}
```

- **原始转写:** `q)) ⩾cεq-ε`
- **英文上下文:** q)) ⩾cεq-ε. His proof was unsatis-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F50. mathematical-expression · PDF p.364 · `high`

$$
x \to \infty.
$$

- **原始转写:** `x →∞.`
- **英文上下文:** not hold for every a with (a, q) = 1 tends to 0 as x →∞.
- **转写说明:** clean mathematical typography

### F51. inequality · PDF p.364 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
q \le x/(
```

- **原始转写:** `q ⩽x/(`
- **英文上下文:** for “almost all” pairs q and a such that q ⩽x/(log x)2
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F52. equation-or-identity · PDF p.364 · `high`

$$
(a, q) = 1.
$$

- **原始转写:** `(a, q) = 1.`
- **英文上下文:** for “almost all” pairs q and a such that q ⩽x/(log x)2 take on prime values when we substitute in an integer. To see this, note that if p divides f(m) then p also divides f (m + p), f(m + 2p),.... However, there
- **转写说明:** clean mathematical typography

### F53. mathematical-expression · PDF p.364 · `high`

$$
f (m + p), f(m + 2p),...
$$

- **原始转写:** `f (m + p), f(m + 2p),...`
- **英文上下文:** and (a, q) = 1. ger. To see this, note that if p divides f(m) then p are some prime-rich polynomials, a famous example being the polynomial x2+ x + 41, which is prime for
- **转写说明:** clean mathematical typography

### F54. mathematical-expression · PDF p.364 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + x +
```

- **原始转写:** `x2+ x +`
- **英文上下文:** being the polynomial x2+ x + 41, which is prime for
- **转写说明:** expression appears truncated

### F55. equation-or-identity · PDF p.364 · `high`

$$
x = 0, 1, 2,...,
$$

- **原始转写:** `x = 0, 1, 2,...,`
- **英文上下文:** x = 0, 1, 2,..., 39. There are almost certainly quadratic
- **转写说明:** clean mathematical typography

### F56. mathematical-expression · PDF p.364 · `high`

$$
x^{2}+x +p
$$

- **原始转写:** `x2+x +p`
- **英文上下文:** might expect the number of primes between x and large. If we ask the more restricted question of when the x + y to be about y/ log x. That is, in terms of the prime-counting function π, we might expect that
- **转写说明:** clean mathematical typography

### F57. equation-or-identity · PDF p.364 · `high`

$$
x = 0, 1, 2,..., p -2,
$$

- **原始转写:** `x = 0, 1, 2,..., p -2,`
- **英文上下文:** might expect the number of primes between x and large. If we ask the more restricted question of when the x + y to be about y/ log x. That is, in terms of the prime-counting function π, we might expect that
- **转写说明:** clean mathematical typography

### F58. inequality · PDF p.364 · `high`

$$
|y| \le x/
$$

- **原始转写:** `|y| ⩽x/`
- **英文上下文:** for |y| ⩽x/2. However, we have to be a little careful
- **转写说明:** clean mathematical typography

### F59. equation-or-identity · PDF p.364 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 4 \times 41 -1.
```

- **原始转写:** `= 4 × 41 -1.`
- **英文上下文:** with h-q = 1, the largest of which is 163 = 4 × 41 -1.
- **转写说明:** clean mathematical typography

### F60. mathematical-expression · PDF p.364 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x)^{2}.
```

- **原始转写:** `x)2.`
- **英文上下文:** (14) should hold when |y| is a little bigger than (log x)2.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F61. inequality · PDF p.364 · `high`

$$
h_{- q} \ge
$$

- **原始转写:** `h-q ⩾`
- **英文上下文:** to date, showing that h-q ⩾
- **转写说明:** clean mathematical typography

### F62. mathematical-expression · PDF p.364 · `medium`

$$
L(s, (\frac{\cdot}{q})).
$$

- **原始转写:** `L(s, (q·)).`
- **英文上下文:** the right of1 yet another type of L-function to repel the zeros of This idea that primes are well-distributed in arithassuming the Riemann hypothesis, that such methods
- **转写说明:** fragment, residual prose, or long multi-line expression

### F63. mathematical-expression · PDF p.364 · `high`

$$
x^{7 / 12}
$$

- **原始转写:** `x7/12`
- **英文上下文:** a little bigger than x7/12; but there is little hope, even
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.361-364 · `high`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That is, whenever (a, q) = 1, we might conjecture that, as x →∞, π(x; q, a) ∼ π(x) φ(q).

### T2. 定理 · PDF p.361-364 · `high`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is a famous theorem of dirichlet [VI.36].

### T3. 理论陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that there are precisely φ(q) distinct characters mod q.

### T4. 公式性陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Their usefulness to us comes from the properties above, together with the following formula, in which the sum is over all characters mod q and ¯ χ(a) denotes the complex conjugate of χ(a) : ⎧ ⎨ ∑ if n ≡ a (mod q), χ(a)χ(n) ¯ = ⎩ φ(q) otherwise. χ What is this formula doing for us?

### T5. 公式性陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This function appears on the right-hand side of the formula.

### T6. 公式性陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> From the formula, it follows that ∑ log p p prime, m ⩾ 1 p m ⩽ x p m ≡ a (mod q) ∑ ∑ χ(p m) log p. χ(a) ¯ = φ(q) p prime, m ⩾ 1 χ (mod q) p m ⩽ x The sum on the left-hand side is a natural adaptation of the sum we considered earlier when we were counting all primes.

### T7. 公式性陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> And we can estimate it if we can get good estimates for each of the sums ∑ χ(p m) log p. p prime, m ⩾ 1 p m ⩽ x We approach these sums much as we did before, obtaining an explicit formula, analogous to (7), (10), now in terms of the zeros of the Dirichlet L -function : ∑ χ(n).

### T8. 公式性陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In particular, it is here that the multiplicativity of χ is all-important, since it gives us a formula similar to (1): - 1 ∑ χ(n) 1 - χ(p).

### T9. 公式性陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We also believe the “generalized Riemann hypothesis” that all zeros ρ of L(ρ, χ) = 0 in the critical strip satisfy Re (ρ) = This would imply that the number of primes up to x that are congruent to a mod q can be estimated as √ π(x; q, a) = π(x) x log 2 (qx)). φ(q) + O(Therefore, the generalized Riemann hypothesis implies the estimate we were hoping for (formula (11)), provided that x is a little bigger than q 2.

### T10. 定理 · PDF p.361-364 · `high`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Although we can more or less translate the proof of the prime number theorem over into this new setting, we find that it gives (11) only when x is very large.

### T11. 定理 · PDF p.361-364 · `high`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We see a new type of problem emerging here, in which we are asking for a good starting point for the range of x for which we obtain good estimates, as a function of the modulus q; this does not have an analogy in our exploration of the prime number theorem.

### T12. 公式性陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If there are Siegel zeros, then we go 2. back to the explicit formula, which is similar to (7) but now concerns zeros of L(s, χ).

### T13. 公式性陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If β is a Siegel zero, then it turns out that in the explicit formula there are now (13) two obviously large terms: x/φ(q) and - (a q)x β /βφ(q).

### T14. 理论陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> When (a q) = 1 it appears that they might almost cancel (since β is close to 1), but with more care we obtain x β 1 - 1 x - a β = (x - x β) + x β ∼ x(1 - β) log x. q β This is a smaller main term than before, but it is not too hard to show that it is bigger than the contributions of all of the other zeros combined, because the Deuring-Heilbronn phenomenon implies that the Siegel zero repels those zeros, forcing them to be far to the left.

### T15. 公式性陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Dirichlet’s class number q)) = πh - q / √ q for q > 6, formula states that L(1, (· where h - q is the class number of the field Q (√ - q).

### T16. 理论陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Another immediately implies that L(1, (· consequence is that h - q is small if and only if L(1, (· q)) is small.

### T17. 理论陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This implies that L(1, (· q)) is small if and only if L(s, (· q)) has a real zero close to 1, that is, a Siegel zero β.

### T18. 理论陈述 · PDF p.361-364 · `medium`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> When h - q = 1, the link is more direct: it can be shown that the Siegel zero β is approximately 1 - 6 /(π √ q).

### T19. 定理 · PDF p.361-364 · `high`

**中文导读：** 这是“Primes in Arithmetic Progressions”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Barban-Davenport-Halberstam theorem gives a weaker result, but it is valid for the whole feasible range: for any given large x, the estimate (11) holds for “almost all” pairs q and a such that q ⩽ x/(log x) 2 and (a, q) = 1.


## 数学概念清单

- **Dirichlet) characters — Dirichlet) characters** · PDF p.362
- **character — character** · PDF p.362
- **periodic — periodic** · PDF p.362
- **multiplicative — multiplicative** · PDF p.362
- **principal character — principal character** · PDF p.362
- **Legendre symbol — Legendre symbol** · PDF p.362
- **二次 residue — quadratic residue** · PDF p.362
- **Dirichlet — Dirichlet** · PDF p.362
- **函数 — -function** · PDF p.362
- **Legendre-Jacobi — Legendre-Jacobi** · PDF p.362
- **symbol — symbol** · PDF p.362
- **Euler product — Euler product** · PDF p.363
- **Siegel — Siegel** · PDF p.363
- **zeros — zeros** · PDF p.363
- **Deuring-Heilbronn phenomenon — Deuring-Heilbronn phenomenon** · PDF p.363
- **class 数 — class numbers** · PDF p.363
- **class 数 — class number** · PDF p.363
- **公式 — formula** · PDF p.363
- **terms — in terms** · PDF p.363
- **first counterexample — of the first counterexample** · PDF p.363
- **Barban-Davenport-Halberstam 定理 — Barban-Davenport-Halberstam theorem** · PDF p.364

## 展开的原书交叉引用

### R1. L 函数 (III.47)

- **对应英文:** L-Functions
- **图谱节点:** `concept-l-functions`
- **出现次数:** 1
- **证据 PDF 页:** 363
> 原文在 PDF 第 363 页显式引用“L 函数（III.47）”。

### R2. 模算术 (III.58)

- **对应英文:** Modular Arithmetic
- **图谱节点:** `concept-modular-arithmetic`
- **出现次数:** 1
- **证据 PDF 页:** 361
> 原文在 PDF 第 361 页显式引用“模算术（III.58）”。

### R3. Class Numbers and the Unique Factorization Property (IV.1 §7)

- **对应英文:** Class Numbers and the Unique Factorization Property
- **图谱节点:** `section-field-algebraic-numbers-7-class-numbers-and-the-unique-factorization-prope-7135c62`
- **出现次数:** 1
- **证据 PDF 页:** 363
> 原文在 PDF 第 363 页显式引用“Class Numbers and the Unique Factorization Property（IV.1 §7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
