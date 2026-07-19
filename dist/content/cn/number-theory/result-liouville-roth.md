---
id: result-liouville-roth
lang: cn
name: 刘维尔定理与 Roth 定理
name_other: Liouville's Theorem and Roth's Theorem
name_cn: 刘维尔定理与 Roth 定理
name_en: Liouville's Theorem and Roth's Theorem
kind: theorem
kind_label: 定理
branch: number-theory
branch_name: 数论
summary: 限制代数无理数被有理数逼近的精度，并由此构造或识别超越数。
summary_cn: 限制代数无理数被有理数逼近的精度，并由此构造或识别超越数。
summary_en: This result entry situates Liouville's Theorem and Roth's Theorem in its mathematical setting. It records whether
  the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects:
- 如何 close
- rigidity 定理
- Liouville’s
- flat metric
- 定理
- Roth’s 定理
- 格
- every
- See
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
section: V.22
book_page: 710
book_page_end: 711
pdf_page: 733
pdf_page_end: 734
author: null
status: 已证明
status_cn: 已证明
status_en: Proved
level: 3
value: 5.5
color: '#facc15'
keywords:
- 刘维尔定理与 Roth 定理
- Liouville's Theorem and Roth's Theorem
- V.22
- 数论
- Number Theory
- 如何 close
- rigidity 定理
- Liouville’s
- flat metric
- 定理
- Roth’s 定理
- 格
- every
- See
source_synopsis_en: This result entry situates Liouville's Theorem and Roth's Theorem in its mathematical setting. It records
  whether the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 809369a06d4dc81077b13f756ab2958af13129c0cd5d8ddea8b0102d18e2a958
source_character_count: null
content_path: cn/number-theory/result-liouville-roth.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: 刘维尔定理与 Roth 定理主要属于数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-algebraic-numbers
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-irrational-transcendental
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-number-fields
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: result-mordell
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“刘维尔定理与 Roth 定理”显式引用“曲线上的有理点与 Mordell 猜想（V.29）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 734
  count: 1
  evidence_en:
  - See rational points on curves and the mordell conjecture [V.29] V.23
math_content_version: 0.5.0
source_catalog_id: result-liouville-roth
definition_count: 2
theory_statement_count: 12
formula_count: 32
concept_marker_count: 9
expanded_reference_count: 1
formula_confidence:
  high: 20
  low: 8
  medium: 4
---

# 刘维尔定理与 Roth 定理

> English: **Liouville's Theorem and Roth's Theorem**

## 概览

限制代数无理数被有理数逼近的精度，并由此构造或识别超越数。

## 知识地图坐标

- 类型：**定理**
- 分支：**数论**
- 原书位置：**V.22**
- 书中页码：**710**
- PDF 页码：**733**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 直接联系

- **归属** → **数论**：刘维尔定理与 Roth 定理主要属于数论。
- **定理/问题涉及** → **代数数论**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **无理数与超越数**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **数域**：该定理、猜想或问题直接涉及这一对象或分支。
- **书内交叉引用** → **曲线上的有理点与 Mordell 猜想**：原书在“刘维尔定理与 Roth 定理”中显式指向“曲线上的有理点与 Mordell 猜想”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 刘维尔定理与 Roth 定理：完整数学理论卡

> English: **Liouville’s Theorem and Roth’s Theorem**

## 来源与覆盖

- **原书位置:** V.22
- **数学分支:** number-theory
- **定义陈述:** 2
- **理论陈述:** 12
- **公式:** 32
- **概念标记:** 9
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. Definition 1

- **英文术语:** Definition 1
- **证据位置:** PDF p.733-734; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that there √ is no pair of integers p and q such that 2 = p/q, or equivalently that the equation p 2 = 2 q 2 has no integer solutions apart from the trivial solution p = q = 0.

### D2. every

- **英文术语:** every
- **证据位置:** PDF p.733-734; confidence `medium`

