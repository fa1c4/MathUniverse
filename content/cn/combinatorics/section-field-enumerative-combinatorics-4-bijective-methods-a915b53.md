---
id: section-field-enumerative-combinatorics-4-bijective-methods-a915b53
lang: cn
name: 双射方法
name_other: Bijective Methods
name_cn: 双射方法
name_en: Bijective Methods
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“双射方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“双射方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Bijective Methods.” It is indexed as part of Combinatorics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- bijection中的being
- 等价性
- bijective
- classes
- 证明
- explains 为什么
- auto
- matically
- partition
- manipulations
- real enumerators 做非 manip
- ulate
- odd
- distinct
- manipulates
- generating
- 函数
- nice
- bijec
- tion
- aesthetically
- philosophically
- 数
- derived
- 分析
- completely 初等
- 形式化
- power series
- everything 是组合数学
- specific
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.18 §4
book_page: 555
book_page_end: 557
pdf_page: 578
pdf_page_end: 580
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 双射方法
- Bijective Methods
- IV.18 §4
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- bijection中的being
- 等价性
- bijective
- classes
- 证明
- explains 为什么
- auto
- matically
- partition
- manipulations
- real enumerators 做非 manip
- ulate
- odd
- distinct
- manipulates
- generating
- 函数
- nice
- bijec
- tion
- aesthetically
- philosophically
- 数
- derived
- 分析
- completely 初等
- 形式化
- power series
- everything 是组合数学
- specific
- let
- ter
- spirit
- really
- cycles
- nonempty 集合
- labeled trees
- really nice
- leaves
- Prüfer bijection
- Prüfer 码
source_synopsis_en: ''
outline: []
parent: field-enumerative-combinatorics
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: a4addac6f9383b81086c94a8d1f725b0c8107365d627f89ffe320664bf100074
source_character_count: 11427
content_path: cn/combinatorics/section-field-enumerative-combinatorics-4-bijective-methods-a915b53.md
relations:
- target: field-enumerative-combinatorics
  type: belongs_to
  label: 归属
  note: “双射方法”是“枚举与代数组合”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-core-axiom-2-2-functions-2e3888a
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“双射方法”显式引用“Functions（I.2 §2.2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 578
  count: 1
  evidence_en:
  - ulate , or at least try to avoid it whenever possible. The preferred method of proof is by bijection [I.2 §2.2]. Suppose
    one has to prove that | A n | = | B n | for every
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“双射方法”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 578
  count: 1
  evidence_en:
  - to frege [VI.56], the cardinal numbers are equivalence classes , where the equivalence relation [I.2 §2.3] is “is in bijective
    correspondence with.” Saharon Shelah
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-4-bijective-methods-a915b53
definition_count: 4
theory_statement_count: 12
formula_count: 56
concept_marker_count: 41
expanded_reference_count: 2
formula_confidence:
  medium: 8
  high: 41
  low: 7
---

# 双射方法

> English: **Bijective Methods**

## 概览

本节围绕“双射方法”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.18 §4**
- 书中页码：**555**
- PDF 页码：**578**
- 作者：**Doron Zeilberger**
- 所属文章：**枚举与代数组合** / Enumerative and Algebraic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **枚举与代数组合**：“双射方法”是“枚举与代数组合”之下的原文章节节点。
- **书内交叉引用** → **函数**：原书在“双射方法”中显式指向“函数”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“双射方法”中显式指向“关系”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Bijective Methods：完整数学理论卡

> English: **Bijective Methods**

## 来源与覆盖

- **原书位置:** IV.18 §4
- **数学分支:** combinatorics
- **定义陈述:** 4
- **理论陈述:** 12
- **公式:** 56
- **概念标记:** 41
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.578-580; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> The “ugly way” is to get, by some means or other, algebraic or analytic expressions for a n = | A n | and b n = | B n |.

### D2. partition

- **英文术语:** partition
- **证据位置:** PDF p.578-580; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“partition”： all its parts are odd, and it is called distinct if all its parts are distinct。

**原文严谨表述：**

> It is convenient to write the partitions with their numbers in decreasing order, as we have done.) A partition is called odd if all its parts are odd, and it is called distinct if all its parts are distinct.

### D3. leaves

- **英文术语:** leaves
- **证据位置:** PDF p.578-580; confidence `medium`

**中文结构化表述：** “leaves”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Every tree has at least two vertices with only one neighbor (these are called leaves).

### D4. Prüfer 码

