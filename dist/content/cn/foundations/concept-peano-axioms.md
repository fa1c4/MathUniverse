---
id: concept-peano-axioms
lang: cn
name: 皮亚诺公理
name_other: Peano Axioms
name_cn: 皮亚诺公理
name_en: Peano Axioms
kind: concept
kind_label: 数学概念
branch: foundations
branch_name: 基础、逻辑与集合
summary: 用零、后继和归纳原理公理化自然数。
summary_cn: 用零、后继和归纳原理公理化自然数。
summary_en: Peano Axioms is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- 公理
- successor 函数
- were
- parameters
- 皮亚诺公理
- first-order 皮亚诺公理
- permutation
- sub
- 集合
- elements
- identity
key_ideas: []
questions:
- 哪些命题能够被证明？
- 公理之间是否相容或独立？
section: III.67
book_page: 258
book_page_end: 259
pdf_page: 281
pdf_page_end: 282
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#a78bfa'
keywords:
- 皮亚诺公理
- Peano Axioms
- III.67
- 基础、逻辑与集合
- Foundations, Logic & Set Theory
- 公理
- successor 函数
- were
- parameters
- first-order 皮亚诺公理
- permutation
- sub
- 集合
- elements
- identity
source_synopsis_en: Peano Axioms is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 12e4d984762949fc7268c4271bb5c5d59747cae336d190c4b8e25b0d470294ef
source_character_count: null
content_path: cn/foundations/concept-peano-axioms.md
relations:
- target: branch-foundations
  type: belongs_to
  label: 归属
  note: 皮亚诺公理在本图中主要归入基础、逻辑与集合。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-field-logic-model-theory-1-languages-and-theories-60f0731
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“皮亚诺公理”显式引用“Languages and Theories（IV.23 §1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 282
  count: 1
  evidence_en:
  - to express the Peano axioms in the language of firstorder logic [IV.23 §1]. This means that we are allowed variables (that
    are interpreted as ranging over the nat-
- target: field-logic-model-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“皮亚诺公理”显式引用“逻辑与模型论（IV.23）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 282
  count: 1
  evidence_en:
  - PA for short. See model theory [IV.23] for more on some of the topics discussed in this article.
math_content_version: 0.5.0
source_catalog_id: concept-peano-axioms
definition_count: 4
theory_statement_count: 4
formula_count: 30
concept_marker_count: 11
expanded_reference_count: 2
formula_confidence:
  medium: 13
  low: 2
  high: 15
---

# 皮亚诺公理

> English: **Peano Axioms**

## 概览

用零、后继和归纳原理公理化自然数。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**基础、逻辑与集合**
- 原书位置：**III.67**
- 书中页码：**258**
- PDF 页码：**281**

## 核心问题

- 哪些命题能够被证明？
- 公理之间是否相容或独立？

## 直接联系

- **归属** → **基础、逻辑与集合**：皮亚诺公理在本图中主要归入基础、逻辑与集合。
- **书内交叉引用** → **语言与理论**：原书在“皮亚诺公理”中显式指向“语言与理论”（聚合 1 次）。
- **书内交叉引用** → **逻辑与模型论**：原书在“皮亚诺公理”中显式指向“逻辑与模型论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 皮亚诺公理：完整数学理论卡

> English: **The Peano Axioms**

## 来源与覆盖

- **原书位置:** III.67
- **数学分支:** foundations
- **定义陈述:** 4
- **理论陈述:** 4
- **公式:** 30
- **概念标记:** 11
- **显式引用:** 2

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.281-282; confidence `medium`

**中文结构化表述：** “”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Now, how can we say that there are no other natural 3, 7 4,...} numbers?

### D2. 皮亚诺公理

- **英文术语:** Peano axioms
- **证据位置:** PDF p.281-282; confidence `medium`

**中文结构化表述：** “皮亚诺公理”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Rules (i), (ii), and (iii) are called the Peano axioms for the natural numbers.

### D3. 集合

- **英文术语:** sets
- **证据位置:** PDF p.281-282; confidence `medium`

**中文结构化表述：** “集合”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that we are allowed variables (that are interpreted as ranging over the natural numbers), as well as the symbols 0 and s, logical connectives, and the like, but nothing more: so there is no “member of” symbol, and no sets are allowed.

### D4. 公理

- **英文术语:** axioms
- **证据位置:** PDF p.281-282; confidence `medium`

