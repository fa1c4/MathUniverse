---
id: section-field-analytic-number-theory-11-the-circle-method-6557595
lang: cn
name: 圆法
name_other: The Circle Method
name_cn: 圆法
name_en: The Circle Method
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“圆法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“圆法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The Circle Method.” It is indexed as part of Number Theory and connected to the source hierarchy and
  every explicit cross-reference detected in the book.
intuition: ''
objects:
- 圆方法
- major arcs
- minor arcs
- 椭圆曲线
- discriminant
- exponential
- sums
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.2 §11
book_page: 346
book_page_end: 347
pdf_page: 369
pdf_page_end: 370
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 圆法
- The Circle Method
- IV.2 §11
- 解析数论
- Analytic Number Theory
- 圆方法
- major arcs
- minor arcs
- 椭圆曲线
- discriminant
- exponential
- sums
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 55a00914184f95097e27e36fdf30d69529a6cd3a9fd1a4c8b28e87bbaa8be068
source_character_count: 3962
content_path: cn/number-theory/section-field-analytic-number-theory-11-the-circle-method-6557595.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: 归属
  note: “圆法”是“解析数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-weil
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“圆法”显式引用“Weil 猜想（V.35）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 370
  count: 1
  evidence_en:
  - has about p k - 1 summands, each of absolute value 1. (See the weil conjectures [V.35].) (3) We discussed earlier the
    fact that the values of ζ(s)
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-11-the-circle-method-6557595
definition_count: 2
theory_statement_count: 3
formula_count: 51
concept_marker_count: 7
expanded_reference_count: 1
formula_confidence:
  high: 39
  low: 5
  medium: 7
---

# 圆法

> English: **The Circle Method**

## 概览

本节围绕“圆法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.2 §11**
- 书中页码：**346**
- PDF 页码：**369**
- 作者：**Andrew Granville**
- 所属文章：**解析数论** / Analytic Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **解析数论**：“圆法”是“解析数论”之下的原文章节节点。
- **书内交叉引用** → **Weil 猜想**：原书在“圆法”中显式指向“Weil 猜想”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The Circle Method：完整数学理论卡

> English: **The Circle Method**

## 来源与覆盖

- **原书位置:** IV.2 §11
- **数学分支:** number-theory
- **定义陈述:** 2
- **理论陈述:** 3
- **公式:** 51
- **概念标记:** 7
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. major arcs

- **英文术语:** major arcs
- **证据位置:** PDF p.369-370; confidence `medium`

**中文结构化表述：** “major arcs”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> For in this case, ℓ ∑ ∑ e 2i πaℓ/m P = m p ⩽ n, (a,m) = 1 p ≡ a (mod m) ∑ φ(m) = μ(m) π(n) e 2i πaℓ/m π(n) φ(m). ≈ (a,m) = 1 If t is sufficiently close to ℓ/m, then P(t) ≈ P(ℓ/m); such values of t are called the major arcs and we believe that the integral over the major arcs gives, in total, a very good approximation to r(n); indeed, we get something very close to the quantity one predicts from something like (15).

### D2. exponential

- **英文术语:** exponential
- **证据位置:** PDF p.369-370; confidence `medium`

**中文结构化表述：** “exponential”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Sums like P(j/m) in the paragraph above or more n ⩽ N e 2i πn k /m are called exponential simple sums like sums.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.369 · `high`

$$
n = 0,
$$