- **英文术语:** Prüfer code
- **证据位置:** PDF p.578-580; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Prüfer 码”；严格条件见英文陈述。

**原文严谨表述：**

> This vector is called its Prüfer code.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.578 · `medium`

$$
{1,..., n}
$$

- **原始转写:** `{1,..., n}`
- **英文上下文:** The number of involutions of {1,..., n} with exactly
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.578 · `medium`

$$
(2k)
$$

- **原始转写:** `(2k)`
- **英文上下文:** equinumerous, as opposed to just certifying the formal n correctness of this fact.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. equation-or-identity · PDF p.578 · `high`

$$
(2k -1)(2k -3) \cdot \cdot \cdot 1 =(2k)
$$

- **原始转写:** `(2k -1)(2k -3) · · · 1 =(2k)`
- **英文上下文:** into (unordered) pairs, which can be done in the males and count the females, and check that the two resulting numbers were indeed the same. But a much k!2k
- **转写说明:** clean mathematical typography

### F4. definition · PDF p.578 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
w_{n} =
```

- **原始转写:** `wn =`
- **英文上下文:** the set M of males and the set F of females: the funck!2k. 2k tion w : M →F defined by w(x) = WifeOf(x) is a
- **转写说明:** expression appears truncated

### F5. definition · PDF p.578 · `high`

$$
w(x) = WifeOf(x)
$$

- **原始转写:** `w(x) = WifeOf(x)`
- **英文上下文:** wn = 2k k bijection, with inverse h : F →M defined by h(y) =
- **转写说明:** clean mathematical typography

### F6. definition · PDF p.578 · `high`

$$
w : M \to F
$$

- **原始转写:** `w : M →F`
- **英文上下文:** wn = 2k k bijection, with inverse h : F →M defined by h(y) =
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.578 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
h(y) =
```

- **原始转写:** `h(y) =`
- **英文上下文:** bijection, with inverse h : F →M defined by h(y) =
- **转写说明:** expression appears truncated

### F8. definition · PDF p.578 · `high`

$$
h : F \to M
$$

- **原始转写:** `h : F →M`
- **英文上下文:** bijection, with inverse h : F →M defined by h(y) =
- **转写说明:** clean mathematical typography

### F9. definition · PDF p.578 · `medium`

$$
(y).
$$

- **原始转写:** `(y).`
- **英文上下文:** bijection, with inverse h : F →M defined by h(y) = Nowadays such sums can be handled completely automatically, and if one inputs this sum to the Maple A classic example of a bijective proof is Glaisher’s
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. equation-or-identity · PDF p.578 · `high`

$$
w_{n} = w_{n - 1} + (n -1)w_{n - 2}
$$

- **原始转写:** `wn = wn-1 + (n -1)wn-2`
- **英文上下文:** package EKHAD (downloadable from my Web site), one proof of euler’s [VI.19] “odd equals distinct” partition theorem. A partition of an integer n is a way of writing as the output, together with a (completely rigorous!)
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.578 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
+ 1 + 1 +
```

- **原始转写:** `+ 1 + 1 +`
- **英文上下文:** 3111 is shorthand for the sum 3 + 1 + 1 + 1, and so on.
- **转写说明:** expression appears truncated

### F12. equation-or-identity · PDF p.578 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|A_{n}| = |B_{n}|
```

- **原始转写:** `|An| = |Bn|`
- **英文上下文:** Suppose one has to prove that |An| = |Bn| for every
- **转写说明:** clean mathematical typography

### F13. equation-or-identity · PDF p.578 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(6) =
```

- **原始转写:** `(6) =`
- **英文上下文:** partitions of n, respectively. For example, Odd(6) =
- **转写说明:** expression appears truncated

### F14. equation-or-identity · PDF p.578 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a_{n} = |A_{n}|
```

- **原始转写:** `an = |An|`
- **英文上下文:** or analytic expressions for an = |An| and bn = |Bn|.
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.578 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
b_{n} = |B_{n}|.
```

- **原始转写:** `bn = |Bn|.`
- **英文上下文:** or analytic expressions for an = |An| and bn = |Bn|.
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.578 · `medium`

$$
{51, 33, 3111, 111111}
$$

- **原始转写:** `{51, 33, 3111, 111111}`
- **英文上下文:** {51, 33, 3111, 111111} and Dis(6) = {6, 51, 42, 321}.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. equation-or-identity · PDF p.578 · `high`

$$
(6) = {6, 51, 42, 321}.
$$

- **原始转写:** `(6) = {6, 51, 42, 321}.`
- **英文上下文:** {51, 33, 3111, 111111} and Dis(6) = {6, 51, 42, 321}.
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.578 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(n)| = |
```