**中文结构化表述：** “公理”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> This whole collection of axioms is known as Peano arithmetic, or PA for short.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.281 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, s(0), s(s(0)), . . .
```

- **原始转写:** `, s(0), s(s(0)),...`
- **英文上下文:** all the numbers 0, s(0), s(s(0)),... are distinct natural
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.281 · `medium`

$$
x, s(x) \ne 0.
$$

- **原始转写:** `x, s(x) ≠0.`
- **英文上下文:** One simple way is to use the following two axioms. The first says that 0 is not a successor: The second says that distinct elements stay distinct when you take their successors:
- **转写说明:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.281 · `medium`

$$
x \text{and} y, \text{if} x \ne y, \text{then} s(x) \ne s(y).
$$

- **原始转写:** `x and y, if x ≠y, then s(x) ≠s(y).`
- **英文上下文:** The second says that distinct elements stay distinct when you take their successors: Note that this implies, for example, that s(s(s(0))) ≠ s(0), for if they were equal, then, from rule (ii), we could
- **转写说明:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.281 · `medium`

$$
s(s(s(0))) \ne
$$

- **原始转写:** `s(s(s(0))) ≠`
- **英文上下文:** Note that this implies, for example, that s(s(s(0))) ≠
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.281 · `medium`

$$
s(0)
$$

- **原始转写:** `s(0)`
- **英文上下文:** s(0), for if they were equal, then, from rule (ii), we could
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.281 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
s(s(0)) =
```

- **原始转写:** `s(s(0)) =`
- **英文上下文:** deduce that s(s(0)) = 0, contradicting rule (i).
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.281 · `low`

$$
x = 0 \text{or} x = s(0) \text{or} x = s(s(0)) \text{or} \cdot \cdot \cdot
$$

- **原始转写:** `x = 0 or x = s(0) or x = s(s(0)) or · · ·`
- **英文上下文:** numbers? One would like to say that, for every x, either 2} infinitely long statement, and those are definitely not allowed. After the failure of that very natural attempt,
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.281 · `high`

$$
s(x) \in A
$$

- **原始转写:** `s(x) ∈A`
- **英文上下文:** the following properties: 0 ∈A, and s(x) ∈A
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.282 · `high`

$$
x = y+z
$$

- **原始转写:** `x = y+z`
- **英文上下文:** “there exists z with x = y+z,” which would correspond
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.282 · `high`

$$
S = {1, 2, 3}
$$

- **原始转写:** `S = {1, 2, 3}`
- **英文上下文:** For example, if S = {1, 2, 3}, then the function a : S →S
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.282 · `high`

$$
a : S \to S
$$

- **原始转写:** `a : S →S`
- **英文上下文:** For example, if S = {1, 2, 3}, then the function a : S →S
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.282 · `medium`

$$
x \mapsto 8 -2x.
$$

- **原始转写:** `x ↦8 -2x.`
- **英文上下文:** permutation of the set of real numbers R is the function logic, as follows: From the point of view of finite group theory, the (∀m)(∃n)(∃x)
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.282 · `high`

$$
xx = m + n.
$$

- **原始转写:** `xx = m + n.`
- **英文上下文:** From the point of view of finite group theory, the (∀m)(∃n)(∃x) most important permutations to study are those of the In words, this says that for every m you can find a per-
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.282 · `medium`

$$
(\forall m)(\exists n)(\exists x)
$$

- **原始转写:** `(∀m)(∃n)(∃x)`
- **英文上下文:** x ↦8 -2x. From the point of view of finite group theory, the xx = m + n. most important permutations to study are those of the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.282 · `high`

$$
I_{n} = {1, 2,..., n}
$$

- **原始转写:** `In = {1, 2,..., n}`
- **英文上下文:** set In = {1, 2,..., n}, where n is a positive integer.
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.282 · `medium`

$$
(\forall A)
$$

- **原始转写:** `(∀A)`
- **英文上下文:** ing to write (∀A), where A ranges over all possible sub-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.282 · `high`

$$
f : I_{n} \to I_{n}
$$

- **原始转写:** `f : In →In`
- **英文上下文:** mutation f : In →In, there are n choices for f(1), then
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.282 · `medium`

$$
f(1)
$$

- **原始转写:** `f(1)`
- **英文上下文:** mutation f : In →In, there are n choices for f(1), then
- **转写说明:** fragment, residual prose, or long multi-line expression

### F19. mathematical-expression · PDF p.282 · `medium`

$$
f(2)
$$

