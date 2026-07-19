---
id: section-field-enumerative-combinatorics-3-weight-enumeration-2bac928
lang: cn
name: 权重枚举
name_other: Weight Enumeration
name_cn: 权重枚举
name_en: Weight Enumeration
kind: section
kind_label: 原文章节
branch: combinatorics
branch_name: 组合数学
summary: 本节围绕“权重枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_cn: 本节围绕“权重枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。
summary_en: Within “Enumerative and Algebraic Combinatorics,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Weight Enumeration.” It is indexed as part of Combinatorics and connected to the source
  hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 形式化 power series
- weight enumer
- ators
- 形式化
- weight
- average
- variance
- 无限
- interesting
- attribute
- weight enumerator
- explicitly
- 所有
- weighted 计数
- 非线性
- 二元
- trees
- penta-trees
- solvable radicals
- Lagrange
- inversion 公式
- colored
key_ideas: []
questions:
- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？
section: IV.18 §3
book_page: 552
book_page_end: 554
pdf_page: 575
pdf_page_end: 577
author: Doron Zeilberger
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#34d399'
keywords:
- 权重枚举
- Weight Enumeration
- IV.18 §3
- 枚举与代数组合
- Enumerative and Algebraic Combinatorics
- 形式化 power series
- weight enumer
- ators
- 形式化
- weight
- average
- variance
- 无限
- interesting
- attribute
- weight enumerator
- explicitly
- 所有
- weighted 计数
- 非线性
- 二元
- trees
- penta-trees
- solvable radicals
- Lagrange
- inversion 公式
- colored
source_synopsis_en: ''
outline: []
parent: field-enumerative-combinatorics
parent_article: field-enumerative-combinatorics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 1b40853cd647f06fd31d1613d3f1af226ef9ced0b756b250dc92326201e89c29
source_character_count: 6499
content_path: cn/combinatorics/section-field-enumerative-combinatorics-3-weight-enumeration-2bac928.md
relations:
- target: field-enumerative-combinatorics
  type: belongs_to
  label: 归属
  note: “权重枚举”是“枚举与代数组合”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: result-quintic
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“权重枚举”显式引用“五次方程不可根式求解（V.21）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 577
  count: 1
  evidence_en:
  - not solvable by radicals (see the insolubility of the quintic [V.21]). However, solvability by radicals is not everything.
    More than 200 years ago, lagrange [VI.22]
math_content_version: 0.5.0
source_catalog_id: section-field-enumerative-combinatorics-3-weight-enumeration-2bac928
definition_count: 1
theory_statement_count: 6
formula_count: 42
concept_marker_count: 22
expanded_reference_count: 1
formula_confidence:
  high: 34
  medium: 4
  low: 4
---

# 权重枚举

> English: **Weight Enumeration**

## 概览

本节围绕“权重枚举”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“枚举与代数组合”以及组合数学知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**组合数学**
- 原书位置：**IV.18 §3**
- 书中页码：**552**
- PDF 页码：**575**
- 作者：**Doron Zeilberger**
- 所属文章：**枚举与代数组合** / Enumerative and Algebraic Combinatorics

## 核心问题

- 对象有多少个？
- 满足约束的最大结构是什么？
- 随机结构通常长什么样？

## 直接联系

- **归属** → **枚举与代数组合**：“权重枚举”是“枚举与代数组合”之下的原文章节节点。
- **书内交叉引用** → **五次方程不可根式求解**：原书在“权重枚举”中显式指向“五次方程不可根式求解”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Weight Enumeration：完整数学理论卡

> English: **Weight Enumeration**

## 来源与覆盖

- **原书位置:** IV.18 §3
- **数学分支:** combinatorics
- **定义陈述:** 1
- **理论陈述:** 6
- **公式:** 42
- **概念标记:** 22
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 无限

- **英文术语:** infinite
- **证据位置:** PDF p.575-577; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“无限”： one A power series sheds its analytical connotation as a Taylor series of a function, and thereby obviates the need to worry about n = 0 n! n! x n is perconvergence。

**原文严谨表述：**