- **原始转写:** `n = 0,`
- **英文上下文:** ⎧ ⎨ e2iπntdt = ⎩
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.369 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
d^{2i \pi nt}t =
```

- **原始转写:** `2iπntdt =`
- **英文上下文:** ⎨ if n = 0, ⎩ otherwise.
- **转写说明:** expression appears truncated

### F3. equation-or-identity · PDF p.369 · `high`

$$
p+q = n
$$

- **原始转写:** `p+q = n`
- **英文上下文:** solutions to the equation p+q = n with p and q prime,
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.369 · `high`

$$
d^{\pi (p + q - n)t}t
$$

- **原始转写:** `π(p+q-n)tdt`
- **英文上下文:** we can express it as an integral as follows: \sum r(n) = p,q⩽n
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.369 · `high`

$$
r(n) =_{p,q \le n}
$$

- **原始转写:** `r(n) =p,q⩽n`
- **英文上下文:** \sum e2iπ(p+q-n)tdt both prime
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.369 · `high`

$$
-2i\pi nt p \text{prime}, p\le n
$$

- **原始转写:** `-2iπntp prime, p⩽n`
- **英文上下文:** both prime \sum The first equality holds because the integrand is 0 when p + q ̸= n and 1 otherwise, and the second is easy to
- **转写说明:** clean mathematical typography

### F7. equation-or-identity · PDF p.369 · `high`

$$
p + q \ne n
$$

- **原始转写:** `p + q ̸= n`
- **英文上下文:** p + q ̸= n and 1 otherwise, and the second is easy to
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.369 · `high`

$$
e_{p \le n}^{2i \pi pt} when t
$$

- **原始转写:** `p⩽ne2iπpt when t`
- **英文上下文:** is not the case. For instance, the prime number theorem for arithmetic progressions allows us to estimate small. For in this case, ℓ
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.369 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P(t) = ℓ/m with m
```

- **原始转写:** `P(t) = ℓ/m with m`
- **英文上下文:** is not the case. For instance, the prime number theorem for arithmetic progressions allows us to estimate small. For in this case, ℓ
- **转写说明:** clean mathematical typography

### F10. inequality · PDF p.369 · `high`

$$
\pi aℓ/m p\le n,
$$

- **原始转写:** `πaℓ/mp⩽n,`
- **英文上下文:** \sum (a,m)=1 p≡a
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.369 · `high`

$$
(a,m)=1
$$

- **原始转写:** `(a,m)=1`
- **英文上下文:** m p⩽n, p≡a (mod m)
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.369 · `high`

$$
\phi (m)^{p \equiv a ( \operatorname{mod}}= \mu (m) \pi (n)^{m)}
$$

- **原始转写:** `φ(m)p≡a(mod= μ(m) π(n) m)`
- **英文上下文:** p⩽n, (a,m)=1 e2iπaℓ/m π(n) φ(m).
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.369 · `high`

$$
\pi (n)_{\pi aℓ/m}
$$

- **原始转写:** `πaℓ/m π(n)`
- **英文上下文:** \sum φ(m)= μ(m) π(n) φ(m). ≈
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.369 · `medium`

$$
\phi (m).
$$

- **原始转写:** `φ(m).`
- **英文上下文:** φ(m)= μ(m) π(n) e2iπaℓ/m π(n) ≈ (a,m)=1
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.369 · `high`

$$
\text{if} t^{(a,m) = 1}
$$

- **原始转写:** `If t(a,m)=1`
- **英文上下文:** φ(m). ≈ such values of t are called the major arcs and we believe that the integral over the major arcs gives, in total,
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.369 · `medium`

$$
ℓ/m, \text{then} P(t) \approx P(ℓ/m);
$$

- **原始转写:** `ℓ/m, then P(t) ≈P(ℓ/m);`
- **英文上下文:** φ(m). ≈ such values of t are called the major arcs and we believe that the integral over the major arcs gives, in total,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.370 · `high`

$$
(\alpha s + \beta )/(\gamma s + \delta )
$$

- **原始转写:** `(αs + β)/(γs + δ)`
- **英文上下文:** function at s is related to the value of the function at ⎧ ⎨ m-1
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.370 · `medium`

$$
m-1
$$

- **原始转写:** `m-1`
- **英文上下文:** (αs + β)/(γs + δ), for some integers α, β, γ, δ satisfy- ⎨ \sum if n ≡0
- **转写说明:** fragment, residual prose, or long multi-line expression

### F19. mathematical-expression · PDF p.370 · `medium`

$$
n \equiv 0 (\operatorname{mod} m),
$$