**中文结构化表述：** “every”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It is not immediately obvious what this question means, since every irrational number can be approximated as closely as you like by rational numbers. √ 2 begins For example, the decimal expansion of √ 2 is within 1 / 100 000 1.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.733 · `high`

$$
2 = p/q
$$

- **原始转写:** `2 = p/q`
- **英文上下文:** √ is no pair of integers p and q such that equivalently that the equation p2= 2q2has no integer solutions apart from the trivial solution p = q = 0. The
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.733 · `high`

$$
p^{2} = 2q^{2}
$$

- **原始转写:** `p2= 2q2`
- **英文上下文:** equivalently that the equation p2= 2q2has no integer
- **转写说明:** clean mathematical typography

### F3. equation-or-identity · PDF p.733 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p = q =
```

- **原始转写:** `p = q =`
- **英文上下文:** solutions apart from the trivial solution p = q = 0. The
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.733 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{3} + x -
```

- **原始转写:** `x3+ x -`
- **英文上下文:** since x3+ x -1 is negative when x = 0 and positive
- **转写说明:** expression appears truncated

### F5. inequality · PDF p.733 · `high`

$$
p/q <
$$

- **原始转写:** `p/q <`
- **英文上下文:** integer such that p/q <
- **转写说明:** clean mathematical typography

### F6. mathematical-expression · PDF p.733 · `medium`

$$
1/q
$$

- **原始转写:** `1/q`
- **英文上下文:** integer such that p/q < √ 2. In other words, if we want an approximation
- **转写说明:** fragment, residual prose, or long multi-line expression

### F7. inequality · PDF p.733 · `high`

$$
2 = m+\beta, \text{then} |2\alpha =- n\beta | \le -m1/N+\gamma.
$$

- **原始转写:** `2 = m+β, then |2α =- nβ| ⩽-m1/N+γ.`
- **英文上下文:** √ 2 = n+α and s Thus, if we set γ = α-β, we have (s-r) and |γ| ⩽1/N. If we now let q = s -r and p = n -m,
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.733 · `high`

$$
2 = n+\alpha \text{and} s
$$

- **原始转写:** `2 = n+α and s`
- **英文上下文:** √ 2 = m+β, then |α-β| ⩽1/N. write r
- **转写说明:** clean mathematical typography

### F9. inequality · PDF p.733 · `high`

$$
\text{and} |\gamma | \le 1/N (s-r)
$$

- **原始转写:** `and |γ| ⩽1/N (s-r)`
- **英文上下文:** √ 2 = n-m+γ 2 -p/q| ⩽1/qN. Since then
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.733 · `high`

$$
\gamma = \alpha -\beta
$$

- **原始转写:** `γ = α-β`
- **英文上下文:** √ 2 = n-m+γ 2 -p/q| ⩽1/qN. Since then
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.733 · `high`

$$
2 = p/q + \gamma /q, so | q = s -r \text{and} p = n -m,
$$

- **原始转写:** `2 = p/q + γ/q, so | q = s -r and p = n -m,`
- **英文上下文:** √ 2 = n-m+γ 2 -p/q| ⩽1/qN. Since then
- **转写说明:** clean mathematical typography

### F12. inequality · PDF p.733 · `high`

$$
2 -p/q| \le 1/qN
$$

- **原始转写:** `2 -p/q| ⩽1/qN`
- **英文上下文:** √ 2 = p/q + γ/q, so | then N ⩾q, 1/qN ⩽1/q2, so for at least some positive
- **转写说明:** clean mathematical typography

### F13. inequality · PDF p.733 · `high`

$$
/qN \le 1/q^{2}
$$

- **原始转写:** `/qN ⩽1/q2`
- **英文上下文:** N ⩾q, 1/qN ⩽1/q2, so for at least some positive
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.734 · `high`

$$
|p^{2} -2q^{2}| \ge
$$

- **原始转写:** `|p2-2q2| ⩾`
- **英文上下文:** tinct positive integers, which implies that |p2-2q2| ⩾
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.734 · `high`

$$
2|(p+q 2) \ge
$$

