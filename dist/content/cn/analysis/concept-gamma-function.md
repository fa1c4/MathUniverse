---
id: concept-gamma-function
lang: cn
name: 伽马函数
name_other: Gamma Function
name_cn: 伽马函数
name_en: Gamma Function
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 把阶乘延拓到复数域的特殊函数，并连接概率、积分和解析数论。
summary_cn: 把阶乘延拓到复数域的特殊函数，并连接概率、积分和解析数论。
summary_en: Gamma Function is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- factorial
- Mellin trans
- form
- Stirling’s 公式
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.31
book_page: 213
book_page_end: 214
pdf_page: 236
pdf_page_end: 237
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 伽马函数
- Gamma Function
- III.31
- 分析
- Analysis
- Ben Green
- factorial
- Mellin trans
- form
- Stirling’s 公式
source_synopsis_en: Gamma Function is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: dc3a7074ccf9213b8641551110409c158695a7040f47e8efdd5167087b8dd737
source_character_count: null
content_path: cn/analysis/concept-gamma-function.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 伽马函数在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-analytic-number-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“伽马函数”显式引用“解析数论（IV.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 237
  count: 1
  evidence_en:
  - son, Γ is often seen in number theory, particularly analytic number theory [IV.2], where multiplicatively defined functions
    are often studied by taking Fourier
- target: concept-fourier-transform
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“伽马函数”显式引用“傅里叶变换（III.27）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 237
  count: 1
  evidence_en:
  - The Mellin transform is a type of fourier transform [III.27], but it is defined for functions on the group ( R + , × )
    rather than ( R , + ) (which is the habitat of the
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“伽马函数”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 236
  count: 1
  evidence_en:
  - real part of s ) is positive. Moreover, it defines a holomorphic function [I.3 §5.6] in that region. When the real part
    of s is negative, the integral does not converge
- target: result-riemann-roch
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“伽马函数”显式引用“黎曼–罗赫定理（V.31）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 236
  count: 1
  evidence_en:
  - permissible, however, if all we require of Γ is that it should be meromorphic [V.31], because meromorphic functions are
    allowed to take the “value” ∞ . Indeed, it is
- target: section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“伽马函数”显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 237
  count: 1
  evidence_en:
  - text is in the functional equation for the riemann zeta function [IV.2 §3], namely, Ξ(s) = Ξ( 1 - s),
math_content_version: 0.5.0
source_catalog_id: concept-gamma-function
definition_count: 0
theory_statement_count: 6
formula_count: 46
concept_marker_count: 5
expanded_reference_count: 5
formula_confidence:
  high: 28
  low: 12
  medium: 6
---

# 伽马函数

> English: **Gamma Function**

## 概览

把阶乘延拓到复数域的特殊函数，并连接概率、积分和解析数论。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.31**
- 书中页码：**213**
- PDF 页码：**236**
- 作者：**Ben Green**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：伽马函数在本图中主要归入分析。
- **书内交叉引用** → **解析数论**：原书在“伽马函数”中显式指向“解析数论”（聚合 1 次）。
- **书内交叉引用** → **傅里叶变换**：原书在“伽马函数”中显式指向“傅里叶变换”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“伽马函数”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **黎曼–罗赫定理**：原书在“伽马函数”中显式指向“黎曼–罗赫定理”（聚合 1 次）。
- **书内交叉引用** → **解析数论中的“分析”**：原书在“伽马函数”中显式指向“解析数论中的“分析””（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 伽马函数：完整数学理论卡

> English: **The Gamma Function**

## 来源与覆盖

- **原书位置:** III.31
- **数学分支:** analysis
- **定义陈述:** 0
- **理论陈述:** 6
- **公式:** 46
- **概念标记:** 5
- **显式引用:** 5

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.236 · `high`

$$
Γ (s) = x^{s - 1} e^{- x} dx,
$$

