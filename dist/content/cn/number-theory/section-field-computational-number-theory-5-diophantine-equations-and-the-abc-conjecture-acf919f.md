---
id: section-field-computational-number-theory-5-diophantine-equations-and-the-abc-conjecture-acf919f
lang: cn
name: 丢番图方程与 ABC 猜想
name_other: Diophantine Equations and the ABC Conjecture
name_cn: 丢番图方程与 ABC 猜想
name_en: Diophantine Equations and the ABC Conjecture
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“丢番图方程与 ABC 猜想”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“丢番图方程与 ABC 猜想”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。
summary_en: Within “Computational Number Theory,” this section situates a major result or conjecture and its role in the surrounding
  theory for “Diophantine Equations and the ABC Conjecture.” It is indexed as part of Number Theory and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- infinitely 许多解
- 若干
- radi
- cal
- 数学的Annals
- 计算的数学
- 计算代数 Num中的Course
- ber 理论
- 素数：
- 计算视角
- London的Bulletin
- 数学 Society
- Rocky Mountain Journal
- 数学
- American 数学 Society的Notices
- American 数学 Society的Transactions
- Duke Mathemat
- ics Journal
- Illinois Journal
- 数学
- Diophantine的Algorithmic Resolution
- 方程
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.3 §5
book_page: 359
book_page_end: 363
pdf_page: 382
pdf_page_end: 386
author: Carl Pomerance
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 丢番图方程与 ABC 猜想
- Diophantine Equations and the ABC Conjecture
- IV.3 §5
- 计算数论
- Computational Number Theory
- infinitely 许多解
- 若干
- radi
- cal
- 数学的Annals
- 计算的数学
- 计算代数 Num中的Course
- ber 理论
- 素数：
- 计算视角
- London的Bulletin
- 数学 Society
- Rocky Mountain Journal
- 数学
- American 数学 Society的Notices
- American 数学 Society的Transactions
- Duke Mathemat
- ics Journal
- Illinois Journal
- Diophantine的Algorithmic Resolution
- 方程
source_synopsis_en: ''
outline: []
parent: field-computational-number-theory
parent_article: field-computational-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: conjecture
source_sha256: a6822d01c60962f1fa4384f90fd86c120cd93bcacfb64333337d5b4aced07628
source_character_count: 16510
content_path: cn/number-theory/section-field-computational-number-theory-5-diophantine-equations-and-the-abc-conjecture-acf919f.md
relations:
- target: field-computational-number-theory
  type: belongs_to
  label: 归属
  note: “丢番图方程与 ABC 猜想”是“计算数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-abc
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“丢番图方程与 ABC 猜想”显式引用“ABC 猜想（V.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 384
  count: 1
  evidence_en:
  - links to other work. the abc conjecture [V.1] of Oesterlé and Masser is deceptively simple. It involves positive integer
    solu-
- target: field-algebraic-numbers
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“丢番图方程与 ABC 猜想”显式引用“代数数论（IV.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 382
  count: 1
  evidence_en:
  - the centuries-long quest for a proof helped establish the field of algebraic number theory [IV.1]. And the proof itself
    established a long-sought and wonder-
- target: field-arithmetic-geometry
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“丢番图方程与 ABC 猜想”显式引用“算术几何（IV.5）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 384
  count: 1
  evidence_en:
  - be handled at all, this task can involve a delicate interplay between arithmetic geometry [IV.5], effective methods in
    transcendental number theory, and good
- target: result-fermat-last
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“丢番图方程与 ABC 猜想”显式引用“费马大定理（V.10）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 382
  count: 1
  evidence_en:
  - Let us move now from the Riemann hypothesis to fermat’s last theorem [V.10]. Until the last decade it too was one of the
    most famous unsolved problems
- target: concept-modular-forms
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“丢番图方程与 ABC 猜想”显式引用“模形式（III.59）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 382
  count: 1
  evidence_en:
  - the proof itself established a long-sought and wonderful connection between modular forms [III.59] and elliptic curves.
math_content_version: 0.5.0
source_catalog_id: section-field-computational-number-theory-5-diophantine-equations-and-the-abc-conjecture-acf919f
definition_count: 1
theory_statement_count: 26
formula_count: 52
concept_marker_count: 22
expanded_reference_count: 5
formula_confidence:
  high: 36
  medium: 6
  low: 10