- **原始转写:** `2|(p+q2) ⩾`
- **英文上下文:** √ 1. On factorizing, we deduce that |p-q 1. We can now divide through by q2and obtain the A typical rigidity theorem is a statement that some class
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.734 · `medium`

$$
|p-q
$$

- **原始转写:** `|p-q`
- **英文上下文:** 1. On factorizing, we deduce that |p-q
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. inequality · PDF p.734 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2) \ge 1/q^{2}
```

- **原始转写:** `2) ⩾1/q2`
- **英文上下文:** √ of objects is much smaller than one might expect. To inequality |p/q - make this notion clear, let us look at some examples of
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. inequality · PDF p.734 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
2|(p/q +
```

- **原始转写:** `2|(p/q +`
- **英文上下文:** √ of objects is much smaller than one might expect. To inequality |p/q - make this notion clear, let us look at some examples of
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. mathematical-expression · PDF p.734 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|p/q -
```

- **原始转写:** `|p/q -`
- **英文上下文:** 2) ⩾1/q2. We may 2|(p/q + make this notion clear, let us look at some examples of as well assume that p/q is less than 2, since other-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F20. inequality · PDF p.734 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p/q|p/q + -
```

- **原始转写:** `p/q|p/q + -`
- **英文上下文:** spaces of a certain type would in general be large. 2 is less than 4, so the inequality implies that cannot achieve an accuracy better than 1/4q2. A generalization of this argument proves Liouville’s
- **转写说明:** expression appears truncated

### F21. inequality · PDF p.734 · `high`

$$
2| \ge 1/4q^{2}
$$

- **原始转写:** `2| ⩾1/4q2`
- **英文上下文:** 2| ⩾1/4q2. Thus, with a denominator of q we
- **转写说明:** clean mathematical typography

### F22. mathematical-expression · PDF p.734 · `high`

$$
/4q^{2}.
$$

- **原始转写:** `/4q2.`
- **英文上下文:** cannot achieve an accuracy better than 1/4q2.
- **转写说明:** clean mathematical typography

### F23. mathematical-expression · PDF p.734 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|p/q -x|
```

- **原始转写:** `|p/q -x|`
- **英文上下文:** degree d and p and q are integers, then |p/q -x| can-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F24. equation-or-identity · PDF p.734 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} -2 =
```

- **原始转写:** `x2-2 =`
- **英文上下文:** x2-2 = 0 and we can set d = 2. However, from
- **转写说明:** expression appears truncated

### F25. mathematical-expression · PDF p.734 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
than 1/q |_{3}p/q. -
```

- **原始转写:** `than 1/q |3p/q. -`
- **英文上下文:** shall consider flat metrics on a torus. We shall consider 2| cannot be substantially smaller shall discuss occur in higher dimensions as well. Roth’s theorem, proved in 1955, is the astonishing
- **转写说明:** expression appears truncated

### F26. definition · PDF p.734 · `high`

$$
\mathbb{R}^{2}/A(\mathbb{Z}^{2})
$$

- **原始转写:** `R2/A(Z2)`
- **英文上下文:** it to Z2, and then define the torus as R2/A(Z2), which
- **转写说明:** clean mathematical typography

### F27. definition · PDF p.734 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
r and x.)
```

- **原始转写:** `r and x.)`
- **英文上下文:** open problem to understand something about how c it to Z2, and then define the torus as R2/A(Z2), which gives rise to another metric. A natural question to ask To see why this is a much deeper result than Liou-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F28. mathematical-expression · PDF p.734 · `high`

$$
1/q^{3}
$$

- **原始转写:** `1/q3`
- **英文上下文:** 1/q3is the simple fact that p3and 2q3are distinct inte-
- **转写说明:** clean mathematical typography

### F29. definition · PDF p.734 · `high`

$$
(_{2}\mathbb{R}).
$$

- **原始转写:** `2(R).`
- **英文上下文:** linear maps is called SL2(R).
- **转写说明:** clean mathematical typography

### F30. mathematical-expression · PDF p.734 · `high`