- **原始转写:** `n ≡0(mod m),`
- **英文上下文:** m-1 \sum e2iπjn/mdt = ing αδ-βγ = 1. Sometimes an exponential sum can be
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. equation-or-identity · PDF p.370 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
d_{j = 0}^{\pi jn/m}t =
```

- **原始转写:** `j=0πjn/mdt =`
- **英文上下文:** if n ≡0 (mod m), related to the value of a modular function, and subse- (which holds for any given integer m ⩾1), we have that
- **转写说明:** expression appears truncated

### F21. equation-or-identity · PDF p.370 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\alpha \delta -\beta \gamma =
```

- **原始转写:** `αδ-βγ =`
- **英文上下文:** ing αδ-βγ = 1. Sometimes an exponential sum can be
- **转写说明:** expression appears truncated

### F22. mathematical-expression · PDF p.370 · `high`

$$
e^{m - 1 2i \pi j(p + q - n)/m}
$$

- **原始转写:** `m-1e2iπj(p+q-n)/m`
- **英文上下文:** quently to the value of that modular function at another point, using the symmetry of the function. r(n) = m
- **转写说明:** clean mathematical typography

### F23. inequality · PDF p.370 · `high`

$$
r(n) =_{p,q \le n j = 0}
$$

- **原始转写:** `r(n) =p,q⩽nj=0`
- **英文上下文:** \sum e2iπj(p+q-n)/m both prime There are many types of L-functions beyond Dirichlet L-
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.370 · `high`

$$
e_{j = 0}^{m - 1 - 2i \pi jn/m} P(j/m)^{2}
$$

- **原始转写:** `mj=-01e-2iπjn/mP(j/m)2`
- **英文上下文:** both prime There are many types of L-functions beyond Dirichlet L- (see L-functions [III.47]). The type that has received provided m > n. A similar analysis can be used here
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.370 · `high`

$$
y^{2} = x^{3} + ax + b
$$

- **原始转写:** `y2= x3+ ax + b`
- **英文上下文:** an equation of the form y2= x3+ ax + b, where the
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.370 · `high`

$$
4a^{3} + 27b^{2}
$$

- **原始转写:** `4a3+ 27b2`
- **英文上下文:** discriminant 4a3+ 27b2is nonzero. The associated L-
- **转写说明:** clean mathematical typography

### F27. inequality · PDF p.370 · `high`

$$
e_{n \le N}^{2i \pi n k /m}
$$

- **原始转写:** `n⩽Ne2iπnk/m`
- **英文上下文:** discriminant 4a3+ 27b2is nonzero. The associated L- Sums like P(j/m) in the paragraph above or more simple sums like function L(E, s) is most easily described in terms of its
- **转写说明:** clean mathematical typography

### F28. inequality · PDF p.370 · `high`

$$
e_{n \le N}^{2i \pi n/m}
$$

- **原始转写:** `n⩽Ne2iπn/m`
- **英文上下文:** lations one does in analytic number theory. There are several techniques for investigating them. (1) It is easy to calculate the sum Here ap is an integer which, for primes p not dividing
- **转写说明:** clean mathematical typography

### F29. definition · PDF p.370 · `high`

$$
y^{2} \equiv x^{3}+ax +b
$$

- **原始转写:** `y2≡x3+ax +b`
- **英文上下文:** 4a3+27b2, is defined to be p minus the number of solunomials one can often reduce to this case; for example, by writing n1 -n2 = h we have (mod p). It can be shown that each |ap| is less than
- **转写说明:** clean mathematical typography

### F30. definition · PDF p.370 · `medium`

$$
(x, y) (\operatorname{mod} p)
$$

- **原始转写:** `(x, y) (mod p)`
- **英文上下文:** 4a3+27b2, is defined to be p minus the number of solunomials one can often reduce to this case; for example, by writing n1 -n2 = h we have (mod p). It can be shown that each |ap| is less than
- **转写说明:** fragment, residual prose, or long multi-line expression

### F31. equation-or-identity · PDF p.370 · `high`

$$
n_{1} -n_{2} = h
$$