- **原始转写:** `f(2)`
- **英文上下文:** n -1 choices for f(2) (we can choose anything differ-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.282 · `medium`

$$
f(3)
$$

- **原始转写:** `f(3)`
- **英文上下文:** ent from f(1)), then n -2 for f(3), and so on, until we
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. equation-or-identity · PDF p.282 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
S_{n} is n(n -1)(n -2) \cdot \cdot \cdot 1 = n
```

- **原始转写:** `Sn is n(n -1)(n -2) · · · 1 = n`
- **英文上下文:** have just 1 choice for f (n). Therefore the total number (iii) is not. Instead, we have to use an “axiom scheme,” which is an infinite set of axioms, one for each first- If f and g are permutations of a set S, their composi-
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.282 · `high`

$$
s \in S,
$$

- **原始转写:** `s ∈S,`
- **英文上下文:** If f and g are permutations of a set S, their composiorder statement p(x). So our version of rule (iii) is this: for each statement p(x), we have an axiom saying that and it is quite easy to see that f ◦g is also a permuta-
- **转写说明:** clean mathematical typography

### F23. equation-or-identity · PDF p.282 · `high`

$$
f ◦g(s) = f(g(s))
$$

- **原始转写:** `f ◦g(s) = f(g(s))`
- **英文上下文:** If f and g are permutations of a set S, their composiorder statement p(x). So our version of rule (iii) is this: for each statement p(x), we have an axiom saying that and it is quite easy to see that f ◦g is also a permuta-
- **转写说明:** clean mathematical typography

### F24. mathematical-expression · PDF p.282 · `medium`

$$
p(0)
$$

- **原始转写:** `p(0)`
- **英文上下文:** for each statement p(x), we have an axiom saying that and it is quite easy to see that f ◦g is also a permutation of S. It is usual to drop the “◦” symbol and write true for all x.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F25. mathematical-expression · PDF p.282 · `medium`

$$
p(x) implies p(s(x)), \text{then} p(x)
$$

- **原始转写:** `p(x) implies p(s(x)), then p(x)`
- **英文上下文:** for each statement p(x), we have an axiom saying that and it is quite easy to see that f ◦g is also a permutation of S. It is usual to drop the “◦” symbol and write true for all x.
- **转写说明:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.282 · `high`

$$
a, b \in S_{3}
$$

- **原始转写:** `a, b ∈S3`
- **英文上下文:** just fg instead of f ◦g. For example, if a, b ∈S3 are
- **转写说明:** clean mathematical typography

### F27. mathematical-expression · PDF p.282 · `high`

$$
ab \in S_{3}
$$

- **原始转写:** `ab ∈S3`
- **英文上下文:** as in the first paragraph, then ab ∈S3 sends 1 to 2, 2
- **转写说明:** clean mathematical typography

### F28. equation-or-identity · PDF p.282 · `high`

$$
ab \ne ba.
$$

- **原始转写:** `ab ̸= ba.`
- **英文上下文:** to 1, and 3 to 3, while ba sends 1 to 1, 2 to 3, and 3 to of the usual Peano axioms. For instance, there are only countably many possible formulas p(x), whereas there are uncountably many sets A. It turns out that in fact
- **转写说明:** clean mathematical typography

### F29. definition · PDF p.282 · `high`

$$
\iota : S \to S
$$

- **原始转写:** `ι : S →S`
- **英文上下文:** For any set S, the identity function ι : S →S, defined
- **转写说明:** clean mathematical typography

### F30. equation-or-identity · PDF p.282 · `high`

$$
\iota (s) = s
$$

- **原始转写:** `ι(s) = s`
- **英文上下文:** by ι(s) = s for all s ∈S, is a permutation of S; and if f
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 公理 · PDF p.281-282 · `high`

**中文导读：** 这是“皮亚诺公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Here is an axiom that expresses the principle of induction.

### T2. 理论陈述 · PDF p.281-282 · `medium`

**中文导读：** 这是“皮亚诺公理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> By this criterion, rules (i) and (ii) are fine, but rule (iii) is not.

### T3. 公理 · PDF p.281-282 · `high`

**中文导读：** 这是“皮亚诺公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Instead, we have to use an “axiom scheme,” which is an infinite set of axioms, one for each firstorder statement p(x).

### T4. 公理 · PDF p.281-282 · `high`

**中文导读：** 这是“皮亚诺公理”条目中的公理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> So our version of rule (iii) is this: for each statement p(x), we have an axiom saying that if p(0) is true, and p(x) implies p(s(x)), then p(x) is true for all x.


## 数学概念清单

- **公理 — axioms** · PDF p.281
- **successor 函数 — successor function** · PDF p.281
- **were — were** · PDF p.281
- **parameters — parameters** · PDF p.282
- **皮亚诺公理 — Peano axioms** · PDF p.282
- **first-order 皮亚诺公理 — first-order Peano axioms** · PDF p.282
- **permutation — permutation** · PDF p.282
- **sub — sub-** · PDF p.282
- **集合 — sets** · PDF p.282
- **elements — elements** · PDF p.282
- **identity — identity** · PDF p.282

## 展开的原书交叉引用

### R1. 逻辑与模型论 (IV.23)

- **对应英文:** Logic and Model Theory
- **图谱节点:** `field-logic-model-theory`
- **出现次数:** 1
- **证据 PDF 页:** 282
> 原文在 PDF 第 282 页显式引用“逻辑与模型论（IV.23）”。

### R2. Languages and Theories (IV.23 §1)

- **对应英文:** Languages and Theories
- **图谱节点:** `section-field-logic-model-theory-1-languages-and-theories-60f0731`
- **出现次数:** 1
- **证据 PDF 页:** 282
> 原文在 PDF 第 282 页显式引用“Languages and Theories（IV.23 §1）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
