---
id: result-additive-number-theory
lang: cn
name: 加法数论中的问题与结果
name_other: Problems and Results in Additive Number Theory
name_cn: 加法数论中的问题与结果
name_en: Problems and Results in Additive Number Theory
kind: problem
kind_label: 问题
branch: number-theory
branch_name: 数论
summary: 研究整数集合在加法下的表示、和集、等差结构与密度。
summary_cn: 研究整数集合在加法下的表示、和集、等差结构与密度。
summary_en: This result entry situates Problems and Results in Additive Number Theory in its mathematical setting. It records
  whether the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects:
- exponential sums
- produce
- exist
- count
- estimate
- 是
- 能够
- 若干
- direct
- inverse
- Freiman’s 定理
- two-dimensional
- 二
- only
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
section: V.27
book_page: 715
book_page_end: 718
pdf_page: 738
pdf_page_end: 741
author: null
status: 研究领域
status_cn: 研究领域
status_en: Research area
level: 3
value: 5.5
color: '#facc15'
keywords:
- 加法数论中的问题与结果
- Problems and Results in Additive Number Theory
- V.27
- 数论
- Number Theory
- exponential sums
- produce
- exist
- count
- estimate
- 是
- 能够
- 若干
- direct
- inverse
- Freiman’s 定理
- two-dimensional
- 二
- only
source_synopsis_en: This result entry situates Problems and Results in Additive Number Theory in its mathematical setting.
  It records whether the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields
  it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: f83b6e331235171b779c9c25aa5a184bbb9b2186fd510c0bbec29e84ea398ea4
source_character_count: null
content_path: cn/number-theory/result-additive-number-theory.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: 加法数论中的问题与结果主要属于数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-enumerative-combinatorics
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: field-extremal-combinatorics
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-generating-functions
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-modular-arithmetic
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: field-analytic-number-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“加法数论中的问题与结果”显式引用“解析数论（IV.2）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 738
  - 740
  count: 2
  evidence_en:
  - the second is the twin prime conjecture (discussed in some detail in analytic number theory [IV.2]), and the third is
    a special case of Waring’s problem , which
  - 'the surface of the subject: other related results and techniques are discussed in [IV.2] (see in particular sections
    7, 9, and 11).'
- target: section-field-analytic-number-theory-2-bounds-for-the-number-of-primes-d60b67e
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“加法数论中的问题与结果”显式引用“Bounds for the Number of Primes（IV.2 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 739
  count: 1
  evidence_en:
  - there were infinitely many. (For a proof that there are, see [IV.2 §2].) But, one might ask, what alternative could there
    possibly be to actually finding three odd primes
- target: concept-exp-log
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“加法数论中的问题与结果”显式引用“指数函数与对数函数（III.25）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 739
  count: 1
  evidence_en:
  - Theorems and Problems function [III.25] to reformulate our counting problem as a problem about estimating a certain integral.
- target: section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“加法数论中的问题与结果”显式引用“Primes in Arithmetic Progressions（IV.2 §4）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 740
  count: 1
  evidence_en:
  - it is known that roughly half of all primes are 1 (mod 3) and half are 2 (mod 3) (see [IV.2 §4]), which tells us that
    this sum is roughly ( | P | / 2 )(e(p/ 3 ) + e( 2 p/ 3 )) , where
math_content_version: 0.5.0
source_catalog_id: result-additive-number-theory
definition_count: 3
theory_statement_count: 12
formula_count: 47
concept_marker_count: 14
expanded_reference_count: 4
formula_confidence:
  high: 35
  medium: 5
  low: 7
---

# 加法数论中的问题与结果

> English: **Problems and Results in Additive Number Theory**

## 概览

研究整数集合在加法下的表示、和集、等差结构与密度。

## 知识地图坐标

- 类型：**问题**
- 分支：**数论**
- 原书位置：**V.27**
- 书中页码：**715**
- PDF 页码：**738**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 直接联系

- **归属** → **数论**：加法数论中的问题与结果主要属于数论。
- **定理/问题涉及** → **枚举与代数组合**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **极值与概率组合**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **生成函数**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **模算术**：该定理、猜想或问题直接涉及这一对象或分支。
- **书内交叉引用** → **解析数论**：原书在“加法数论中的问题与结果”中显式指向“解析数论”（聚合 2 次）。
- **书内交叉引用** → **素数个数的界**：原书在“加法数论中的问题与结果”中显式指向“素数个数的界”（聚合 1 次）。
- **书内交叉引用** → **指数函数与对数函数**：原书在“加法数论中的问题与结果”中显式指向“指数函数与对数函数”（聚合 1 次）。
- **书内交叉引用** → **算术级数中的素数**：原书在“加法数论中的问题与结果”中显式指向“算术级数中的素数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 加法数论中的问题与结果：完整数学理论卡