- **原始转写:** `n1 -n2 = h`
- **英文上下文:** nomials one can often reduce to this case; for example, tions (x, y) (mod p) to the equation y2≡x3+ax +b when Re(s) >3 n⩽N
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.370 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|a_{p}|
```

- **原始转写:** `|ap|`
- **英文上下文:** (mod p). It can be shown that each |ap| is less than
- **转写说明:** clean mathematical typography

### F33. mathematical-expression · PDF p.370 · `high`

$$
\pi n^{2}/m
$$

- **原始转写:** `πn2/m`
- **英文上下文:** nomials one can often reduce to this case; for example, tions (x, y) (mod p) to the equation y2≡x3+ax +b when Re(s) >3 n⩽N
- **转写说明:** clean mathematical typography

### F34. inequality · PDF p.370 · `high`

$$
(s) >^{3}
$$

- **原始转写:** `(s) >3`
- **英文上下文:** \sum e2iπn2/m n⩽N
- **转写说明:** clean mathematical typography

### F35. inequality · PDF p.370 · `high`

$$
n\le N
$$

- **原始转写:** `n⩽N`
- **英文上下文:** e2iπn2/m when Re(s) >3 \sum these values of s. Can we now extend it to the whole of
- **转写说明:** clean mathematical typography

### F36. mathematical-expression · PDF p.370 · `medium`

$$
\pi (n\frac{2}{1}-n\frac{2}{2})/m
$$

- **原始转写:** `π(n21-n22)/m`
- **英文上下文:** \sum these values of s. Can we now extend it to the whole of = the complex plane, as we did for ζ(s)? This is a very
- **转写说明:** fragment, residual prose, or long multi-line expression

### F37. inequality · PDF p.370 · `high`

$$
e^{n 1,n 2 \le N 2i \pi h 2 /m}
$$

- **原始转写:** `n1,n2⩽eN2iπh2/m`
- **英文上下文:** = the complex plane, as we did for ζ(s)? This is a very e4iπhn2/m,
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.370 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,^{\pi hn 2 /m}
```

- **原始转写:** `πhn2/m,`
- **英文上下文:** deep problem—the answer is yes; in fact, it is the celee2iπh2/m = brated theorem of Andrew Wiles that implied fermat’s
- **转写说明:** clean mathematical typography

### F39. inequality · PDF p.370 · `high`

$$
|h|\le N
$$

- **原始转写:** `|h|⩽N`
- **英文上下文:** = brated theorem of Andrew Wiles that implied fermat’s max{0,-h}<n2 last theorem [V.10].
- **转写说明:** clean mathematical typography

### F40. inequality · PDF p.370 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le {\min0,-{hN,N}<n-^{2}h}
```

- **原始转写:** `⩽{min0,-{hN,N}<n-2h}`
- **英文上下文:** brated theorem of Andrew Wiles that implied fermat’s |h|⩽N Another interesting question is to understand the and the inner sum is now a geometric progression.
- **转写说明:** clean mathematical typography

### F41. probability · PDF p.370 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{p}/2\sqrt{}p
```

- **原始转写:** `ap/2√p`
- **英文上下文:** distribution of values of ap/2√p as we range over
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.370 · `medium`

$$
[-1, 1]
$$

- **原始转写:** `[-1, 1]`
- **英文上下文:** primes p. These all lie in the interval [-1, 1]. One might
- **转写说明:** fragment, residual prose, or long multi-line expression

### F43. equation-or-identity · PDF p.370 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{p} = \alpha _{p} +
```

- **原始转写:** `ap = αp +`
- **英文上下文:** algebraic numbers [IV.1] one can write ap = αp + ¯αp,
- **转写说明:** expression appears truncated

### F44. definition · PDF p.370 · `high`

$$
e_{a 1 a 2 \cdot \cdot \cdot a k \equiv b ( \operatorname{mod} p)}^{2i \pi (a 1 + a 2 +\cdot \cdot \cdot + a k )/p}
$$

- **原始转写:** `a1a2···ak≡b (mod p)e2iπ(a1+a2+···+ak)/p`
- **英文上下文:** lytic number theory. For example, the “Kloosterman algebraic numbers [IV.1] one can write ap = αp + ¯αp, sum” where |αp| = √p, and αp is called the Weil number. If
- **转写说明:** clean mathematical typography

### F45. definition · PDF p.370 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\alpha _{p}| = \sqrt{}p
```