> (Usually, but not always, these sets are infinite: for a finite set the corresponding “power series” has only finitely many nonzero terms and is therefore a polynomial.) ∞ n = 0 a n x n is called formal when one A power series sheds its analytical connotation as a Taylor series of a function, and thereby obviates the need to worry about n = 0 n! n! x n is perconvergence.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.575 · `high`

$$
a_{n = 0 n}x^{n}
$$

- **原始转写:** `n=0anxn`
- **英文上下文:** n=0anxn is called formal when one
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.575 · `high`

$$
n_{n = 0}!^{n !} x^{n}
$$

- **原始转写:** `n=0n!n!xn`
- **英文上下文:** sheds its analytical connotation as a Taylor series of a function, and thereby obviates the need to worry about convergence. For example, the sum fectly legal as a formal power series even though it
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.575 · `high`

$$
x = 0.
$$

- **原始转写:** `x = 0.`
- **英文上下文:** converges only when x = 0.
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.576 · `high`

$$
\gamma (a, b) equal \alpha (a)+\beta (b),
$$

- **原始转写:** `γ(a, b) equal α(a)+β(b),`
- **英文上下文:** IV.18. Enumerative and Algebraic Combinatorics a table of ai (0 ⩽i ⩽120), and finally computing the generating function
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.576 · `medium`

$$
\gamma on A\times B
$$

- **原始转写:** `γ on A×B`
- **英文上下文:** IV.18. Enumerative and Algebraic Combinatorics a table of ai (0 ⩽i ⩽120), and finally computing the generating function
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. inequality · PDF p.576 · `high`

$$
a_{i} (0 \le i \le 120)
$$

- **原始转写:** `ai (0 ⩽i ⩽120)`
- **英文上下文:** a table of ai (0 ⩽i ⩽120), and finally computing the
- **转写说明:** clean mathematical typography

### F7. definition · PDF p.576 · `high`

$$
x^{\gamma (a,b)}
$$

- **原始转写:** `xγ(a,b)`
- **英文上下文:** cal attributes α and β, respectively, and one defines an \sum |A × B|x = (a,b)∈A×B
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.576 · `high`

$$
|A \times B|^{x} =_{(a,b) a \in A b \in \in A}^{(a,b) (a,b) \in \in A A} x_{B \times \alpha (a)}^{\times \times}x_{B}^{B B}xx_{\alpha (a)}^{\alpha (a) \alpha (a)} \cdot x^{+}\cdot ^{\beta (b)} x_{\beta (b)}^{\beta (b)} \cdot x_{\beta (b)}
$$

- **原始转写:** `|A × B|x =(a,b)(a,b)(a,b)a∈Ab∈∈∈∈AAAxB×××α(a)xBBBxxα(a)α(a)α(a)· x+·β(b) xβ(b)β(b)·xβ(b)`
- **英文上下文:** \sum xγ(a,b) · =
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.576 · `high`

$$
f(x) =_{i = 0}
$$

- **原始转写:** `f(x) =i=0`
- **英文上下文:** \sum aixi. But if the size of the population is much less than 120, it is much more efficient, because fewer questions would
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.576 · `high`

$$
x^{age ( person )},
$$

- **原始转写:** `xage(person),`
- **英文上下文:** That is, \sum f (x) = persons
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.576 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
f (x) =
```

- **原始转写:** `f (x) =`
- **英文上下文:** \sum xage(person), persons which is a natural extension of the caveman’s formula
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.576 · `high`

$$
a\in A
$$

- **原始转写:** `a∈A`
- **英文上下文:** · = b∈B = |A|x · |B|x.
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.576 · `high`

$$
b\in B
$$

- **原始转写:** `b∈B`
- **英文上下文:** = a∈A = |A|x · |B|x. A = {φ} ∪1A ∪2A,
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.576 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
= |A|_{x} \cdot |B|_{x}.
```

- **原始转写:** `= |A|x · |B|x.`
- **英文上下文:** a∈A b∈B A = {φ} ∪1A ∪2A, |A|x = 1 + x|A|x + x2|A|x,
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.576 · `high`

$$
f^{\\text{prime}}(1)/f(1) \text{and} \sigma ^{2} = f^{\\text{prime} \\text{prime} } (1)/f(1)+\mu -\mu ^{2}
$$