- **原始转写:** `Γ (s) =xs-1e-xdx,`
- **英文上下文:** texts, is n.) From this definition, it might appear to be ∞ (1)
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.236 · `high`

$$
(s -1)x^{s - 2} e^{- x} dx.
$$

- **原始转写:** `(s -1)xs-2e-xdx.`
- **英文上下文:** (1) ∞ (2) 0+
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.236 · `high`

$$
Γ (s + 1)/s
$$

- **原始转写:** `Γ (s + 1)/s`
- **英文上下文:** to be Γ (s + 1)/s. Once we have done this, we can turn
- **转写说明:** clean mathematical typography

### F4. inequality · PDF p.236 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(s) \le -
```

- **原始转写:** `(s) ⩽-`
- **英文上下文:** our attention to values of s with -2 < Re(s) ⩽-1, and
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.236 · `medium`

$$
Γ (0)
$$

- **原始转写:** `Γ (0)`
- **英文上下文:** The reader may object that in defining Γ (0) (for
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.236 · `medium`

$$
\times 2 \times \cdot \cdot \cdot \times n
$$

- **原始转写:** `× 2 × · · · × n`
- **英文上下文:** the number 1 × 2 × · · · × n: that is, the product of all
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. definition · PDF p.236 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, -1, -2, . . . .
```

- **原始转写:** `, -1, -2,....`
- **英文上下文:** not hard to see that Γ, as we have defined it, has simple it is perhaps also intended to convey some alarm at the rapidity with which n! grows. An obsolete nota- There are in fact many functions that share the use-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. equation-or-identity · PDF p.236 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(2\pi s) =
```

- **原始转写:** `(2πs) =`
- **英文上下文:** ful properties of Γ. (For instance, because cos(2πs) =
- **转写说明:** expression appears truncated

### F9. mathematical-expression · PDF p.236 · `high`

$$
(2\pi (s + 1))
$$

- **原始转写:** `(2π(s + 1))`
- **英文上下文:** cos(2π(s + 1)) for any s, and cos(2πn) = 1 for every
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.236 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(2\pi n) =
```

- **原始转写:** `(2πn) =`
- **英文上下文:** cos(2π(s + 1)) for any s, and cos(2πn) = 1 for every
- **转写说明:** expression appears truncated

### F11. mathematical-expression · PDF p.237 · `medium`

$$
(2\pi s)
$$

- **原始转写:** `(2πs)`
- **英文上下文:** integer n, the function F(s) = Γ (s) cos(2πs) also has
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. equation-or-identity · PDF p.237 · `high`

$$
F(s) = Γ (s)
$$

- **原始转写:** `F(s) = Γ (s)`
- **英文上下文:** integer n, the function F(s) = Γ (s) cos(2πs) also has
- **转写说明:** clean mathematical typography

### F13. definition · PDF p.237 · `high`

$$
F(s) = (s-1)F(s-1) \text{and} F(n) = (n-1)
$$

