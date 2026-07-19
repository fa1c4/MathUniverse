---
id: section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee
lang: cn
name: 解析数论中的“分析”
name_other: The “Analysis” in Analytic Number Theory
name_cn: 解析数论中的“分析”
name_en: The “Analysis” in Analytic Number Theory
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“解析数论中的“分析””展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“解析数论中的“分析””展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。
summary_en: Within “Analytic Number Theory,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “The “Analysis” in Analytic Number Theory.” It is indexed as part of Number Theory and connected to the
  source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 复
- 黎曼 ζ 函数
- 解析 continuation
- step 函数
- path integral
- 临界 strip
- Cauchy’s residue 定理
- 显式公式
- functional 方程
- 素数定理
- 'on'
- if与only if
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.2 §3
book_page: 336
book_page_end: 338
pdf_page: 359
pdf_page_end: 361
author: Andrew Granville
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 解析数论中的“分析”
- The “Analysis” in Analytic Number Theory
- IV.2 §3
- 解析数论
- Analytic Number Theory
- 复
- 黎曼 ζ 函数
- 解析 continuation
- step 函数
- path integral
- 临界 strip
- Cauchy’s residue 定理
- 显式公式
- functional 方程
- 素数定理
- 'on'
- if与only if
source_synopsis_en: ''
outline: []
parent: field-analytic-number-theory
parent_article: field-analytic-number-theory
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 60205636926769bb59e8c20a50e3de4576c7b997c60925f715ea2bdff69e409b
source_character_count: 12242
content_path: cn/number-theory/section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee.md
relations:
- target: field-analytic-number-theory
  type: belongs_to
  label: 归属
  note: “解析数论中的“分析””是“解析数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-computational-number-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“解析数论中的“分析””显式引用“计算数论（IV.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 360
  count: 1
  evidence_en:
  - zeros of ζ(s) is a remarkable achievement. (See computational number theory [IV.3] for a discussion of how zeros of ζ(s)
    can be calculated.)
- target: concept-gamma-function
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“解析数论中的“分析””显式引用“伽马函数（III.31）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 360
  count: 1
  evidence_en:
  - 2 s)ζ(s) . Here Γ (s) is the famous gamma function [III.31], which equals the factorial function at positive integers
    (that is, Γ (n) = (n - 1 ) !),
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“解析数论中的“分析””显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 359
  count: 1
  evidence_en:
  - the great advantages of allowing complex values of s is that the resulting function is holomorphic [I.3 §5.6], and we
    can use a process of analytic continuation to
math_content_version: 0.5.0
source_catalog_id: section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee
definition_count: 4
theory_statement_count: 14
formula_count: 56
concept_marker_count: 12
expanded_reference_count: 3
formula_confidence:
  low: 13
  high: 38
  medium: 5
---

# 解析数论中的“分析”

> English: **The “Analysis” in Analytic Number Theory**

## 概览

本节围绕“解析数论中的“分析””展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“解析数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.2 §3**
- 书中页码：**336**
- PDF 页码：**359**
- 作者：**Andrew Granville**
- 所属文章：**解析数论** / Analytic Number Theory

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **解析数论**：“解析数论中的“分析””是“解析数论”之下的原文章节节点。
- **书内交叉引用** → **计算数论**：原书在“解析数论中的“分析””中显式指向“计算数论”（聚合 1 次）。
- **书内交叉引用** → **伽马函数**：原书在“解析数论中的“分析””中显式指向“伽马函数”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“解析数论中的“分析””中显式指向“全纯函数”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# The “Analysis” in Analytic Number Theory：完整数学理论卡

> English: **The “Analysis” in Analytic Number Theory**

## 来源与覆盖

- **原书位置:** IV.2 §3
- **数学分支:** number-theory
- **定义陈述:** 4
- **理论陈述:** 14
- **公式:** 56
- **概念标记:** 12
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. if与only if

- **英文术语:** if and only if
- **证据位置:** PDF p.359-361; confidence `medium`

**中文结构化表述：** if与only if 的充要条件为：the Riemann hypothesis is true。

**原文严谨表述：**

> In fact these estimates hold if and only if the Riemann hypothesis is true.

### D2. on