> English: **Problems and Results in Additive Number Theory**

## 来源与覆盖

- **原书位置:** V.27
- **数学分支:** number-theory
- **定义陈述:** 3
- **理论陈述:** 12
- **公式:** 47
- **概念标记:** 14
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. 若干

- **英文术语:** some
- **证据位置:** PDF p.738-741; confidence `high`

**中文结构化表述：** 原文将该对象命名为“若干”；严格条件见英文陈述。

**原文严谨表述：**

> These three questions are all famous unsolved problems in number theory: the first is called the Goldbach conjecture, the second is the twin prime conjecture (discussed in some detail in analytic number theory [IV.2]), and the third is a special case of Waring’s problem, which we shall discuss later.

### D2. estimate

- **英文术语:** estimate
- **证据位置:** PDF p.738-741; confidence `medium`

**中文结构化表述：** “estimate”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> What vation to help us estimate the sum we need to do is express the sum over P as a combination of sums over arithmetic progressions, and this is a very natural thing to do, since P consists of all those integers up to n that do not lie in certain arithmetic progressions (such as 14, 21, 28, 35, 42,...).

### D3. 是

- **英文术语:** is
- **证据位置:** PDF p.738-741; confidence `medium`

**中文结构化表述：** “是”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Suppose, for instance, that A consists of all numbers of up to seven digits such that the third, fourth, and fifth digits from the end are 0: that is, numbers such as 35 000 26 or 99 000 90.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.739 · `high`

$$
e(x+y) = e(x)e(y)
$$

- **原始转写:** `e(x+y) = e(x)e(y)`
- **英文上下文:** As is customary in this area, let us write e(x) instead of e2πix. The two basic properties that we shall use of 0e(nx) dx = 1 if n = 0, and 0 if n is any other integer. Let us also adopt the convention that if we write
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.739 · `medium`

$$
e(x)
$$

- **原始转写:** `e(x)`
- **英文上下文:** As is customary in this area, let us write e(x) instead of e2πix. The two basic properties that we shall use of 0e(nx) dx = 1 if n = 0, and 0 if n is any other integer. Let us also adopt the convention that if we write
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. definition · PDF p.739 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
,_{p \le n}
```

- **原始转写:** `p⩽n,`
- **英文上下文:** 0e(nx) dx = 1 if n = 0, and 0 if n is any other integer. Let us also adopt the convention that if we write then we are summing over all odd primes less than or equal to n. Now define a function F(x) by the formula
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.739 · `high`

$$
F(x)F(x) = = e(3x) + e(5x) + e(7x) + e(11x) + \cdot \cdot \cdot + e(qx),
$$

- **原始转写:** `F(x)F(x) = = e(3x) + e(5x) + e(7x) + e(11x) + · · · + e(qx),`
- **英文上下文:** then we are summing over all odd primes less than or equal to n. Now define a function F(x) by the formula where q is the largest prime less than or equal to n. This is a sum of exponentials—hence the phrase
- **转写说明:** clean mathematical typography

### F5. definition · PDF p.739 · `high`

$$
e(px)_{p \le N}
$$

- **原始转写:** `p⩽Ne(px)`
- **英文上下文:** then we are summing over all odd primes less than or equal to n. Now define a function F(x) by the formula where q is the largest prime less than or equal to n. This is a sum of exponentials—hence the phrase
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.739 · `high`

$$
F(x)^{3} = (e(3x) + e(5x) + e(7x) + \cdot \cdot \cdot + e(qx))^{3}.
$$

- **原始转写:** `F(x)3= (e(3x) + e(5x) + e(7x) + · · · + e(qx))3.`
- **英文上下文:** “exponential sums.” Next, we consider the cube of this function: When we multiply out the right-hand side, we obtain the sum of all terms of the form e(p1x)e(p2x)e(p3x),
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.739 · `high`

$$
e(p_{1}x)e(p_{2}x)e(p_{3}x),
$$

- **原始转写:** `e(p1x)e(p2x)e(p3x),`
- **英文上下文:** F(x)3= (e(3x) + e(5x) + e(7x) + · · · + e(qx))3. When we multiply out the right-hand side, we obtain where p1, p2, and p3 are primes between 3 and q. 0F(x)3e(-nx) dx.
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.739 · `high`

$$
F(x)_{0}^{3}e(-nx) dx.
$$

- **原始转写:** `0F(x)3e(-nx) dx.`
- **英文上下文:** the sum of all terms of the form e(p1x)e(p2x)e(p3x), where p1, p2, and p3 are primes between 3 and q. The integral we shall look at is From our discussion in the previous paragraph, we
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.739 · `high`

$$
e(p_{0 1}x)e(p_{2}x)e(p_{3}x)e(-nx) dx
$$

- **原始转写:** `0e(p1x)e(p2x)e(p3x)e(-nx) dx`
- **英文上下文:** know that this will be the sum of all integrals of the form basic property of e(x) tells us that this last integral 0e((p1 + p2 + p3 -n)x) dx, and the sec-
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.739 · `high`

$$
+^{10 100}
$$

- **原始转写:** `10100+`
- **英文上下文:** n to be astronomically large, 1010100+ 1, say, and then
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.739 · `high`

$$
e((p_{0 1} + p_{2} + p_{3} -n)x) dx
$$

- **原始转写:** `0e((p1 + p2 + p3 -n)x) dx`
- **英文上下文:** 0e(p1x)e(p2x)e(p3x)e(-nx) dx. Now the first basic property of e(x) tells us that this last integral is equal to ond one then tells us that it is 1 if p1 + p2 + p3 =
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.739 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p_{1} + p_{2} + p_{3} =
```