- **原始转写:** `f′(1)/f(1) and σ2= f′′(1)/f(1)+μ-μ2`
- **英文上下文:** average and the variance, which work out to be μ = sider the infinite set A, of all (finite) sequences of 1s and 2s, and let the attribute be “sum of entries.” Then the weight of 1221 is x6, and, in general, the weight of
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.576 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(a_{1} \cdot \cdot \cdot a_{r} ) is x^{a 1 +\cdot \cdot \cdot + a k}
```

- **原始转写:** `(a1 · · · ar) is xa1+···+ak`
- **英文上下文:** the weight of 1221 is x6, and, in general, the weight of The general scenario is that we have an interesting (finite or infinite) combinatorial set, let us call it A, and a certain numerical attribute, α : A →N, which assigns
- **转写说明:** clean mathematical typography

### F17. mathematical-expression · PDF p.576 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, \alpha : A \to \mathbb{N}
```

- **原始转写:** `, α : A →N`
- **英文上下文:** a certain numerical attribute, α : A →N, which assigns
- **转写说明:** clean mathematical typography

### F18. equation-or-identity · PDF p.576 · `high`

$$
A = {\phi } \cup 1A \cup 2A,
$$

- **原始转写:** `A = {φ} ∪1A ∪2A,`
- **英文上下文:** b∈B = |A|x · |B|x. |A|x = 1 + x|A|x + x2|A|x, 1 -x -x2.
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.576 · `high`

$$
f(x) =_{a \in A} x^{\alpha (a)}.
$$

- **原始转写:** `f(x) =a∈Axα(a).`
- **英文上下文:** \sum of all sequences obtained by prefixing a 1 to members We shall also use the notation |A|x for f(x). Obviously, this equals
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.576 · `high`

$$
|A|_{x}
$$

- **原始转写:** `|A|x`
- **英文上下文:** We shall also use the notation |A|x for f(x). Obviously,
- **转写说明:** clean mathematical typography

### F21. equation-or-identity · PDF p.576 · `high`

$$
|A|_{x} = 1 + x|A|_{x} + x^{2}|A|_{x},
$$

- **原始转写:** `|A|x = 1 + x|A|x + x2|A|x,`
- **英文上下文:** = |A|x · |B|x. A = {φ} ∪1A ∪2A, 1 -x -x2. |A|x =
- **转写说明:** clean mathematical typography

### F22. equation-or-identity · PDF p.576 · `high`

$$
n=0
$$

- **原始转写:** `n=0`
- **英文上下文:** anxn, yield, once again where an is the number of members of A whose α equals n. Hence if we have some kind of explicit
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.576 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|A|_{x} =
```

- **原始转写:** `|A|x =`
- **英文上下文:** |A|x = 1 + x|A|x + x2|A|x, 1 -x -x2. L = {φ} ∪([L] × L), |L|x = 1 + x|L|2
- **转写说明:** expression appears truncated

### F24. mathematical-expression · PDF p.576 · `high`

$$
1 -x -x^{2}.
$$

- **原始转写:** `1 -x -x2.`
- **英文上下文:** A = {φ} ∪1A ∪2A, |A|x = 1 + x|A|x + x2|A|x, |A|x = L = {φ} ∪([L] × L),
- **转写说明:** clean mathematical typography

### F25. equation-or-identity · PDF p.576 · `high`

$$
L = [L_{1}]L_{2}
$$

- **原始转写:** `L = [L1]L2`
- **英文上下文:** noted, it can be written as L = [L1]L2, where L1 and
- **转写说明:** clean mathematical typography

### F26. mathematical-expression · PDF p.576 · `high`

$$
[L_{1}]L_{2}
$$

- **原始转写:** `[L1]L2`
- **英文上下文:** L1 and L2 are legal bracketings, so is [L1]L2. Let L be
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.576 · `high`

$$
| \cdot |_{x}.
$$

- **原始转写:** `| · |x.`
- **英文上下文:** hold for weighted counting: just replace | · | by | · |x.
- **转写说明:** clean mathematical typography

### F28. mathematical-expression · PDF p.576 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[ [ ] [ [ ] [ ] ] ] is x^{5}
```