- **英文术语:** on
- **证据位置:** PDF p.359-361; confidence `medium`

**中文结构化表述：** “on”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Having the “log x ” in there means that these oscillations happen slowly (which is why we hardly notice them in the table above), but they do happen, and indeed the quantity in (10) does eventually get negative.

### D3. 素数定理

- **英文术语:** prime number theorem
- **证据位置:** PDF p.359-361; confidence `medium`

**中文结构化表述：** 素数定理 的充要条件为：there are no zeros of ζ(s) on the line Re (s) = 1, and so one might argue that it is inevitable that complex analysis must be involved in such a proof。

**原文严谨表述：**

> However, (7) tells us that the prime number theorem is true if and only if there are no zeros of ζ(s) on the line Re (s) = 1, and so one might argue that it is inevitable that complex analysis must be involved in such a proof.

### D4. 复

- **英文术语:** complex
- **证据位置:** PDF p.359-361; confidence `medium`

**中文结构化表述：** “复”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Here, the word “elementary” does not mean “easy” but merely that the proof does not use advanced tools such as complex analysis— in fact, their argument is a complicated one.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.359 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\zeta (s) =
```

- **原始转写:** `ζ(s) =`
- **英文上下文:** for which ζ(s) = 0. Riemann’s deep work gave birth to
- **转写说明:** expression appears truncated

### F2. equation-or-identity · PDF p.359 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
-\zeta \zeta (s)^{′}(s)=
```

- **原始转写:** `-ζζ(s)′(s)=`
- **英文上下文:** \sum ps-1= p prime
- **转写说明:** expression appears truncated

### F3. equation-or-identity · PDF p.359 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p^{s} -1=
```

- **原始转写:** `ps-1=`
- **英文上下文:** pms. ζ(s)= p prime
- **转写说明:** expression appears truncated

### F4. inequality · PDF p.359 · `high`

$$
m\ge 1
$$

- **原始转写:** `m⩾1`
- **英文上下文:** p prime We need some way to distinguish between primes p ⩽ x and primes p > x; that is, we want to count those
- **转写说明:** clean mathematical typography

### F5. inequality · PDF p.359 · `high`

$$
x/p \ge
$$

- **原始转写:** `x/p ⩾`
- **英文上下文:** primes p for which x/p ⩾1, but not those with x/p <
- **转写说明:** clean mathematical typography

### F6. inequality · PDF p.359 · `high`

$$
x/p <
$$

- **原始转写:** `x/p <`
- **英文上下文:** primes p for which x/p ⩾1, but not those with x/p <
- **转写说明:** clean mathematical typography

### F7. inequality · PDF p.359 · `high`

$$
c > 0,
$$

- **原始转写:** `c > 0,`
- **英文上下文:** by an integral, as follows. For any c > 0,
- **转写说明:** clean mathematical typography

### F8. inequality · PDF p.359 · `high`

$$
s ds = < y < 1,
$$

- **原始转写:** `sds = < y < 1,`
- **英文上下文:** ⎧ ⎪⎪⎪⎨ if y = 1, ⎪⎪⎪⎩
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.359 · `high`

$$
y = 1,
$$

- **原始转写:** `y = 1,`
- **英文上下文:** ys sds = ⎪⎪⎪⎩ 2πi
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.359 · `high`

$$
s:Re(s)=c
$$

- **原始转写:** `s:Re(s)=c`
- **英文上下文:** ⎪⎪⎪⎩ 2πi if y > 1. The integral is a path integral along a vertical line in the
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.359 · `high`

$$
y > 1.
$$

- **原始转写:** `y > 1.`
- **英文上下文:** 2πi s:Re(s)=c The integral is a path integral along a vertical line in the complex plane: the line consisting of all points c + it
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.359 · `high`

$$
y = x/p^{m},
$$

- **原始转写:** `y = x/pm,`
- **英文上下文:** with t ∈R. We apply Perron’s formula with y = x/pm,
- **转写说明:** clean mathematical typography

### F13. inequality · PDF p.359 · `high`

$$
\zeta (s) =_{n \ge 1}
$$

- **原始转写:** `ζ(s) =n⩾1`
- **英文上下文:** \sum ns. It can be shown quite easily that this sum converges whenever the real part of s is greater than 1, as we
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.359 · `high`

$$
p^{m} > x
$$

- **原始转写:** `pm> x`
- **英文上下文:** pm< x, but not when pm> x. To avoid the “1
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.359 · `high`

$$
p^{m} < x
$$

- **原始转写:** `pm< x`
- **英文上下文:** pm< x, but not when pm> x. To avoid the “1
- **转写说明:** clean mathematical typography

### F16. inequality · PDF p.359 · `high`

$$
p primep_{m} \le, mx\ge 1
$$

- **原始转写:** `p primepm⩽, mx⩾1`
- **英文上下文:** \sum log p x s ds
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.359 · `high`

$$
\zeta ^{p \text{prime}, m \ge 1 \\text{prime} }(s)
$$

- **原始转写:** `p prime, m⩾1ζ′(s)`
- **英文上下文:** s s:Re(s)=c = -1 sds.
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.359 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= - 1
```