- **原始转写:** `(n)| = |`
- **英文上下文:** Euler proved that |Odd(n)| = |Dis(n)| for all n. His
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.578 · `high`

$$
o(n)q^{n}
$$

- **原始转写:** `o(n)qn`
- **英文上下文:** \sum d(n)qn. and
- **转写说明:** clean mathematical typography

### F20. equation-or-identity · PDF p.578 · `high`

$$
g(q) = d(n)q^{n}.
$$

- **原始转写:** `g(q) =d(n)qn.`
- **英文上下文:** \sum o(n)qn f(q) = n=0
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.578 · `high`

$$
f(q) =_{n = 0}
$$

- **原始转写:** `f(q) =n=0`
- **英文上下文:** and g(q) = n=0 ∞
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.578 · `high`

$$
T_{n} : A_{n} \to B_{n}
$$

- **原始转写:** `Tn : An →Bn`
- **英文上下文:** tion Tn : An →Bn, which immediately implies, as a
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.578 · `high`

$$
n=0
$$

- **原始转写:** `n=0`
- **英文上下文:** f(q) = n=0 ∞
- **转写说明:** clean mathematical typography

### F24. equation-or-identity · PDF p.578 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|A_{n}| = |B_{n}|.
```

- **原始转写:** `|An| = |Bn|.`
- **英文上下文:** |An| = |Bn| is by constructing a (preferably nice) bijection Tn : An →Bn, which immediately implies, as a With the help of the “multiplication principle” for In addition to being more aesthetically pleasing, a
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.578 · `high`

$$
g(q) = (1 + q^{i}).
$$

- **原始转写:** `g(q) =(1 + qi).`
- **英文上下文:** f(q) = 1 -q2i+1
- **转写说明:** clean mathematical typography

### F26. equation-or-identity · PDF p.578 · `high`

$$
f(q) =_{i = 0} 1 -q^{2 i + 1}
$$

- **原始转写:** `f(q) =i=01 -q2i+1`
- **英文上下文:** and g(q) = i=0
- **转写说明:** clean mathematical typography

### F27. equation-or-identity · PDF p.578 · `high`

$$
i=0
$$

- **原始转写:** `i=0`
- **英文上下文:** 1 -q2i+1 i=0
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.579 · `high`

$$
+ y = (1 -y^{2})/(1 -y),
$$

- **原始转写:** `+ y = (1 -y2)/(1 -y),`
- **英文上下文:** Using the algebraic identity 1 + y = (1 -y2)/(1 -y),
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.579 · `high`

$$
1 -q^{2 i}
$$

- **原始转写:** `1 -q2i`
- **英文上下文:** (1 + qi) = 1 -qi
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.579 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(1 + q^{i}) =
```

- **原始转写:** `(1 + qi) =`
- **英文上下文:** 1 -q2i 1 -qi i=0
- **转写说明:** expression appears truncated

### F31. mathematical-expression · PDF p.579 · `high`

$$
1 -q^{i}
$$

- **原始转写:** `1 -qi`
- **英文上下文:** 1 -q2i (1 + qi) = i=0
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.579 · `high`

$$
(_{i = 0}^{i = 0 i = 0}1 -q^{i}\frac{=}{2}\frac{0}{i})(1 -q^{2 i} )
$$

- **原始转写:** `i=0i=0i=0(1 -qi=2i0)(1 -q2i)`
- **英文上下文:** (1 + qi) = 1 -qi i=0(1 -q2i+1) ∞
- **转写说明:** clean mathematical typography

### F33. equation-or-identity · PDF p.579 · `high`

$$
(_{i = 0}1 -q^{2 i + 1} )
$$

- **原始转写:** `i=0(1 -q2i+1)`
- **英文上下文:** = i=0(1 -q2i) ∞
- **转写说明:** clean mathematical typography

### F34. equation-or-identity · PDF p.579 · `high`

$$
Hence g(q) = f(q)^{i = 0}1 -q^{2 i + 1}.
$$

- **原始转写:** `Hence g(q) = f(q)i=01 -q2i+1.`
- **英文上下文:** ∞ follows by extracting the coefficient of qn. For a very long time, these kinds of manipulation
- **转写说明:** clean mathematical typography

### F35. equation-or-identity · PDF p.579 · `high`

$$
a = b c = d a -c = b -d
$$