- **原始转写:** `|αp| = √p`
- **英文上下文:** where |αp| = √p, and αp is called the Weil number. If
- **转写说明:** clean mathematical typography

### F46. equation-or-identity · PDF p.370 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(b, p) =
```

- **原始转写:** `(b, p) =`
- **英文上下文:** ai run over the integers mod p and (b, p) = 1, appears
- **转写说明:** expression appears truncated

### F47. definition · PDF p.370 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\alpha = \sqrt{}pe^{\pm i \theta p} , then a_{p} = 2\sqrt{}p \cos(\theta _{p})
```

- **原始转写:** `α = √pe±iθp, then ap = 2√p cos(θp)`
- **英文上下文:** where |αp| = √p, and αp is called the Weil number. If ai run over the integers mod p and (b, p) = 1, appears naturally in many questions; Deligne showed that it angle θp ∈[0, π]. We can then think of θp as belong-
- **转写说明:** clean mathematical typography

### F48. mathematical-expression · PDF p.370 · `high`

$$
\theta _{p} \in [0, \pi ]
$$

- **原始转写:** `θp ∈[0, π]`
- **英文上下文:** angle θp ∈[0, π]. We can then think of θp as belong-
- **转写说明:** clean mathematical typography

### F49. mathematical-expression · PDF p.370 · `high`

$$
kp^{(k - 1 )/ 2}
$$

- **原始转写:** `kp(k-1)/2`
- **英文上下文:** has absolute value less than or equal to kp(k-1)/2, an
- **转写说明:** clean mathematical typography

### F50. mathematical-expression · PDF p.370 · `high`

$$
p^{k - 1}
$$

- **原始转写:** `pk-1`
- **英文上下文:** has about pk-1summands, each of absolute value 1.
- **转写说明:** clean mathematical typography

### F51. equation-or-identity · PDF p.370 · `high`

$$
(s) =^{1}
$$

- **原始转写:** `(s) =1`
- **英文上下文:** satisfy a symmetry about the line Re(s) =1
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.369-370 · `high`

**中文导读：** 这是“The Circle Method”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, the prime number theorem for arithmetic progressions allows us to estimate p ⩽ n e 2i πpt when t is a rational ℓ/m with m P(t) = small.

### T2. 猜想 · PDF p.369-370 · `high`

**中文导读：** 这是“The Circle Method”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus to prove the Goldbach conjecture we need to show that the contribution to the integral from the other values of t (that is, from the minor arcs) is small.

### T3. 公式性陈述 · PDF p.369-370 · `medium`

**中文导读：** 这是“The Circle Method”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Also useful is the “discrete analogue” of the above: using the identity ⎧ ⎨ m - 1 ∑ if n ≡ 0 (mod m), e 2i πjn/m d t = ⎩ m otherwise j = 0 (which holds for any given integer m ⩾ 1), we have that m - 1 ∑ ∑ e 2i πj(p + q - n)/m r(n) = m p,q ⩽ n j = 0 both prime m - 1 ∑ e - 2i πjn/m P(j/m) 2 = j = 0 provided m > n.


## 数学概念清单

- **圆方法 — circle method** · PDF p.369
- **major arcs — major arcs** · PDF p.369
- **minor arcs — minor arcs** · PDF p.369
- **椭圆曲线 — elliptic curve** · PDF p.370
- **discriminant — discriminant** · PDF p.370
- **exponential — exponential** · PDF p.370
- **sums — sums** · PDF p.370

## 展开的原书交叉引用

### R1. Weil 猜想 (V.35)

- **对应英文:** The Weil Conjectures
- **图谱节点:** `result-weil`
- **出现次数:** 1
- **证据 PDF 页:** 370
> 原文在 PDF 第 370 页显式引用“Weil 猜想（V.35）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