- **原始转写:** `= -1`
- **英文上下文:** xs ζ′(s) sds. (6)
- **转写说明:** clean mathematical typography

### F19. inequality · PDF p.359 · `high`

$$
z_{n \ge 0}^{n}
$$

- **原始转写:** `n⩾0zn`
- **英文上下文:** n⩾0zn, which converges if and
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.359 · `high`

$$
\zeta (s)_{s :Re (s) = c}
$$

- **原始转写:** `s:Re(s)=cζ(s)`
- **英文上下文:** (6) 2πi We can justify swapping the order of the sum and the integral if c is taken large enough, since every-
- **转写说明:** clean mathematical typography

### F21. inequality · PDF p.359 · `high`

$$
|z| <
$$

- **原始转写:** `|z| <`
- **英文上下文:** only if |z| < 1. However, when it does converge, it
- **转写说明:** clean mathematical typography

### F22. definition · PDF p.359 · `medium`

$$
/(1 -z)
$$

- **原始转写:** `/(1 -z)`
- **英文上下文:** equals 1/(1 -z), and this formula defines a holomor-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. definition · PDF p.359 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
z = 1.)
```

- **原始转写:** `z = 1.)`
- **英文上下文:** phic function that is defined everywhere except z = 1.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. mathematical-expression · PDF p.360 · `medium`

$$
-2, -4,...
$$

- **原始转写:** `-2, -4,...`
- **英文上下文:** Re(s) < 0 lie at the negative even integers -2, -4,...
- **转写说明:** fragment, residual prose, or long multi-line expression

### F25. inequality · PDF p.360 · `high`

$$
(s) <
$$

- **原始转写:** `(s) <`
- **英文上下文:** Re(s) < 0 lie at the negative even integers -2, -4,...
- **转写说明:** clean mathematical typography

### F26. inequality · PDF p.360 · `high`

$$
(s) \le
$$

- **原始转写:** `(s) ⩽`
- **英文上下文:** all s such that 0 ⩽Re(s) ⩽1. Here Riemann made yet
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.360 · `high`

$$
(s) =^{1}
$$

- **原始转写:** `(s) =1`
- **英文上下文:** The Riemann hypothesis. If 0 ⩽Re(s) ⩽1 and ζ(s) = this weighted counting function for the primes is a natural function to consider. Another explanation is that It is known that there are infinitely many zeros on the
- **转写说明:** clean mathematical typography

### F28. probability · PDF p.360 · `high`

$$
(\zeta ^{\\text{prime}}(s)/\zeta (s))(x^{s}/s)
$$

- **原始转写:** `(ζ′(s)/ζ(s))(xs/s)`
- **英文上下文:** shown to hold for at least 40% of all zeros, and it fits uate the integral in (6) in terms of the “residues” of nicely with many different heuristic assertions about the distribution of primes and other sequences. Yet, for
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.360 · `high`

$$
f^{\\text{prime}}(s)/f(s)
$$

- **原始转写:** `f′(s)/f(s)`
- **英文上下文:** of f′(s)/f(s) are the zeros and poles of f. Each pole of
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.360 · `high`

$$
\rho -\zeta ^{\\text{prime}}(0)
$$

- **原始转写:** `ρ-ζ′(0)`
- **英文上下文:** \sum xρ ζ(0). (7)
- **转写说明:** clean mathematical typography

### F31. mathematical-expression · PDF p.360 · `medium`

$$
\zeta (0).
$$

- **原始转写:** `ζ(0).`
- **英文上下文:** xρ ρ-ζ′(0) (7) log p = x -
- **转写说明:** fragment, residual prose, or long multi-line expression

### F32. inequality · PDF p.360 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p_{p prime , m \ge 1} = x -
```