- **原始转写:** `a = bc = da -c = b -d`
- **英文上下文:** gap by producing an ingenious “involution principle” that enables one to translate the implication ⇒ into a bijective argument, in the sense that if C ⊂A and
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.579 · `high`

$$
o(n) = d(n)
$$

- **原始转写:** `o(n) = d(n)`
- **英文上下文:** ∞ follows by extracting the coefficient of qn. For a very long time, these kinds of manipulation
- **转写说明:** clean mathematical typography

### F37. mathematical-expression · PDF p.579 · `high`

$$
f : A \to B
$$

- **原始转写:** `f : A →B`
- **英文上下文:** D ⊂B, and there are natural bijections f : A →B and
- **转写说明:** clean mathematical typography

### F38. definition · PDF p.579 · `high`

$$
g : C \to D
$$

- **原始转写:** `g : C →D`
- **英文上下文:** into a bijective argument, in the sense that if C ⊂A and D ⊂B, and there are natural bijections f : A →B and then it is possible to construct an explicit bijection between A\C and B\D. Let us define it in terms of peo-
- **转写说明:** clean mathematical typography

### F39. definition · PDF p.579 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|A| = |B|, and |C| = |D|,
```

- **原始转写:** `|A| = |B|, and |C| = |D|,`
- **英文上下文:** into a bijective argument, in the sense that if C ⊂A and D ⊂B, and there are natural bijections f : A →B and then it is possible to construct an explicit bijection between A\C and B\D. Let us define it in terms of peo-
- **转写说明:** clean mathematical typography

### F40. inequality · PDF p.579 · `high`

$$
|q| <
$$

- **原始转写:** `|q| <`
- **英文上下文:** of convergence,” usually |q| < 1, and every step had
- **转写说明:** clean mathematical typography

### F41. equation-or-identity · PDF p.579 · `high`

$$
(_{i = 0}1 + x)
$$

- **原始转写:** `i=0(1 + x)`
- **英文上下文:** i=0(1 + x), but the notion of convergence in the
- **转写说明:** clean mathematical typography

### F42. mathematical-expression · PDF p.579 · `high`

$$
2^{r} \cdot s
$$

- **原始转写:** `2r· s`
- **英文上下文:** 2r· s, where s is odd, and replace it by 2rcopies of s.
- **转写说明:** clean mathematical typography

### F43. mathematical-expression · PDF p.579 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
3 + 3 + 3 +
```

- **原始转写:** `3 + 3 + 3 +`
- **英文上下文:** 3 + 3 + 3 + 3.) The output is obviously a partition of the
- **转写说明:** expression appears truncated

### F44. transform · PDF p.579 · `medium`

$$
(10, 5, 4)
$$

- **原始转写:** `(10, 5, 4)`
- **英文上下文:** the partition (10, 5, 4) is transformed to the new par-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F45. definition · PDF p.579 · `medium`

$$
(5, 5, 5, 1, 1, 1, 1)
$$

- **原始转写:** `(5, 5, 5, 1, 1, 1, 1)`
- **英文上下文:** tition (5, 5, 5, 1, 1, 1, 1). To define the inverse transfor-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F46. equation-or-identity · PDF p.579 · `high`

$$
m = 2^{s 1} + \cdot \cdot \cdot + 2^{s k}
$$

- **原始转写:** `m = 2s1+ · · · + 2sk`
- **英文上下文:** binary notation, m = 2s1+ · · · + 2sk, and replace the m
- **转写说明:** clean mathematical typography

### F47. equation-or-identity · PDF p.580 · `high`

$$
C = A \times B,
$$

- **原始转写:** `C = A × B,`
- **英文上下文:** can construct a new set of labeled objects C = A × B,
- **转写说明:** clean mathematical typography

### F48. mathematical-expression · PDF p.580 · `medium`

$$
{7, 61, 52}
$$

- **原始转写:** `{7, 61, 52}`
- **英文上下文:** dinalities of {61, 4111, 1111111} and {7, 61, 52} are the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F49. mathematical-expression · PDF p.580 · `medium`

$$
{61, 4111, 1111111}
$$

- **原始转写:** `{61, 4111, 1111111}`
- **英文上下文:** dinalities of {61, 4111, 1111111} and {7, 61, 52} are the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F50. mathematical-expression · PDF p.580 · `high`

$$
n^{n - 2}
$$