$$
A(\mathbb{Z}^{2})
$$

- **原始转写:** `A(Z2)`
- **英文上下文:** and therefore A(Z2) gives rise to the same metric as
- **转写说明:** clean mathematical typography

### F31. definition · PDF p.734 · `high`

$$
(_{2}\mathbb{Z}),
$$

- **原始转写:** `2(Z),`
- **英文上下文:** of all these maps is called SL2(Z). If A belongs to SL2(Z),
- **转写说明:** clean mathematical typography

### F32. definition · PDF p.734 · `high`

$$
(_{2}\mathbb{Z})
$$

- **原始转写:** `2(Z)`
- **英文上下文:** of all these maps is called SL2(Z). If A belongs to SL2(Z),
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 定理 · PDF p.733-734 · `high`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Roth’s Theorem One of the most famous theorems in mathematics is the √ statement that 2 is irrational.

### T2. 定理 · PDF p.733-734 · `high`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mostow’s Strong Rigidity Theorem integers q we can achieve an accuracy of 1 /q 2 using a denominator of q.

### T3. 理论陈述 · PDF p.733-734 · `medium`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A different argument shows that we cannot do substantially better than this.

### T4. 理论陈述 · PDF p.733-734 · `medium`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since tinct positive integers, which implies that | p 2 - 2 q 2 | ⩾ √ √ 1.

### T5. 理论陈述 · PDF p.733-734 · `medium`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> But then wise it is not a good approximation to √ 2 is less than 4, so the inequality implies that p/q + √ 2 | ⩾ 1 / 4 q 2.

### T6. 定理 · PDF p.733-734 · `high`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A generalization of this argument proves Liouville’s theorem : if x is an irrational root of a polynomial of degree d and p and q are integers, then | p/q - x | can- √ not be substantially smaller than 1 /q d.

### T7. 定理 · PDF p.733-734 · `high`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, from Liouville’s theorem we know many similar facts, such √ 3 2 | cannot be substantially smaller as that | p/q - than 1 /q 3.

### T8. 定理 · PDF p.733-734 · `high`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Roth’s theorem, proved in 1955, is the astonishing assertion that the power d that appears in Liouville’s theorem can be improved—almost as far as 2.

### T9. 定理 · PDF p.733-734 · `high`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It is a major open problem to understand something about how c depends on r and x.) To see why this is a much deeper result than Liou- √ 3 ville’s theorem, consider the example of 2.

### T10. 定理 · PDF p.733-734 · `high`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In order to prove a substantially better result such as Roth’s theorem, one must show much more: that p 3 and 2 q 3 differ by an amount that grows as p and q grow.

### T11. 定理 · PDF p.733-734 · `high`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, if one wishes to prove Roth’s theorem when r = 5 2, it is necessary to show that p 3 and 2 q 3 must always differ by an amount comparable to or greater than √ p, and it is far from obvious why this should be so.

### T12. 猜想 · PDF p.733-734 · `high`

**中文导读：** 这是“刘维尔定理与 Roth 定理”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The Mordell Conjecture See rational points on curves and the mordell conjecture [V.29] V.23 Mostow’s Strong Rigidity


## 数学概念清单

- **如何 close — how close** · PDF p.733
- **rigidity 定理 — rigidity theorem** · PDF p.734
- **Liouville’s — Liouville’s** · PDF p.734
- **flat metric — flat metric** · PDF p.734
- **定理 — theorem** · PDF p.734
- **Roth’s 定理 — Roth’s theorem** · PDF p.734
- **格 — lattice** · PDF p.734
- **every — every** · PDF p.734
- **See — See** · PDF p.734

## 展开的原书交叉引用

### R1. 曲线上的有理点与 Mordell 猜想 (V.29)

- **对应英文:** Rational Points on Curves and the Mordell Conjecture
- **图谱节点:** `result-mordell`
- **出现次数:** 1
- **证据 PDF 页:** 734
> 原文在 PDF 第 734 页显式引用“曲线上的有理点与 Mordell 猜想（V.29）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