---

# 丢番图方程与 ABC 猜想

> English: **Diophantine Equations and the ABC Conjecture**

## 概览

本节围绕“丢番图方程与 ABC 猜想”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.3 §5**
- 书中页码：**359**
- PDF 页码：**382**
- 作者：**Carl Pomerance**
- 所属文章：**计算数论** / Computational Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **计算数论**：“丢番图方程与 ABC 猜想”是“计算数论”之下的原文章节节点。
- **书内交叉引用** → **ABC 猜想**：原书在“丢番图方程与 ABC 猜想”中显式指向“ABC 猜想”（聚合 1 次）。
- **书内交叉引用** → **代数数论**：原书在“丢番图方程与 ABC 猜想”中显式指向“代数数论”（聚合 1 次）。
- **书内交叉引用** → **算术几何**：原书在“丢番图方程与 ABC 猜想”中显式指向“算术几何”（聚合 1 次）。
- **书内交叉引用** → **费马大定理**：原书在“丢番图方程与 ABC 猜想”中显式指向“费马大定理”（聚合 1 次）。
- **书内交叉引用** → **模形式**：原书在“丢番图方程与 ABC 猜想”中显式指向“模形式”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Diophantine Equations and the ABC Conjecture：完整数学理论卡

> English: **Diophantine Equations and the ABC Conjecture**

## 来源与覆盖

- **原书位置:** IV.3 §5
- **数学分支:** number-theory
- **定义陈述:** 1
- **理论陈述:** 26
- **公式:** 52
- **概念标记:** 22
- **显式引用:** 5

## 严谨定义与定义性陈述

### D1. 若干

- **英文术语:** some
- **证据位置:** PDF p.382-386; confidence `medium`

**中文结构化表述：** “若干”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To put some meaning into a + b = c, we define the radical of a nonzero integer n as the product of the primes that divide n, denoting this as rad (n).


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.383 · `high`

$$
a + b = c
$$

- **原始转写:** `a + b = c`
- **英文上下文:** Sn for n ⩾4. We ask how likely it is to have a + b = c
- **转写说明:** clean mathematical typography

### F2. inequality · PDF p.383 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a + b with 0_{0 <a<m/} < a < b < m_{2}a_{- 3 / 4} (m - anda)_{-} a, b_{3 / 4} \in R is propor-
```

- **原始转写:** `a + b with 00<a<m/ < a < b < m2a-3/4(m - anda)- a, b3/4 ∈R is propor-`
- **英文上下文:** where a, b, and c all come from R. The probability that a number m may be represented tional to less than m the probability that a and m-a both lie in
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.383 · `high`

$$
a^{- 3 / 4} (m-a)^{- 3 / 4}
$$

- **原始转写:** `a-3/4(m-a)-3/4`
- **英文上下文:** R is a-3/4(m-a)-3/4. Actually, there is a minor caveat
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.383 · `high`

$$
a = m -a
$$

- **原始转写:** `a = m -a`
- **英文上下文:** when m is even, since then a = m -a when a =1
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.383 · `high`

$$
x^{n} +y^{n} = z^{n}
$$

- **原始转写:** `xn+yn= zn`
- **英文上下文:** xn+yn= znwith d the greatest common divisor of x,
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.383 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
m)_{2}^{- 3 / 4}
```