- **原始转写:** `p prime, m⩾1 p = x -`
- **英文上下文:** ζ(0). (7) ρ:ζ(ρ)=0 weil [VI.93] got hold of Riemann’s unpublished notes
- **转写说明:** expression appears truncated

### F33. equation-or-identity · PDF p.360 · `high`

$$
\rho :\zeta (\rho )=0
$$

- **原始转写:** `ρ:ζ(ρ)=0`
- **英文上下文:** pure thought alone. However, in the 1920s Siegel and p prime, m⩾1 weil [VI.93] got hold of Riemann’s unpublished notes pm⩽x
- **转写说明:** clean mathematical typography

### F34. inequality · PDF p.360 · `high`

$$
p^{m} \le x
$$

- **原始转写:** `pm⩽x`
- **英文上下文:** ρ:ζ(ρ)=0 weil [VI.93] got hold of Riemann’s unpublished notes and from these it is evident that Riemann had been Here the zeros of ζ(s) are counted with multiplicity:
- **转写说明:** clean mathematical typography

### F35. inequality · PDF p.360 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\le
```

- **原始转写:** `⩽`
- **英文上下文:** 2. 2, crowding closer and closer together as xρ
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F36. mathematical-expression · PDF p.360 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|Imx^{1}(\rho )^{/ 2}|.
```

- **原始转写:** `|Imx1(ρ)/2|.`
- **英文上下文:** xρ ρ \sum
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.360 · `high`

$$
\xi (s) = \xi (1 -s)
$$

- **原始转写:** `ξ(s) = ξ(1 -s)`
- **英文上下文:** satisfies the functional equation Inserting this into (7) one can deduce that for all s. (8)
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.360 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x \log^{2}x).
```

- **原始转写:** `x log2x).`
- **英文上下文:** \sum √ log p = x + O((9)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. inequality · PDF p.360 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p_{p \le x} = x + O(
```

- **原始转写:** `p⩽x p = x + O(`
- **英文上下文:** √ x log2x).
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F40. equation-or-identity · PDF p.360 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\xi (s) =
```

- **原始转写:** `ξ(s) =`
- **英文上下文:** He determined that this can be done by taking ξ(s) =
- **转写说明:** expression appears truncated

### F41. mathematical-expression · PDF p.360 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
s(s_{2} -1)\pi ^{- s/ 2} Γ ( 1
```

- **原始转写:** `2s(s -1)π-s/2Γ (1`
- **英文上下文:** (8) He determined that this can be done by taking ξ(s) = 2s)ζ(s). Here Γ (s) is the famous gamma function [III.31], which equals the factorial
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F42. mathematical-expression · PDF p.360 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
s)\zeta (s)_{2}. Here Γ (s)
```

- **原始转写:** `2s)ζ(s). Here Γ (s)`
- **英文上下文:** He determined that this can be done by taking ξ(s) = 2s(s -1)π-s/2Γ (1 gamma function [III.31], which equals the factorial This, in turn, can be “translated” into (5). In fact these
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F43. equation-or-identity · PDF p.360 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Γ (n) = (n -1)!),
```

- **原始转写:** `Γ (n) = (n -1)!),`
- **英文上下文:** function at positive integers (that is, Γ (n) = (n -1)!),
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F44. inequality · PDF p.360 · `high`

$$
(s) >
$$

- **原始转写:** `(s) >`
- **英文上下文:** zeros of ζ(s) with Re(s) > 1. Then, with the help of
- **转写说明:** clean mathematical typography

### F45. inequality · PDF p.361 · `high`

$$
N \ge 100,
$$

- **原始转写:** `N ⩾100,`
- **英文上下文:** that, for every N ⩾100,
- **转写说明:** clean mathematical typography