- **原始转写:** `[[] [[] []]] is x5`
- **英文上下文:** number of bracket pairs []. For example, the weight of hold for weighted counting: just replace | · | by | · |x. For example, decomposes naturally as follows:
- **转写说明:** clean mathematical typography

### F29. mathematical-expression · PDF p.576 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[ ] is x
```

- **原始转写:** `[] is x`
- **英文上下文:** number of bracket pairs []. For example, the weight of hold for weighted counting: just replace | · | by | · |x. For example, decomposes naturally as follows:
- **转写说明:** fragment, residual prose, or long multi-line expression

### F30. equation-or-identity · PDF p.576 · `high`

$$
|A \cup B|_{x} = |A|_{x} + |B|_{x}
$$

- **原始转写:** `|A ∪B|x = |A|x + |B|x`
- **英文上下文:** For example, decomposes naturally as follows: (if A ∩B = ∅) and where φ denotes the empty word and [L] × L denotes
- **转写说明:** clean mathematical typography

### F31. equation-or-identity · PDF p.576 · `high`

$$
L = {\phi } \cup ([L] \times L),
$$

- **原始转写:** `L = {φ} ∪([L] × L),`
- **英文上下文:** 1 -x -x2. |A|x = |L|x = 1 + x|L|2 x,
- **转写说明:** clean mathematical typography

### F32. equation-or-identity · PDF p.576 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(if A \cap B = \varnothing
```

- **原始转写:** `(if A ∩B = ∅`
- **英文上下文:** (if A ∩B = ∅) and
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F33. equation-or-identity · PDF p.576 · `high`

$$
A \cap B = \varnothing
$$

- **原始转写:** `A ∩B = ∅`
- **英文上下文:** decomposes naturally as follows: |A ∪B|x = |A|x + |B|x where φ denotes the empty word and [L] × L denotes |A × B|x = |A|x · |B|x.
- **转写说明:** clean mathematical typography

### F34. mathematical-expression · PDF p.576 · `medium`

$$
[L] \times L
$$

- **原始转写:** `[L] × L`
- **英文上下文:** where φ denotes the empty word and [L] × L denotes
- **转写说明:** fragment, residual prose, or long multi-line expression

### F35. equation-or-identity · PDF p.576 · `high`

$$
|A \times B|_{x} = |A|_{x} \cdot |B|_{x}.
$$

- **原始转写:** `|A × B|x = |A|x · |B|x.`
- **英文上下文:** (if A ∩B = ∅) and where φ denotes the empty word and [L] × L denotes the set of all words of the form [L1]L2 with L1 and L2 in L. This leads to the nonlinear (in fact, quadratic)
- **转写说明:** clean mathematical typography

### F36. equation-or-identity · PDF p.576 · `high`

$$
|L|_{x} = 1 + x|L|^{2}
$$

- **原始转写:** `|L|x = 1 + x|L|2`
- **英文上下文:** |A|x = L = {φ} ∪([L] × L), x,
- **转写说明:** clean mathematical typography

### F37. equation-or-identity · PDF p.577 · `high`

$$
|L|_{x} =1 - 1 -4x
$$

- **原始转写:** `|L|x =1 -1 -4x`
- **英文上下文:** expression √. 2x
- **转写说明:** clean mathematical typography

### F38. mathematical-expression · PDF p.577 · `medium`

$$
[ [ ] [ ] ] [ [ ] ] [ [ ] [ [ ] ] ]
$$

- **原始转写:** `[[] []] [[]] [[] [[]]]`
- **英文上下文:** vertex has either no children or exactly two children. For instance, when we write the legal bracketing dren are φ and [], while L2’s are [] and [[] [[]]]. This process continues until we have reached φ down every
- **转写说明:** fragment, residual prose, or long multi-line expression

### F39. equation-or-identity · PDF p.577 · `high`

$$
L_{1} = [ ] [ ] \text{and} L_{2} = [ [ ] ] [ [ ] [ [ ] ] ]. \text{then} L_{1}
$$