- **原始转写:** `F(s) = (s-1)F(s-1) and F(n) = (n-1)`
- **英文上下文:** integer n, the function F(s) = Γ (s) cos(2πs) also has Nevertheless, for a variety of reasons, the function Γ, as we have defined it, is the most natural meromorphic
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.237 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F(n) = (n-1)!.)
```

- **原始转写:** `F(n) = (n-1)!.)`
- **英文上下文:** the property F(s) = (s-1)F(s-1) and F(n) = (n-1)!.)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.237 · `high`

$$
\zeta (s) = (1 -p^{- s} )^{- 1},
$$

- **原始转写:** `ζ(s) =(1 -p-s)-1,`
- **英文上下文:** tion p where the product is over primes and the representa-
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.237 · `high`

$$
Γ (s/2)\pi ^{- s/ 2}
$$

- **原始转写:** `Γ (s/2)π-s/2`
- **英文上下文:** tion is valid for Re(s) > 1. The extra factor Γ (s/2)π-s/2
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.237 · `high`

$$
(s) >
$$

- **原始转写:** `(s) >`
- **英文上下文:** tion is valid for Re(s) > 1. The extra factor Γ (s/2)π-s/2
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.237 · `high`

$$
f : (0, \infty ) \to (0, \infty )
$$

- **原始转写:** `f : (0, ∞) →(0, ∞)`
- **英文上下文:** real values. In fact, if f : (0, ∞) →(0, ∞) is such that
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.237 · `high`

$$
f (x + 1) = xf(x), f(1) = 1, \text{and} \log f
$$

- **原始转写:** `f (x + 1) = xf(x), f(1) = 1, and log f`
- **英文上下文:** interpolation of the factorial function to all positive real values. In fact, if f : (0, ∞) →(0, ∞) is such that There are many interesting formulas involving Γ, such as Γ (s)Γ (1 -s) = π/ sin(πs). There is also the
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.237 · `high`

$$
f = Γ.
$$

- **原始转写:** `f = Γ.`
- **英文上下文:** interpolation of the factorial function to all positive real values. In fact, if f : (0, ∞) →(0, ∞) is such that There are many interesting formulas involving Γ, such as Γ (s)Γ (1 -s) = π/ sin(πs). There is also the
- **转写说明:** clean mathematical typography

### F21. mathematical-expression · PDF p.237 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
n -1)
```

- **原始转写:** `n -1)`
- **英文上下文:** which tells us that log(n!) is about n(log n -1). Stir-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. equation-or-identity · PDF p.237 · `high`

$$
Γ (s)Γ (1 -s) = \pi / \sin(\pi s)
$$

- **原始转写:** `Γ (s)Γ (1 -s) = π/ sin(πs)`
- **英文上下文:** f = Γ. There are many interesting formulas involving Γ, lent to the fact that the area under the “normal distri- √
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.237 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{2} = \sqrt{}\pi
```

- **原始转写:** `2) = √π`
- **英文上下文:** 2) = √π, which is essentially equiva-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. mathematical-expression · PDF p.237 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Γ (^{1}
```

- **原始转写:** `Γ (1`
- **英文上下文:** f = Γ. There are many interesting formulas involving Γ, lent to the fact that the area under the “normal distri- √
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F25. mathematical-expression · PDF p.237 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2\pi )e^{- x 2 / 2}
```

- **原始转写:** `2π)e-x2/2`
- **英文上下文:** lent to the fact that the area under the “normal distri- √ bution curve” h(x) = (1/ seen by making the substitution x = u2/2 in (1)). A
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. equation-or-identity · PDF p.237 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
h(x) = (1/
```

- **原始转写:** `h(x) = (1/`
- **英文上下文:** √ 2π)e-x2/2is 1 (this can be seen by making the substitution x = u2/2 in (1)). A very important result concerning Γ is the Weierstrass
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. mathematical-expression · PDF p.237 · `high`

$$
-\pi + \delta
$$

- **原始转写:** `-π + δ`
- **英文上下文:** -π + δ and π -δ. (This second condition keeps z away
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.237 · `high`

$$
x = u^{2}/
$$

- **原始转写:** `x = u2/`
- **英文上下文:** seen by making the substitution x = u2/2 in (1)). A
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.237 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{2} \log z -z + 1
```

- **原始转写:** `2) log z -z + 1`
- **英文上下文:** Stirling’s formula states that log Γ (z) = (z -1 2log 2π + E, where the error E is at most C(δ)/|z|. Here, C(δ)
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F30. equation-or-identity · PDF p.237 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Γ (z) = (z -^{1}
```

- **原始转写:** `Γ (z) = (z -1`
- **英文上下文:** from the negative real axis, where the poles are.) Then Stirling’s formula states that 2) log z -z + 1 2log 2π + E,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F31. mathematical-expression · PDF p.237 · `high`

$$
\log 2_{2}\pi + E,
$$