- **原始转写:** `2m)-3/4`
- **英文上下文:** when m is even, since then a = m -a when a =1 2m: to cover this, we add the single term (1 above sum. Replacing each m -a in the sum with1
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. equation-or-identity · PDF p.383 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(z/d)_{n}. (x/d)^{n} + (y/d)^{n} =
```

- **原始转写:** `(z/d)n. (x/d)n+ (y/d)n=`
- **英文上下文:** the Fermat case of equal exponents, since a solution to xn+yn= znwith d the greatest common divisor of x, Concerning Fermat’s last theorem, one might ask how far it had actually been verified before the final
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.383 · `high`

$$
m^{- 1 / 2}
$$

- **原始转写:** `m-1/2`
- **英文上下文:** out to be proportional to m-1/2. That is, the chance
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.383 · `high`

$$
m^{- 1 / 2} m^{- 3 / 4} = m^{- 5 / 4}
$$

- **原始转写:** `m-1/2m-3/4= m-5/4`
- **英文上下文:** m-1/2m-3/4= m-5/4. So now we can count how many
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.383 · `high`

$$
m_{m}^{- 5 / 4}
$$

- **原始转写:** `mm-5/4`
- **英文上下文:** mm-5/4. But this sum is convergent, so we expect
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.383 · `high`

$$
/u + 1/v + 1/w <
$$

- **原始转写:** `/u + 1/v + 1/w <`
- **英文上下文:** w with 1/u + 1/v + 1/w < 1. This conjecture has
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.383 · `high`

$$
x^{u} + y^{v} = z^{w},
$$

- **原始转写:** `xu+ yv= zw,`
- **英文上下文:** Thus, this argument suggests that there are at most finitely many positive integer solutions to where the exponents u, v, w are at least 4. Since Fermat’s last theorem is the special case when u = v = w,
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.383 · `high`

$$
u = v = w,
$$

- **原始转写:** `u = v = w,`
- **英文上下文:** mat’s last theorem is the special case when u = v = w,
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.383 · `high`

$$
x^{7} + y^{3} = z^{2}
$$

- **原始转写:** `x7+ y3= z2`
- **英文上下文:** 9, we have a solution to x7+ y3= z2, where x = 1,
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.383 · `high`

$$
x = 1,
$$

- **原始转写:** `x = 1,`
- **英文上下文:** 9, we have a solution to x7+ y3= z2, where x = 1,
- **转写说明:** clean mathematical typography

### F16. equation-or-identity · PDF p.383 · `high`

$$
+^{4}34^{4} = 17^{5}
$$

- **原始转写:** `4+344= 175`
- **英文上下文:** note that 174+344= 175. This is the case a = 1, b = 2,
- **转写说明:** clean mathematical typography

### F17. equation-or-identity · PDF p.383 · `high`

$$
a = 1, b = 2,
$$

- **原始转写:** `a = 1, b = 2,`
- **英文上下文:** note that 174+344= 175. This is the case a = 1, b = 2,
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.383 · `high`

$$
(ac)^{u} + (bc)^{u} = c^{u + 1}.
$$

- **原始转写:** `(ac)u+ (bc)u= cu+1.`
- **英文上下文:** note that 174+344= 175. This is the case a = 1, b = 2, u = 4 of a more general identity: if a, b are positive inte- Another way to get infinitely many examples is to build on the possible existence of just one example. If x, y,
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.383 · `high`

$$
c = a^{u} + b^{u}
$$

- **原始转写:** `c = au+ bu`
- **英文上下文:** note that 174+344= 175. This is the case a = 1, b = 2, u = 4 of a more general identity: if a, b are positive inte- Another way to get infinitely many examples is to build on the possible existence of just one example. If x, y,
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.383 · `high`

$$
1312\frac{n}{5}_{2}+++ 2 7 7\frac{3}{2}_{3}=== 3 3 2\frac{2}{4}_{9},,,
$$

- **原始转写:** `1312n52+++ 2 7 7323=== 3 3 2249,,,`
- **英文上下文:** 1, they should all together be considered as just one example.) Here are the known solutions to (2):
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.384 · `high`

$$
2^{7} + 17^{3} = 71^{2},
$$

- **原始转写:** `27+ 173= 712,`
- **英文上下文:** IV.3. Computational Number Theory zw/uand y ⩽zw/v, so that 35+ 114= 1222,
- **转写说明:** clean mathematical typography

### F22. inequality · PDF p.384 · `high`

$$
z^{w/u} \text{and} y \le z^{w/v}
$$

- **原始转写:** `zw/uand y ⩽zw/v`
- **英文上下文:** Computational Number Theory 27+ 173= 712, 35+ 114= 1222, 338+ 1 549 0342= 15 6133,
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.384 · `high`

$$
9262141433_{3}\frac{8}{3}+1743++ 15 312 283\frac{7}{8} 1 549 034 2 213 459++3 76 271 96 222^{5}+ 11\frac{2}{2}\frac{4}{2}\frac{3}{3}====== 122 15 613 65 113 21 063 928 30 042 907^{7},_{7}^{2},,^{3}, \frac{2}{2},.
$$

- **原始转写:** `9262141433383+1743++ 15 312 28378 1 549 034 2 213 459++3 76 271 96 2225+ 11224233====== 122 15 613 65 113 21 063 928 30 042 9077,27,,3,22,.`
- **英文上下文:** 27+ 173= 712, zw/uand y ⩽zw/v, so that eralizations can be used to prove so many things that I have joked that it is beginning to resemble a false state-
- **转写说明:** clean mathematical typography

### F24. inequality · PDF p.384 · `high`

$$
(x^{u}y^{v} z^{w} ) \le xyz \le (z^{w} )^{41 / 42}.
$$

- **原始转写:** `(xuyvzw) ⩽xyz ⩽(zw)41/42.`
- **英文上下文:** Suppose we have a coprime solution to (2). Then x ⩽ lying structure. But how do we know that there is no rad(abc) > c1-1/√ log c.
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.384 · `high`

$$
\varepsilon = 1/
$$

- **原始转写:** `ε = 1/`
- **英文上下文:** Thus, the ABC conjecture with ε = 1/42 implies that
- **转写说明:** clean mathematical typography

### F26. inequality · PDF p.384 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(abc) > c_{1 - 1 /} \sqrt{}
```

- **原始转写:** `(abc) > c1-1/√`
- **英文上下文:** lying structure. But how do we know that there is no rad(xuyvzw) ⩽xyz ⩽(zw)41/42. log c. (3)
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.384 · `medium`

$$
{2, 3, 7}, {2, 3, 8}, {2, 3, 9}, \text{and} {2, 4, 5}
$$

- **原始转写:** `{2, 3, 7}, {2, 3, 8}, {2, 3, 9}, and {2, 4, 5}`
- **英文上下文:** methods in transcendental number theory, and good hard computing. In particular, the exponent triple sets One might like to know how the numerical evihave all their solutions in the above table. See Poonen
- **转写说明:** fragment, residual prose, or long multi-line expression

### F28. mathematical-expression · PDF p.384 · `medium`

$$
{2, 3, 7}
$$

- **原始转写:** `{2, 3, 7}`
- **英文上下文:** et al. (2007) for the treatment of the case {2, 3, 7} and
- **转写说明:** fragment, residual prose, or long multi-line expression

### F29. inequality · PDF p.384 · `medium`

$$
(c/r)/
$$

- **原始转写:** `(c/r)/`
- **英文上下文:** dence stacks up against (3). This inequality asserts et al. (2007) for the treatment of the case {2, 3, 7} and links to other work. let T(a, b, c) denote the test statistic log(c/r)/
- **转写说明:** fragment, residual prose, or long multi-line expression

### F30. inequality · PDF p.384 · `high`

$$
(abc) = r
$$

- **原始转写:** `(abc) = r`
- **英文上下文:** dence stacks up against (3). This inequality asserts et al. (2007) for the treatment of the case {2, 3, 7} and links to other work. let T(a, b, c) denote the test statistic log(c/r)/
- **转写说明:** clean mathematical typography

### F31. inequality · PDF p.384 · `high`

$$
T(a, b, c) \ge
$$

- **原始转写:** `T(a, b, c) ⩾`
- **英文上下文:** there are quite a few examples with T(a, b, c) ⩾1, the
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.384 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a = 7^{2} \cdot 41^{2} \cdot 311^{3} =
```

- **原始转写:** `a = 72· 412· 3113=`
- **英文上下文:** champion so far being that divide n, denoting this as rad(n). So, for example, rad(10) = 10, rad(72) = 6, and rad(65 536) = 2. b = 1116· 132· 79 = 613 474 843 408 551 921 511
- **转写说明:** expression appears truncated

### F33. equation-or-identity · PDF p.384 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(10) =
```

- **原始转写:** `(10) =`
- **英文上下文:** ple, rad(10) = 10, rad(72) = 6, and rad(65 536) = 2.
- **转写说明:** expression appears truncated

### F34. equation-or-identity · PDF p.384 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(72) =
```

- **原始转写:** `(72) =`
- **英文上下文:** ple, rad(10) = 10, rad(72) = 6, and rad(65 536) = 2.
- **转写说明:** expression appears truncated

### F35. equation-or-identity · PDF p.384 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
) = 2.
```

- **原始转写:** `) = 2.`
- **英文上下文:** ple, rad(10) = 10, rad(72) = 6, and rad(65 536) = 2.
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. equation-or-identity · PDF p.384 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
b = 11^{16} \cdot 13^{2} \cdot 79 =
```

- **原始转写:** `b = 1116· 132· 79 =`
- **英文上下文:** b = 1116· 132· 79 = 613 474 843 408 551 921 511
- **转写说明:** expression appears truncated

### F37. equation-or-identity · PDF p.384 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
c = 2 \cdot 3^{3} \cdot 5^{23} \cdot 953 =
```

- **原始转写:** `c = 2 · 33· 523· 953 =`
- **英文上下文:** c = 2 · 33· 523· 953 = 613 474 845 886 230 468 750
- **转写说明:** expression appears truncated

### F38. equation-or-identity · PDF p.384 · `high`

$$
r = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 \cdot 41 \cdot 79 \cdot 311 \cdot 953
$$

- **原始转写:** `r = 2 · 3 · 5 · 7 · 11 · 13 · 41 · 79 · 311 · 953`
- **英文上下文:** c = 2 · 33· 523· 953 = 613 474 845 886 230 468 750 numbers. Basically, the ABC conjecture asserts that if a + b = c, then the radical of abc cannot be too small. More specifically we have the following.
- **转写说明:** clean mathematical typography

### F39. equation-or-identity · PDF p.384 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 28 828 335 646 110,
```

- **原始转写:** `= 28 828 335 646 110,`
- **英文上下文:** \int log c. T(a, b, c) =log(c/r)
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.384 · `high`

$$
T(a, b, c) =\log(c/r)
$$

- **原始转写:** `T(a, b, c) =log(c/r)`
- **英文上下文:** log c. = 28 828 335 646 110, \int = 2.43886....
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.384 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= 2.43886 . . . .
```

- **原始转写:** `= 2.43886....`
- **英文上下文:** T(a, b, c) =log(c/r) \int log c
- **转写说明:** clean mathematical typography

### F42. inequality · PDF p.384 · `medium`

$$
b, c with a + b = c \text{and} rad(abc) < c^{1 - \varepsilon}.
$$

- **原始转写:** `b, c with a + b = c and rad(abc) < c1-ε.`
- **英文上下文:** The ABC conjecture. For each ε > 0 there are at most finitely many relatively prime positive integer triples a, Is it always true that T(a, b, c) < 2.5? Note that the ABC conjecture immediately solves the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F43. inequality · PDF p.384 · `high`

$$
T(a, b, c) < 2.
$$

- **原始转写:** `T(a, b, c) < 2.`
- **英文上下文:** Is it always true that T(a, b, c) < 2.5?
- **转写说明:** clean mathematical typography

### F44. inequality · PDF p.384 · `high`

$$
/u + 1/v + 1/w \le 41/42.
$$

- **原始转写:** `/u + 1/v + 1/w ⩽41/42.`
- **英文上下文:** found that we must have 1/u + 1/v + 1/w ⩽41/42.
- **转写说明:** clean mathematical typography

### F45. equation-or-identity · PDF p.385 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a + b + c + d =
```

- **原始转写:** `a + b + c + d =`
- **英文上下文:** with a + b + c + d = 0. The condition that the terms be
- **转写说明:** expression appears truncated

### F46. inequality · PDF p.385 · `high`

$$
(abcd)^{1 + \varepsilon} < \max{|a|, |b|, |c|, |d|}
$$

- **原始转写:** `(abcd)1+ε< max{|a|, |b|, |c|, |d|}`
- **英文上下文:** our heuristics seem to suggest that for each ε > 0, we have for at most finitely many cases. But consider the polynomial identity
- **转写说明:** clean mathematical typography

### F47. equation-or-identity · PDF p.385 · `high`

$$
(x + 1)^{5} = (x -1)^{5} + 10(x^{2} + 1)^{2} -8
$$

- **原始转写:** `(x + 1)5= (x -1)5+ 10(x2+ 1)2-8`
- **英文上下文:** for at most finitely many cases. But consider the polynomial identity (suggested to me by Granville). If we take x as a multiple of 10, the four terms involved in the identity are
- **转写说明:** clean mathematical typography

### F48. equation-or-identity · PDF p.385 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x = 11^{k} -
```

- **原始转写:** `x = 11k-`
- **英文上下文:** have a common factor of 2. Let x = 11k-1, which is
- **转写说明:** expression appears truncated

### F49. inequality · PDF p.385 · `high`

$$
110(11^{k} -2)((11^{k} -1)^{2} + 1) < 110 \cdot 11^{3 k}.
$$

- **原始转写:** `110(11k-2)((11k-1)2+ 1) < 110 · 113k.`
- **英文上下文:** and the radical of the product of the four terms is at most The heuristics are saying that this cannot be, yet here it is right before our eyes!
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.385 · `high`

$$
F(x, y) \text{and} Ax^{p} + By^{q} = Cz^{r}.
$$

- **原始转写:** `F(x, y) and Axp+ Byq= Czr.`
- **英文上下文:** Computational Perspective, 2nd edn. New York: Springer. Darmon, H., and A. Granville. 1995. On the equations zm= Mathematical Society 27:513-43. Erd˝os, P., and S. Ulam. 1971. Some probabilistic remarks
- **转写说明:** clean mathematical typography

### F51. mathematical-expression · PDF p.385 · `medium`

$$
X(7)
$$

- **原始转写:** `X(7)`
- **英文上下文:** Poonen, B., E. Schaefer, and M. Stoll. 2007. Twists of X(7)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F52. equation-or-identity · PDF p.385 · `high`

$$
x^{2} + y^{3} = z^{7}.
$$

- **原始转写:** `x2+ y3= z7.`
- **英文上下文:** and primitive solutions to x2+ y3= z7. Duke Mathemat-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Diophantine Equations and the ABC Conjecture Let us move now from the Riemann hypothesis to fermat’s last theorem [V.10].

### T2. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This conjecture had remained unproved for three and a half centuries until Andrew Wiles published a proof in 1995.

### T3. 定理 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But do you know why Fermat’s last theorem is true?

### T4. 定理 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since Fermat’s last theorem is the special case when u = v = w, we would have at most finitely many counterexamples to that as well.

### T5. 公式性陈述 · PDF p.382-386 · `medium`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is the case a = 1, b = 2, u = 4 of a more general identity: if a, b are positive integers, and c = a u + b u, we have (ac) u + (bc) u = c u + 1.

### T6. 定理 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Concerning Fermat’s last theorem, one might ask how far it had actually been verified before the final proof by Wiles.

### T7. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (1993) also verify in the same range a related conjecture of Vandiver dealing with cyclotomic fields, but this conjecture may in fact be false in general.

### T8. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This conjecture has come to be known as the Fermat-Catalan conjecture, since it contains within it essentially Fermat’s last the- (2) orem and also the Catalan conjecture (recently proved by Mih˘ailescu) that 8 and 9 are the only consecutive powers.

### T9. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (2007) for the treatment of the case {2, 3, 7} and links to other work. the abc conjecture [V.1] of Oesterlé and Masser is deceptively simple.

### T10. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Basically, the ABC conjecture asserts that if a + b = c, then the radical of abc cannot be too small.

### T11. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Note that the ABC conjecture immediately solves the Fermat-Catalan problem.

### T12. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Thus, the ABC conjecture with ε = 1 / 42 implies that there are at most finitely many solutions.

### T13. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The ABC conjecture has many other marvelous consequences; for a delightful survey, see Granville and Tucker (2002).

### T14. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, the ABC conjecture and its generalizations can be used to prove so many things that I have joked that it is beginning to resemble a false statement, since a false statement implies everything.

### T15. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But probably the ABC conjecture is true.

### T16. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> These ideas, which lead to a more explicit version of the ABC conjecture, are worked through in the thesis of van Frankenhuijsen and by Stewart and Tenenbaum.

### T17. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So, that if rad (abc) = r, then log (c/r)/ ∫ log c. let T(a, b, c) denote the test statistic log (c/r)/ There is a Web site maintained by Nitaj that contains a wealth of information about the ABC conjecture (www. math.unicaen.fr/˜nitaj/abc.html).

### T18. 定理 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> One can get carried away with heuristics, forgetting that one is not actually proving a theorem, but making a guess.

### T19. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Consider the case of an “ abcd conjecture.” Here we consider integers a, b, c, and d with a + b + c + d = 0.

### T20. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The first condition seems more in the spirit of the three-term conjecture, but may be a tad too strong in that it disallows using any even numbers.

### T21. 公式性陈述 · PDF p.382-386 · `medium`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But consider the polynomial identity (x + 1) 5 = (x - 1) 5 + 10 (x 2 + 1) 2 - 8 (suggested to me by Granville).

### T22. 公式性陈述 · PDF p.382-386 · `medium`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If we take x as a multiple of 10, the four terms involved in the identity are pairwise relatively prime except for the last two, which have a common factor of 2.

### T23. 公式性陈述 · PDF p.382-386 · `medium`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> What is happening is that the polynomial identity is supplying an underlying structure.

### T24. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For the four-term abcd conjecture, Granville conjectures that for each ε > 0, all counterexamples to (4) come from at most finitely many polynomial families.

### T25. 猜想 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Other examples include the twin prime conjecture (there are infinitely many primes p such that p + 2 is prime), Goldbach’s conjecture (every even number larger than 2 is the sum of two primes), and countless other conjectures in number theory.

### T26. 定理 · PDF p.382-386 · `high`

**中文导读：** 这是“Diophantine Equations and the ABC Conjecture”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Some probabilistic remarks on Fermat’s last theorem.


## 数学概念清单

- **infinitely 许多解 — infinitely many solutions** · PDF p.383
- **若干 — some** · PDF p.383
- **radi — radi-** · PDF p.384
- **cal — cal** · PDF p.384
- **数学的Annals — Annals of Mathematics** · PDF p.385
- **计算的数学 — Mathematics of Computation** · PDF p.385
- **计算代数 Num中的Course — A Course in Computational Algebraic Num-** · PDF p.385
- **ber 理论 — ber Theory** · PDF p.385
- **素数： — Prime Numbers: A** · PDF p.385
- **计算视角 — Computational Perspective** · PDF p.385
- **London的Bulletin — Bulletin of the London** · PDF p.385
- **数学 Society — Mathematical Society** · PDF p.385
- **Rocky Mountain Journal — Rocky Mountain Journal of** · PDF p.385
- **数学 — Mathematics** · PDF p.385
- **American 数学 Society的Notices — Notices of the American Mathematical Society** · PDF p.385
- **American 数学 Society的Transactions — Transactions of the American Mathematical Society** · PDF p.385
- **Duke Mathemat — Duke Mathemat-** · PDF p.385
- **ics Journal — ics Journal** · PDF p.385
- **Illinois Journal — Illinois Journal** · PDF p.385
- **数学 — of Mathematics** · PDF p.385
- **Diophantine的Algorithmic Resolution — The Algorithmic Resolution of Diophantine** · PDF p.385
- **方程 — Equations** · PDF p.385

## 展开的原书交叉引用

### R1. 模形式 (III.59)

- **对应英文:** Modular Forms
- **图谱节点:** `concept-modular-forms`
- **出现次数:** 1
- **证据 PDF 页:** 382
> 原文在 PDF 第 382 页显式引用“模形式（III.59）”。

### R2. 代数数论 (IV.1)

- **对应英文:** Algebraic Numbers
- **图谱节点:** `field-algebraic-numbers`
- **出现次数:** 1
- **证据 PDF 页:** 382
> 原文在 PDF 第 382 页显式引用“代数数论（IV.1）”。

### R3. 算术几何 (IV.5)

- **对应英文:** Arithmetic Geometry
- **图谱节点:** `field-arithmetic-geometry`
- **出现次数:** 1
- **证据 PDF 页:** 384
> 原文在 PDF 第 384 页显式引用“算术几何（IV.5）”。

### R4. ABC 猜想 (V.1)

- **对应英文:** The ABC Conjecture
- **图谱节点:** `result-abc`
- **出现次数:** 1
- **证据 PDF 页:** 384
> 原文在 PDF 第 384 页显式引用“ABC 猜想（V.1）”。

### R5. 费马大定理 (V.10)

- **对应英文:** Fermat’s Last Theorem
- **图谱节点:** `result-fermat-last`
- **出现次数:** 1
- **证据 PDF 页:** 382
> 原文在 PDF 第 382 页显式引用“费马大定理（V.10）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