### F46. mathematical-expression · PDF p.361 · `high`

$$
N(\log N)^{2}.
$$

- **原始转写:** `N(log N)2.`
- **英文上下文:** that, for every N ⩾100, √ |log(lcm[1, 2,..., N]) -N| ⩽ To focus on the overcount in Gauss’s guesstimate for
- **转写说明:** clean mathematical typography

### F47. inequality · PDF p.361 · `high`

$$
|\log(lcm[1, 2,..., N]) -N| \le
$$

- **原始转写:** `|log(lcm[1, 2,..., N]) -N| ⩽`
- **英文上下文:** √ N(log N)2. To focus on the overcount in Gauss’s guesstimate for the number of primes up to x, we use the following
- **转写说明:** clean mathematical typography

### F48. inequality · PDF p.361 · `high`

$$
{\text{primes} \le x} ∼
$$

- **原始转写:** `{primes ⩽x} ∼`
- **英文上下文:** x dt log t, the so-called prime number theorem, we can take the
- **转写说明:** clean mathematical typography

### F49. inequality · PDF p.361 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(_{2}1/ \log t)\sqrt{} dx/t - \log#{ xprimes \le x}
```

- **原始转写:** `2(1/ log t)√ dx/t - log#{xprimes ⩽x}`
- **英文上下文:** only if, the Riemann hypothesis is true: x \sum sin(γ log x)
- **转写说明:** clean mathematical typography