- **原始转写:** `2log 2π + E,`
- **英文上下文:** log Γ (z) = (z -1 2) log z -z + 1 where the error E is at most C(δ)/|z|. Here, C(δ) stands for a certain positive real number that depends
- **转写说明:** clean mathematical typography

### F32. mathematical-expression · PDF p.237 · `high`

$$
1 +z
$$

- **原始转写:** `1 +z`
- **英文上下文:** ∞ Γ (z)= zeγz e-z/n
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.237 · `high`

$$
n=1 -z/n
$$

- **原始转写:** `n=1-z/n`
- **英文上下文:** 1 +z Γ (z)= zeγz for all complex z, where γ is Euler’s constant: 2+ · · · + 1
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.237 · `high`

$$
Γ (z)= ze^{\gamma z}
$$

- **原始转写:** `Γ (z)= zeγz`
- **英文上下文:** 1 +z e-z/n n
- **转写说明:** clean mathematical typography

### F35. mathematical-expression · PDF p.237 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
C(\delta )/|z|
```

- **原始转写:** `C(δ)/|z|`
- **英文上下文:** where the error E is at most C(δ)/|z|. Here, C(δ)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F36. mathematical-expression · PDF p.237 · `high`

$$
2+ \cdot \cdot \cdot + 1
$$

- **原始转写:** `2+ · · · + 1`
- **英文上下文:** n=1 for all complex z, where γ is Euler’s constant: 1 +1 n-log n
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.237 · `medium`

$$
n-\log n
$$

- **原始转写:** `n-log n`
- **英文上下文:** 2+ · · · + 1 1 +1. γ = lim
- **转写说明:** fragment, residual prose, or long multi-line expression

### F38. limit · PDF p.237 · `high`

$$
\gamma = \lim_{n \to \infty}
$$

- **原始转写:** `γ = limn→∞`
- **英文上下文:** n-log n. This formula makes it clear that Γ never vanishes, and that it has simple poles at 0 and the negative integers.
- **转写说明:** clean mathematical typography

### F39. inequality · PDF p.237 · `high`

$$
\alpha < \sigma < \beta
$$

- **原始转写:** `α < σ < β`
- **英文上下文:** the complex plane. In fact, if α < σ < β, then
- **转写说明:** clean mathematical typography

### F40. inequality · PDF p.237 · `high`

$$
|Γ (\sigma + it)| \le C(\alpha, \beta )|t|^{\beta - 1} e^{- \pi | t | / 2}
$$

- **原始转写:** `|Γ (σ + it)| ⩽C(α, β)|t|β-1e-π|t|/2`
- **英文上下文:** exponentially as Im z →∞in any fixed vertical strip in the complex plane. In fact, if α < σ < β, then for all |t| > 1, uniformly in σ. III.32
- **转写说明:** clean mathematical typography

### F41. inequality · PDF p.237 · `high`

$$
|t| >
$$

- **原始转写:** `|t| >`
- **英文上下文:** for all |t| > 1, uniformly in σ.
- **转写说明:** clean mathematical typography

### F42. equation-or-identity · PDF p.237 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f(x) =
```

- **原始转写:** `f(x) =`
- **英文上下文:** form of the unarguably natural function f(x) = e-x.
- **转写说明:** expression appears truncated

### F43. mathematical-expression · PDF p.237 · `high`

$$
(\mathbb{R}^{+}, \times )
$$