- **原始转写:** `L1 = [] [] and L2 = [[]] [[] [[]]]. Then L1`
- **英文上下文:** vertex has either no children or exactly two children. For instance, when we write the legal bracketing dren are φ and [], while L2’s are [] and [[] [[]]]. This process continues until we have reached φ down every
- **转写说明:** clean mathematical typography

### F40. equation-or-identity · PDF p.577 · `high`

$$
f = x + f^{5},
$$

- **原始转写:** `f = x + f5,`
- **英文上下文:** generating function, alias weight-enumerator, satisfies the quintic equation which, according to abel [VI.33] and galois [VI.41], is not solvable by radicals (see the insolubility of the
- **转写说明:** clean mathematical typography

### F41. mathematical-expression · PDF p.577 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(k-1)m+
```

- **原始转写:** `(k-1)m+`
- **英文上下文:** number of complete k-ary trees with (k-1)m+1 leaves
- **转写说明:** expression appears truncated

### F42. mathematical-expression · PDF p.577 · `high`

$$
((k -1(km))m +! 1)!m!.
$$

- **原始转写:** `((k -1(km))m +! 1)!m!.`
- **英文上下文:** number of complete k-ary trees with (k-1)m+1 leaves is A multivariate generalization of the Lagrange inversion formula, discovered by the great Bayesian proba-
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.575-577 · `medium`

**中文导读：** 这是“Weight Enumeration”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> That is, ∑ x age (person), f (x) = persons which is a natural extension of the caveman’s formula of naive counting.

### T2. 公式性陈述 · PDF p.575-577 · `medium`

**中文导读：** 这是“Weight Enumeration”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (Here we allow 0 as a natural number.) Then the weight enumerator of A with respect to α is defined by the formula ∑ x α(a). f(x) = a ∈ A We shall also use the notation | A | x for f(x).

### T3. 公式性陈述 · PDF p.575-577 · `medium`

**中文导读：** 这是“Weight Enumeration”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Even if one does not, then it is still often possible to get a “nice” formula for a n, or, failing this, to extract the asymptotics.

### T4. 定理 · PDF p.575-577 · `high`

**中文导读：** 这是“Weight Enumeration”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> 2 x This in turn gives us the answer to example (iii) above, via Newton’s binomial theorem.

### T5. 公式性陈述 · PDF p.575-577 · `medium`

**中文导读：** 这是“Weight Enumeration”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> More than 200 years ago, lagrange [VI.22] devised a beautiful and extremely useful formula for extracting the coefficients of the generating function from the equation it satisfies, now called the Lagrange inversion formula.

### T6. 公式性陈述 · PDF p.575-577 · `medium`

**中文导读：** 这是“Weight Enumeration”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A multivariate generalization of the Lagrange inversion formula, discovered by the great Bayesian probabilist I.


## 数学概念清单

- **形式化 power series — formal power series** · PDF p.575
- **weight enumer — weight enumer-** · PDF p.575
- **ators — ators** · PDF p.575
- **形式化 — formal** · PDF p.575
- **weight — weight** · PDF p.576
- **average — average** · PDF p.576
- **variance — variance** · PDF p.576
- **无限 — infinite** · PDF p.576
- **interesting — interesting** · PDF p.576
- **attribute — attribute** · PDF p.576
- **weight enumerator — weight enumerator** · PDF p.576
- **explicitly — explicitly** · PDF p.576
- **所有 — all** · PDF p.576
- **weighted 计数 — weighted counting** · PDF p.576
- **非线性 — nonlinear** · PDF p.576
- **二元 — binary** · PDF p.577
- **trees — trees** · PDF p.577
- **penta-trees — penta-trees** · PDF p.577
- **solvable radicals — solvable by radicals** · PDF p.577
- **Lagrange — Lagrange** · PDF p.577
- **inversion 公式 — inversion formula** · PDF p.577
- **colored — colored** · PDF p.577

## 展开的原书交叉引用

### R1. 五次方程不可根式求解 (V.21)

- **对应英文:** The Insolubility of the Quintic
- **图谱节点:** `result-quintic`
- **出现次数:** 1
- **证据 PDF 页:** 577
> 原文在 PDF 第 577 页显式引用“五次方程不可根式求解（V.21）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