### F50. equation-or-identity · PDF p.361 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(s) =
```

- **原始转写:** `(s) =`
- **英文上下文:** the line Re(s) = 1 do not contribute much to the for-
- **转写说明:** expression appears truncated

### F51. mathematical-expression · PDF p.361 · `medium`

$$
(\gamma \log x)
$$

- **原始转写:** `(γ log x)`
- **英文上下文:** √x/ log x \sum. (10)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F52. mathematical-expression · PDF p.361 · `high`

$$
\approx 1 + 2
$$

- **原始转写:** `≈1 + 2`
- **英文上下文:**. (10) The right-hand side here is the overcount in Gauss’s prediction for the number of primes up to x, divided
- **转写说明:** clean mathematical typography

### F53. inequality · PDF p.361 · `high`

$$
+_{2}i \gamma >\gamma 0
$$

- **原始转写:** `2+i γ>γ0`
- **英文上下文:**. (10) The right-hand side here is the overcount in Gauss’s prediction for the number of primes up to x, divided
- **转写说明:** clean mathematical typography

### F54. mathematical-expression · PDF p.361 · `medium`

$$
\zeta (s)
$$

- **原始转写:** `ζ(s)`
- **英文上下文:**. (10) The right-hand side here is the overcount in Gauss’s prediction for the number of primes up to x, divided
- **转写说明:** fragment, residual prose, or long multi-line expression

### F55. mathematical-expression · PDF p.361 · `high`

$$
(_{2}1/ \log t) dt
$$

- **原始转写:** `2(1/ log t) dt`
- **英文上下文:** x value of x for which there are more than primes up to x), though our best guess is that the first time this happens is for
- **转写说明:** clean mathematical typography

### F56. mathematical-expression · PDF p.361 · `high`

$$
x \approx 1.398 \times 10^{316}.
$$

- **原始转写:** `x ≈1.398 × 10316.`
- **英文上下文:** primes up to x), though our best guess is that the first time this happens is for How does one arrive at such a guess given that the table of primes extends only up to 1022? One begins by using
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.359-361 · `medium`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> These analytic techniques were born in an 1859 memoir of riemann [VI.49], in which he looked at the function that appears in the formula (1) of Euler, but with one crucial difference: now he considered complex values of s.

### T2. 公式性陈述 · PDF p.359-361 · `medium`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, when it does converge, it equals 1 /(1 - z), and this formula defines a holomorphic function that is defined everywhere except z = 1.) Riemann proved the remarkable fact that confirming IV.

### T3. 猜想 · PDF p.359-361 · `high`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics Gauss’s conjecture for the number of primes up to x is equivalent to gaining a good understanding of the zeros of the function ζ(s), that is, of the values of s for which ζ(s) = 0.

### T4. 公式性陈述 · PDF p.359-361 · `medium`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Riemann’s starting point was Euler’s formula (1).

### T5. 公式性陈述 · PDF p.359-361 · `medium`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is (5) not hard to prove that this formula is valid when s is complex, as long as its real part is greater than 1, so we have - 1 1 - 1 ζ(s) =. p s p prime If we take the logarithm of both sides and then differentiate, we obtain the equation ∑ ∑ ∑ - ζ ′ (s) log p log p p ms. ζ(s) = p s - 1 = p prime p prime m ⩾ 1 We need some way to distinguish between primes p ⩽ x and primes p > x; that is, we want to count those primes p for which x/p ⩾ 1, but not those with x/p < 1.

### T6. 公式性陈述 · PDF p.359-361 · `medium`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Perron’s formula, one of the big tools of analytic number theory. describes this step function by an integral, as follows.

### T7. 公式性陈述 · PDF p.359-361 · `medium`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> We apply Perron’s formula with y = x/p m, so that we count the term corresponding to p m when p m < x, but not when p m > x.

### T8. 定理 · PDF p.359-361 · `high`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If you know some complex analysis, then you will know that Cauchy’s residue theorem allows one to evaluate the integral in (6) in terms of the “residues” of the integrand (ζ ′ (s)/ζ(s))(x s /s), that is, the poles of this function.

### T9. 公式性陈述 · PDF p.359-361 · `medium`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Using these facts we can obtain the explicit formula ∑ ∑ x ρ ρ - ζ ′ (0) ζ(0).

### T10. 公式性陈述 · PDF p.359-361 · `medium`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is astonishing that there can be such a formula, an exact expression for the number of primes up to x in terms of the zeros of a complicated function: you can see why Riemann’s work stretched people’s imagination and had such an impact.

### T11. 猜想 · PDF p.359-361 · `high`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Riemann’s memoir gives no hint as to how he came up with such an extraordinary conjecture, and for a long time afterwards it was held up as an example of the great heights to which humankind could ascend by pure thought alone.

### T12. 定理 · PDF p.359-361 · `high`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> To prove unconditionally that x d t # {primes ⩽ x} ∼ log t, the so-called prime number theorem, we can take the same approach as above but, since we are not asking for such a strong approximation to the number of primes up to x, we need to show only that the zeros near to the line Re (s) = 1 do not contribute much to the for-.

### T13. 定理 · PDF p.359-361 · `high`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, (7) tells us that the prime number theorem is true if and only if there are no zeros of ζ(s) on the line Re (s) = 1, and so one might argue that it is inevitable that complex analysis must be involved in such a proof.

### T14. 定理 · PDF p.359-361 · `high`

**中文导读：** 这是“The “Analysis” in Analytic Number Theory”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In 1949 Selberg and Erd˝os surprised the mathematical world by giving an elementary proof of the prime number theorem.


## 数学概念清单

- **复 — complex** · PDF p.359
- **黎曼 ζ 函数 — Riemann zeta function** · PDF p.359
- **解析 continuation — analytic continuation** · PDF p.359
- **step 函数 — step function** · PDF p.359
- **path integral — path integral** · PDF p.359
- **临界 strip — critical strip** · PDF p.360
- **Cauchy’s residue 定理 — Cauchy’s residue theorem** · PDF p.360
- **显式公式 — explicit formula** · PDF p.360
- **functional 方程 — functional equation** · PDF p.360
- **素数定理 — prime number theorem** · PDF p.361
- **on — on** · PDF p.361
- **if与only if — if and only if** · PDF p.361

## 展开的原书交叉引用

### R1. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 359
> 原文在 PDF 第 359 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R2. 伽马函数 (III.31)

- **对应英文:** The Gamma Function
- **图谱节点:** `concept-gamma-function`
- **出现次数:** 1
- **证据 PDF 页:** 360
> 原文在 PDF 第 360 页显式引用“伽马函数（III.31）”。

### R3. 计算数论 (IV.3)

- **对应英文:** Computational Number Theory
- **图谱节点:** `field-computational-number-theory`
- **出现次数:** 1
- **证据 PDF 页:** 360
> 原文在 PDF 第 360 页显式引用“计算数论（IV.3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