- **原始转写:** `(R+, ×)`
- **英文上下文:** (R+, ×) rather than (R, +) (which is the habitat of the
- **转写说明:** clean mathematical typography

### F44. mathematical-expression · PDF p.237 · `high`

$$
(\mathbb{R}, +)
$$

- **原始转写:** `(R, +)`
- **英文上下文:** (R+, ×) rather than (R, +) (which is the habitat of the
- **转写说明:** clean mathematical typography

### F45. equation-or-identity · PDF p.237 · `high`

$$
Ξ(s) = Ξ(1 -s),
$$

- **原始转写:** `Ξ(s) = Ξ(1 -s),`
- **英文上下文:** text is in the functional equation for the riemann zeta function [IV.2 §3], namely, where Ξ(s) = Γ (s/2)π-s/2ζ(s).
- **转写说明:** clean mathematical typography

### F46. equation-or-identity · PDF p.237 · `high`

$$
Ξ(s) = Γ (s/2)\pi ^{- s/ 2} \zeta (s).
$$

- **原始转写:** `Ξ(s) = Γ (s/2)π-s/2ζ(s).`
- **英文上下文:** Ξ(s) = Ξ(1 -s), where III. Mathematical Concepts
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.236-237 · `medium`

**中文导读：** 这是“伽马函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But the second one is simply the formula for Γ (s - 1), so we have shown that Γ (s) = (s - 1)Γ (s - 1), which is just what we need if we want to think of Γ (s) as something like (s - 1)!.

### T2. 公式性陈述 · PDF p.236-237 · `medium`

**中文导读：** 这是“伽马函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> When the real part of s is negative, the integral does not converge at all, and so the formula (1) cannot be used to define the gamma function in its entirety.

### T3. 公式性陈述 · PDF p.236-237 · `medium`

**中文导读：** 这是“伽马函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A very important result concerning Γ is the Weierstrass product expansion, which states that ∞ 1 + z Γ (z) = z e γz e - z/n n n = 1 for all complex z, where γ is Euler’s constant: 2 + · · · + 1 1 + 1 n - log n. γ = lim n →∞ This formula makes it clear that Γ never vanishes, and that it has simple poles at 0 and the negative integers.

### T4. 公式性陈述 · PDF p.236-237 · `medium`

**中文导读：** 这是“伽马函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Stirling’s formula is a very useful tool in dealing with the gamma function: it provides a rather accurate estimate for Γ (z) in terms of simpler functions.

### T5. 公式性陈述 · PDF p.236-237 · `medium`

**中文导读：** 这是“伽马函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Stirling’s formula is a sharper version of this crude estimate.

### T6. 公式性陈述 · PDF p.236-237 · `medium`

**中文导读：** 这是“伽马函数”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (This second condition keeps z away from the negative real axis, where the poles are.) Then Stirling’s formula states that log Γ (z) = (z - 1 2) log z - z + 1 2 log 2 π + E, where the error E is at most C(δ)/ | z |.


## 数学概念清单

- **Ben Green — Ben Green** · PDF p.236
- **factorial — factorial** · PDF p.236
- **Mellin trans — Mellin trans-** · PDF p.237
- **form — form** · PDF p.237
- **Stirling’s 公式 — Stirling’s formula** · PDF p.237

## 展开的原书交叉引用

### R1. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 236
> 原文在 PDF 第 236 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R2. 傅里叶变换 (III.27)

- **对应英文:** The Fourier Transform
- **图谱节点:** `concept-fourier-transform`
- **出现次数:** 1
- **证据 PDF 页:** 237
> 原文在 PDF 第 237 页显式引用“傅里叶变换（III.27）”。

### R3. 解析数论 (IV.2)

- **对应英文:** Analytic Number Theory
- **图谱节点:** `field-analytic-number-theory`
- **出现次数:** 1
- **证据 PDF 页:** 237
> 原文在 PDF 第 237 页显式引用“解析数论（IV.2）”。

### R4. The “Analysis” in Analytic Number Theory (IV.2 §3)

- **对应英文:** The “Analysis” in Analytic Number Theory
- **图谱节点:** `section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee`
- **出现次数:** 1
- **证据 PDF 页:** 237
> 原文在 PDF 第 237 页显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”。

### R5. 黎曼-罗赫定理 (V.31)

- **对应英文:** The Riemann-Roch Theorem
- **图谱节点:** `result-riemann-roch`
- **出现次数:** 1
- **证据 PDF 页:** 236
> 原文在 PDF 第 236 页显式引用“黎曼-罗赫定理（V.31）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