- **原始转写:** `p1 + p2 + p3 =`
- **英文上下文:** ond one then tells us that it is 1 if p1 + p2 + p3 =
- **转写说明:** expression appears truncated

### F13. mathematical-expression · PDF p.739 · `high`

$$
F(x)_{0}^{3}e(-nx) dx
$$

- **原始转写:** `0F(x)3e(-nx) dx`
- **英文上下文:** equal to n, we get a contribution of 1 for each triple that adds up to n and 0 for all other triples. In other words, the integral the number of ways of writing n as a sum of three
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.739 · `medium`

$$
F(x)
$$

- **原始转写:** `F(x)`
- **英文上下文:** odd primes. This “reduces” our problem to that of estimating the integral looks rather difficult to analyze. Is it really feasible
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. mathematical-expression · PDF p.739 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p_{1} + p_{2} +
```

- **原始转写:** `p1 + p2 +`
- **英文上下文:** of triples p1, p2, p3 of odd primes such that p1 + p2 +
- **转写说明:** expression appears truncated

### F16. equation-or-identity · PDF p.739 · `high`

$$
p_{3} = n
$$

- **原始转写:** `p3 = n`
- **英文上下文:** p3 = n. If the estimate we manage to obtain is rather
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.739 · `high`

$$
e(ax)_{a \in A}
$$

- **原始转写:** `a∈Ae(ax)`
- **英文上下文:** a∈Ae(ax)? Yes there are: arithmetic pro-
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.739 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{s, s + d, s + 2d, . . . ,
```

- **原始转写:** `{s, s + d, s + 2d,...,`
- **英文上下文:** of the form a∈Ae(ax)? Yes there are: arithmetic pros + (m -1)d}: that is, the arithmetic progression of length m and common difference d that starts at s.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. mathematical-expression · PDF p.739 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
s + (m -1)d}
```

- **原始转写:** `s + (m -1)d}`
- **英文上下文:** s + (m -1)d}: that is, the arithmetic progression of
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.740 · `high`

$$
(|P|/2)(e(p/3) + e(2p/3))
$$

- **原始转写:** `(|P|/2)(e(p/3) + e(2p/3))`
- **英文上下文:** V.27. Problems and Results in Additive Number Theory a∈Ae(ax) is |P| denotes the size of the set P.
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.740 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
e(sx)^{a \in}==^{A} e(sx) e(sx)( +e(ax) e((s + is +1 e(dx)e(sx) + d)x) e(dx) + \cdot \cdot \cdot + + e(dx) + \cdot \cdot \cdot + e((s_{2}+ \cdot \cdot \cdot + + e((m (m - - e(dx)11)d)x)) dx)e(sx)_{m - 1}).
```