- **原始转写:** `nn-2`
- **英文上下文:** there are nn-2labeled trees on n vertices (example (v)
- **转写说明:** clean mathematical typography

### F51. definition · PDF p.580 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(a_{1}, . . . , a_{n - 2} ), with 1 \le a_{i} \le n
```

- **原始转写:** `(a1,..., an-2), with 1 ⩽ai ⩽n`
- **英文上下文:** (iii) pick the objects for each component from the A associates with every labeled tree T a vector of integers tor is called its Prüfer code. Since there are nn-2such vectors, Cayley’s formula follows once we have defined
- **转写说明:** clean mathematical typography

### F52. mathematical-expression · PDF p.580 · `high`

$$
x^{n}/n
$$

- **原始转写:** `xn/n`
- **英文上下文:** Multiplying both sides by xn/n! and summing from
- **转写说明:** clean mathematical typography

### F53. equation-or-identity · PDF p.580 · `high`

$$
n = 0 to n = \infty
$$

- **原始转写:** `n = 0 to n = ∞`
- **英文上下文:** Multiplying both sides by xn/n! and summing from the mapping f : Trees →Codes and proved that it is indeed a bijection. This really needs four steps: defining ∞
- **转写说明:** clean mathematical typography

### F54. equation-or-identity · PDF p.580 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(C) =
```

- **原始转写:** `(C) =`
- **英文上下文:** Hence EGF(C) = EGF(A) EGF(B). Iterating, we get
- **转写说明:** expression appears truncated

### F55. mathematical-expression · PDF p.580 · `high`

$$
(a_{2},..., a_{n - 2} )
$$

- **原始转写:** `(a2,..., an-2)`
- **英文上下文:** the smallest leaf and let (a2,..., an-2) be the code of
- **转写说明:** clean mathematical typography

### F56. equation-or-identity · PDF p.580 · `high`

$$
(A_{1} \times A_{2} \times \cdot \cdot \cdot \times A_{k}) = EGF(A_{1}) \cdot \cdot \cdot EGF(A_{k}).
$$

- **原始转写:** `(A1 × A2 × · · · × Ak) = EGF(A1) · · · EGF(Ak).`
- **英文上下文:** sequence. Otherwise, let a1 be the (sole) neighbor of the smallest leaf and let (a2,..., an-2) be the code of the smaller tree obtained by deleting that leaf. In particular, if all the Ai are the same, we have that
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 推论 · PDF p.578-580 · `medium`

**中文导读：** 这是“Bijective Methods”条目中的推论。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the other hand, the nice way of proving that | A n | = | B n | is by constructing a (preferably nice) bijection T n : A n → B n, which immediately implies, as a corollary, that | A n | = | B n |.

### T2. 定理 · PDF p.578-580 · `high`

**中文导读：** 这是“Bijective Methods”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A classic example of a bijective proof is Glaisher’s proof of euler ’s [VI.19] “odd equals distinct” partition theorem.

### T3. 公式性陈述 · PDF p.578-580 · `medium`

**中文导读：** 这是“Bijective Methods”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Let o(n) and d(n) be the number of odd and distinct partitions of n, respectively, and let us define the generating functions ∞ ∞ ∑ ∑ o(n)q n d(n)q n. and g(q) = f(q) = n = 0 n = 0 With the help of the “multiplication principle” for weighted counting, Euler showed that ∞ ∞ (1 + q i). and g(q) = f(q) = 1 - q 2 i + 1 i = 0 i = 0 Using the algebraic identity 1 + y = (1 - y 2)/(1 - y), we have ∞ ∞ 1 - q 2 i (1 + q i) = 1 - q i i = 0 i = 0 ∞ i = 0 (1 - q 2 i) ∞ ∞ = i = 0 (1 - q 2 i) i = 0 (1 - q 2 i + 1) ∞ 1 - q 2 i + 1. = i = 0 Hence g(q) = f(q), and the identity o(n) = d(n) follows by extracting the coefficient of q n.

### T4. 定理 · PDF p.578-580 · `high`

**中文导读：** 这是“Bijective Methods”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For a very long time, these kinds of manipulation were considered to belong to the realm of analysis, and in order to justify the manipulations of the infinite series and products, one talked about the “region of convergence,” usually | q | < 1, and every step had to be justified by the appropriate analytical theorem.

### T5. 理论陈述 · PDF p.578-580 · `medium`

**中文导读：** 这是“Bijective Methods”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In 1982, Garsia and Steven Milne filled this gap by producing an ingenious “involution principle” that enables one to translate the implication a = b and c = d a - c = b - d ⇒ into a bijective argument, in the sense that if C ⊂ A and D ⊂ B, and there are natural bijections f : A → B and g : C → D establishing that | A | = | B |, and | C | = | D |, then it is possible to construct an explicit bijection between A \ C and B \ D.

### T6. 理论陈述 · PDF p.578-580 · `medium`

**中文导读：** 这是“Bijective Methods”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The reaction of the combinatorial enumeration community to the involution principle was mixed.

### T7. 理论陈述 · PDF p.578-580 · `medium`

**中文导读：** 这是“Bijective Methods”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the one hand it had the universal appeal of a general principle, one that should be useful in many attempts to find bijective proofs of combinatorial identities.

### T8. 理论陈述 · PDF p.578-580 · `medium`

**中文导读：** 这是“Bijective Methods”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the other hand, its universality is also a major drawback, since involution-principle proofs usually do not give any insight into the specific structures involved, and one feels a bit cheated.

### T9. 公式性陈述 · PDF p.578-580 · `medium`

**中文导读：** 这是“Bijective Methods”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Enumerative and Algebraic Combinatorics “involution-principle-free proof.” This is the case, for instance, with the celebrated Rogers-Ramanujan identity, which states that the number of partitions of an integer into parts that leave remainder 1 or 4 when divided by 5 equals the number of partitions of that integer with the property that the difference between any two parts is at least 2.

### T10. 理论陈述 · PDF p.578-580 · `medium`

**中文导读：** 这是“Bijective Methods”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Garsia and Milne invented their notorious principle in order to give a Rogers-Ramanujan bijection, thereby winning a $50 prize from George Andrews.

### T11. 公式性陈述 · PDF p.578-580 · `medium`

**中文导读：** 这是“Bijective Methods”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since there are n n - 2 such vectors, Cayley’s formula follows once we have defined the mapping f : Trees → Codes and proved that it is indeed a bijection.

### T12. 公式性陈述 · PDF p.578-580 · `medium`

**中文导读：** 这是“Bijective Methods”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This really needs four steps: defining f, defining its alleged inverse map g, and proving that g ◦ f and f ◦ g are the identity maps on their respective domains.


## 数学概念清单

- **bijection中的being — being in bijection** · PDF p.578
- **等价性 — equivalence** · PDF p.578
- **bijective — bijective** · PDF p.578
- **classes — classes** · PDF p.578
- **证明 — proof** · PDF p.578
- **explains 为什么 — explains why** · PDF p.578
- **auto — auto-** · PDF p.578
- **matically — matically** · PDF p.578
- **partition — partition** · PDF p.578
- **manipulations — manipulations** · PDF p.578
- **real enumerators 做非 manip — real enumerators do not manip-** · PDF p.578
- **ulate — ulate** · PDF p.578
- **odd — odd** · PDF p.578
- **distinct — distinct** · PDF p.578
- **manipulates — manipulates** · PDF p.578
- **generating — generating** · PDF p.578
- **函数 — functions** · PDF p.578
- **nice — nice** · PDF p.578
- **bijec — bijec-** · PDF p.578
- **tion — tion** · PDF p.578
- **aesthetically — aesthetically** · PDF p.578
- **philosophically — philosophically** · PDF p.578
- **数 — number** · PDF p.578
- **derived — derived** · PDF p.578
- **分析 — analysis** · PDF p.579
- **completely 初等 — completely elementary** · PDF p.579
- **形式化 — formal** · PDF p.579
- **power series — power series** · PDF p.579
- **everything 是组合数学 — everything is combinatorics** · PDF p.579
- **specific — specific** · PDF p.579
- **let — let-** · PDF p.579
- **ter — ter** · PDF p.579
- **spirit — spirit** · PDF p.579
- **really — really** · PDF p.579
- **cycles — cycles** · PDF p.580
- **nonempty 集合 — nonempty sets** · PDF p.580
- **labeled trees — labeled trees** · PDF p.580
- **really nice — really nice** · PDF p.580
- **leaves — leaves** · PDF p.580
- **Prüfer bijection — Prüfer bijection** · PDF p.580
- **Prüfer 码 — Prüfer code** · PDF p.580

## 展开的原书交叉引用

### R1. Functions (I.2 §2.2)

- **对应英文:** Functions
- **图谱节点:** `section-core-axiom-2-2-functions-2e3888a`
- **出现次数:** 1
- **证据 PDF 页:** 578
> 原文在 PDF 第 578 页显式引用“Functions（I.2 §2.2）”。

### R2. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 578
> 原文在 PDF 第 578 页显式引用“Relations（I.2 §2.3）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