- **原始转写:** `e(sx)a∈==A e(sx) e(sx)(+e(ax) e((s + is +1 e(dx)e(sx) + d)x) e(dx) + · · · + + e(dx) + · · · + e((s2+ · · · + + e((m (m - - e(dx)11)d)x)) dx)e(sx)m-1).`
- **英文上下文:** Problems and Results in Additive Number Theory this sum is roughly (|P|/2)(e(p/3) + e(2p/3)), where such as G(x) = estimate these by reducing them to sums of geomet-
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.740 · `high`

$$
e(t_{t = 0}^{k}x)
$$

- **原始转写:** `t=0e(tkx)`
- **英文上下文:** t=0e(tkx). Again, one can sometimes
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.740 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
G(x) =
```

- **原始转写:** `G(x) =`
- **英文上下文:** finds oneself wanting to know about exponential sums = e(sx)(1 + e(dx) + e(dx)2+ · · · + e(dx)m-1). estimate these by reducing them to sums of geomet- This last expression is the sum of a geometric progres-
- **转写说明:** expression appears truncated

### F24. mathematical-expression · PDF p.740 · `high`

$$
|G(x)|^{2}
$$

- **原始转写:** `|G(x)|2`
- **英文上下文:** |G(x)|2, which a moment’s calculation shows is equal
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.740 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
e((t_{t = 0 u = 0}^{2} -u^{2})x). Now t^{2} -u^{2} = (t + u)(t -
```

- **原始转写:** `t=0u=0e((t2 -u2)x). Now t2 -u2 = (t + u)(t -`
- **英文上下文:** t=0e(tkx). Again, one can sometimes m (v,w)∈Ve(vwx),
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. equation-or-identity · PDF p.740 · `high`

$$
e(ax) =e(sx) -1 -e((se(dx) + dm)x)
$$

- **原始转写:** `e(ax) =e(sx) -1 -e((se(dx) + dm)x)`
- **英文上下文:** |G(x)|2, which a moment’s calculation shows is equal m w = t -u. This gives us the sum a∈A
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.740 · `high`

$$
v = t + u
$$

- **原始转写:** `v = t + u`
- **英文上下文:** u), so we can change variables, setting v = t + u and
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.740 · `high`

$$
w = t -u
$$

- **原始转写:** `w = t -u`
- **英文上下文:** w = t -u. This gives us the sum
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.740 · `high`

$$
e(vwx)_{(v,w) \in V},
$$

- **原始转写:** `(v,w)∈Ve(vwx),`
- **英文上下文:** u=0e((t2 -u2)x). Now t2 -u2 = (t + u)(t - t=0
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.740 · `high`

$$
a\in A
$$

- **原始转写:** `a∈A`
- **英文上下文:** 1 -e(dx) w = t -u. This gives us the sum where V is the set of all (v, w) such that (v + w)/2 Such expressions are useful because they can often
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.740 · `high`

$$
(v + w)/2
$$

- **原始转写:** `(v + w)/2`
- **英文上下文:** where V is the set of all (v, w) such that (v + w)/2
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.740 · `medium`

$$
(v -w)/
$$

- **原始转写:** `(v -w)/`
- **英文上下文:** and (v -w)/2 (which equal t and u, respectively) are
- **转写说明:** fragment, residual prose, or long multi-line expression

### F33. mathematical-expression · PDF p.740 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|1 -e(dx)|
```

- **原始转写:** `|1 -e(dx)|`
- **英文上下文:** |1 -e(dx)| is at least as big as some constant c. We
- **转写说明:** fragment, residual prose, or long multi-line expression

### F34. inequality · PDF p.740 · `high`

$$
|e(sx) -e((s + dm)x)| \le
$$

- **原始转写:** `|e(sx) -e((s + dm)x)| ⩽`
- **英文上下文:** |1 -e(dx)| is at least as big as some constant c. We values of w is an arithmetic progression, so we have decomposed |G(x)|2into a sum of sums of geometric lus of the right-hand side is at most 2/c. If c is not too
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.740 · `high`

$$
e(px)_{p \in P}
$$

- **原始转写:** `p∈Pe(px)`
- **英文上下文:** For certain values of x, we can use this simple obserthe surface of the subject: other related results and vation to help us estimate the sum techniques are discussed in [IV.2] (see in particular
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.740 · `high`

$$
e(tx)_{t = 1}
$$

- **原始转写:** `t=1e(tx)`
- **英文上下文:** well. These concern the following broad question: if you n begin by taking the sum are given information about a sumset or a difference
- **转写说明:** clean mathematical typography

### F37. inequality · PDF p.740 · `high`

$$
e(_{t \le n/ 2}2tx)
$$

- **原始转写:** `t⩽n/2e(2tx)`
- **英文上下文:** t⩽n/2e(2tx). We also need to subtract the
- **转写说明:** clean mathematical typography

### F38. inequality · PDF p.740 · `high`

$$
e(_{1 <t \le n/ 3}3tx)
$$

- **原始转写:** `1<t⩽n/3e(3tx)`
- **英文上下文:** additive number theory, called Freiman’s theorem. This contribution is It is not hard to prove that if A is any set of integers we have subtracted the contribution from multiples of
- **转写说明:** clean mathematical typography

### F39. inequality · PDF p.740 · `high`

$$
e(_{t \le n/ 6}6tx).
$$

- **原始转写:** `t⩽n/6e(6tx).`
- **英文上下文:** we have subtracted the contribution from multiples of of size n, then the size of A+A must be between 2n-1 6 twice, so we correct for that by adding and n(n+1)/2. (The first happens if A is an arithmetic
- **转写说明:** clean mathematical typography

### F40. mathematical-expression · PDF p.740 · `high`

$$
n(n+1)/
$$

- **原始转写:** `n(n+1)/`
- **英文上下文:** and n(n+1)/2. (The first happens if A is an arithmetic
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.740 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
100n -
```

- **原始转写:** `100n -`
- **英文上下文:** 100n -1. So if A is two percent of an arithmetic pro-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F42. inequality · PDF p.740 · `high`

$$
e(p/_{p \le n}3)
$$

- **原始转写:** `p⩽ne(p/3)`
- **英文上下文:** p⩽ne(p/3)? Here we use more direct methods:
- **转写说明:** clean mathematical typography

### F43. equation-or-identity · PDF p.741 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\times 100 =
```

- **原始转写:** `× 100 =`
- **英文上下文:** or 99 000 90. There are 100 × 100 = 10 000 of these. If
- **转写说明:** expression appears truncated

### F44. mathematical-expression · PDF p.741 · `high`

$$
s + ad_{1} + bd_{2}
$$

- **原始转写:** `s + ad1 + bd2`
- **英文上下文:** s + ad1 + bd2, specifying that a should be between 0
- **转写说明:** clean mathematical typography

### F45. mathematical-expression · PDF p.741 · `high`

$$
m_{2} -1.
$$

- **原始转写:** `m2 -1.`
- **英文上下文:** and m1 -1 and b should be between 0 and m2 -1.
- **转写说明:** clean mathematical typography

### F46. equation-or-identity · PDF p.741 · `high`

$$
s = 0,
$$

- **原始转写:** `s = 0,`
- **英文上下文:** Our set A is a two-dimensional progression with s = 0,
- **转写说明:** clean mathematical typography

### F47. definition · PDF p.741 · `high`

$$
d_{1} = 1, d_{2} = 100 000, \text{and} m_{1} = m_{2} = 100.
$$

- **原始转写:** `d1 = 1, d2 = 100 000, and m1 = m2 = 100.`
- **英文上下文:** and m1 -1 and b should be between 0 and m2 -1. Our set A is a two-dimensional progression with s = 0, In a similar way one can define higher-dimensional progressions. It is not hard to show that if P is an r-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.738-741 · `high`

**中文导读：** 这是“加法数论中的问题与结果”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> These three questions are all famous unsolved problems in number theory: the first is called the Goldbach conjecture, the second is the twin prime conjecture (discussed in some detail in analytic number theory [IV.2]), and the third is a special case of Waring’s problem, which we shall discuss later.

### T2. 猜想 · PDF p.738-741 · `high`

**中文导读：** 这是“加法数论中的问题与结果”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Then Goldbach’s conjecture is the statement that P + P is the set {6, 8, 10, 12,...}, and the special case of Waring’s problem asks whether every sufficiently large integer belongs to C + C + C + C.

### T3. 猜想 · PDF p.738-741 · `high`

**中文导读：** 这是“加法数论中的问题与结果”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The twin prime conjecture is slightly more complicated: it states not just that 2 belongs to the set P - P but that it does so “infinitely many times.” (In a similar way, if A is the set in the previous paragraph, then A - A contains the number 4 three times.) These problems are notoriously difficult.

### T4. 定理 · PDF p.738-741 · `high`

**中文导读：** 这是“加法数论中的问题与结果”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, Vinogradov’s three-primes theorem is the statement that every sufficiently large odd integer is the sum of three odd primes.

### T5. 定理 · PDF p.738-741 · `high`

**中文导读：** 这是“加法数论中的问题与结果”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Let us illustrate it by looking at the beginning of the proof of the Vinogradov three-primes theorem.

### T6. 公式性陈述 · PDF p.738-741 · `medium`

**中文导读：** 这是“加法数论中的问题与结果”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Now define a function F(x) by the formula p ⩽ N e(px).

### T7. 公式性陈述 · PDF p.738-741 · `medium`

**中文导读：** 这是“加法数论中的问题与结果”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Using the standard formula and the basic properties of e(x), we deduce that ∑ e(ax) = e(sx) - e((s + dm)x).

### T8. 理论陈述 · PDF p.738-741 · `medium`

**中文导读：** 这是“加法数论中的问题与结果”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If c is not too small, then this shows that there is a huge amount of a ∈ A e(ax) : we added together cancellation in the sum m numbers of modulus 1 and obtained a number of modulus no bigger than 2 /c.

### T9. 定理 · PDF p.738-741 · `high`

**中文导读：** 这是“加法数论中的问题与结果”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We end by describing one of the highlights of this kind of additive number theory, called Freiman’s theorem.

### T10. 定理 · PDF p.738-741 · `high`

**中文导读：** 这是“加法数论中的问题与结果”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Freiman’s theorem is the remarkable statement that these are the only sets with small sumsets.

### T11. 定理 · PDF p.738-741 · `high`

**中文导读：** 这是“加法数论中的问题与结果”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Exponential sums are vital for the proof of this theorem as well.

### T12. 定理 · PDF p.738-741 · `high`

**中文导读：** 这是“加法数论中的问题与结果”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Freiman’s theorem has had many applications, and is likely to have many more.


## 数学概念清单

- **exponential sums — exponential sums** · PDF p.739
- **produce — produce** · PDF p.739
- **exist — exist** · PDF p.739
- **count — count** · PDF p.739
- **estimate — estimate** · PDF p.739
- **是 — is** · PDF p.739
- **能够 — can** · PDF p.739
- **若干 — some** · PDF p.739
- **direct — direct** · PDF p.740
- **inverse — inverse** · PDF p.740
- **Freiman’s 定理 — Freiman’s theorem** · PDF p.740
- **two-dimensional — two-dimensional** · PDF p.741
- **二 — two** · PDF p.741
- **only — only** · PDF p.741

## 展开的原书交叉引用

### R1. 解析数论 (IV.2)

- **对应英文:** Analytic Number Theory
- **图谱节点:** `field-analytic-number-theory`
- **出现次数:** 2
- **证据 PDF 页:** 738, 740
> 原文在 PDF 第 738 页显式引用“解析数论（IV.2）”。
> 原文在 PDF 第 740 页显式引用“解析数论（IV.2）”。

### R2. 指数函数与对数函数 (III.25)

- **对应英文:** The Exponential and Logarithmic Functions
- **图谱节点:** `concept-exp-log`
- **出现次数:** 1
- **证据 PDF 页:** 739
> 原文在 PDF 第 739 页显式引用“指数函数与对数函数（III.25）”。

### R3. Bounds for the Number of Primes (IV.2 §2)

- **对应英文:** Bounds for the Number of Primes
- **图谱节点:** `section-field-analytic-number-theory-2-bounds-for-the-number-of-primes-d60b67e`
- **出现次数:** 1
- **证据 PDF 页:** 739
> 原文在 PDF 第 739 页显式引用“Bounds for the Number of Primes（IV.2 §2）”。

### R4. Primes in Arithmetic Progressions (IV.2 §4)

- **对应英文:** Primes in Arithmetic Progressions
- **图谱节点:** `section-field-analytic-number-theory-4-primes-in-arithmetic-progressions-7c0f611`
- **出现次数:** 1
- **证据 PDF 页:** 740
> 原文在 PDF 第 740 页显式引用“Primes in Arithmetic Progressions（IV.2 §4）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
