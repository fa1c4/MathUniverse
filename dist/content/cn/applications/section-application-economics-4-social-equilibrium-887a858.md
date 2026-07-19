---
id: section-application-economics-4-social-equilibrium-887a858
lang: cn
name: 社会均衡
name_other: Social Equilibrium
name_cn: 社会均衡
name_en: Social Equilibrium
kind: section
kind_label: 原文章节
branch: applications
branch_name: 跨学科应用
summary: 本节围绕“社会均衡”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与经济推理”以及跨学科应用知识体系中的位置。
summary_cn: 本节围绕“社会均衡”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与经济推理”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Economic Reasoning,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Social Equilibrium.” It is indexed as part of Applications & Interdisciplinary Mathematics
  and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- be
- tef
- equilibrium
- 社会均衡
- quasi-concave
- private
- goods
- public goods
- mar
- ket equilibrium
- 非
key_ideas: []
questions:
- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？
section: VII.8 §4
book_page: 899
book_page_end: 901
pdf_page: 922
pdf_page_end: 924
author: Partha Dasgupta
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 社会均衡
- Social Equilibrium
- VII.8 §4
- 数学与经济推理
- Mathematics and Economic Reasoning
- be
- tef
- equilibrium
- quasi-concave
- private
- goods
- public goods
- mar
- ket equilibrium
- 非
source_synopsis_en: ''
outline: []
parent: application-economics
parent_article: application-economics
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 680054b098ee80094786f8b28397b20a788e88f643d8fdd45b9d70c474c5226e
source_character_count: 9972
content_path: cn/applications/section-application-economics-4-social-equilibrium-887a858.md
relations:
- target: application-economics
  type: belongs_to
  label: 归属
  note: “社会均衡”是“数学与经济推理”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-result-fixed-point-2-brouwer-s-fixed-point-theorem-db5a451
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“社会均衡”显式引用“Brouwer’s Fixed Point Theorem（V.11 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 924
  count: 1
  evidence_en:
  - forward use of the kakutani fixed point theorem [V.11 §2], which is itself a generalization of Brouwer’s fixed point theorem.
    Alternative sets of sufficient con-
math_content_version: 0.5.0
source_catalog_id: section-application-economics-4-social-equilibrium-887a858
definition_count: 6
theory_statement_count: 2
formula_count: 15
concept_marker_count: 11
expanded_reference_count: 1
formula_confidence:
  high: 7
  low: 7
  medium: 1
---

# 社会均衡

> English: **Social Equilibrium**

## 概览

本节围绕“社会均衡”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与经济推理”以及跨学科应用知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**跨学科应用**
- 原书位置：**VII.8 §4**
- 书中页码：**899**
- PDF 页码：**922**
- 作者：**Partha Dasgupta**
- 所属文章：**数学与经济推理** / Mathematics and Economic Reasoning

## 核心问题

- 现实系统如何建模？
- 模型的假设和误差是什么？
- 数学结构如何产生可操作结论？

## 直接联系

- **归属** → **数学与经济推理**：“社会均衡”是“数学与经济推理”之下的原文章节节点。
- **书内交叉引用** → **布劳威尔不动点定理**：原书在“社会均衡”中显式指向“布劳威尔不动点定理”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Social Equilibrium：完整数学理论卡

> English: **Social Equilibrium**

## 来源与覆盖

- **原书位置:** VII.8 §4
- **数学分支:** applications
- **定义陈述:** 6
- **理论陈述:** 2
- **公式:** 15
- **概念标记:** 11
- **显式引用:** 1

## 严谨定义与定义性陈述

### D1. 非

- **英文术语:** not
- **证据位置:** PDF p.922-924; confidence `medium`

**中文结构化表述：** “非”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> To save space, we shall denote this sequence, which consists of every household’s consumption vector except h ’s, by X - h.

### D2. 社会均衡

- **英文术语:** social equilibrium
- **证据位置:** PDF p.922-924; confidence `medium`

**中文结构化表述：** “社会均衡”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> We call any such state of affairs a social equilibrium.

### D3. 社会均衡

- **英文术语:** social equilibrium
- **证据位置:** PDF p.922-924; confidence `high`

**中文结构化表述：** 当满足以下条件时，称该对象为“社会均衡”：, for every h, the choice X ∗ h of household h maximizes the well-being W h (X h) over all choices of X h in its feasible set F h (X ∗ - h) 。

**原文严谨表述：**

> Formally, a sequence (X ∗ 1,..., X ∗ H) of household choices is called a social equilibrium if, for every h, the choice X ∗ h of household h maximizes the well-being W h (X h) over all choices of X h in its feasible set F h (X ∗ - h).

### D4. quasi-concave

- **英文术语:** quasi-concave
- **证据位置:** PDF p.922-924; confidence `medium`

**中文结构化表述：** “quasi-concave”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Assume that each well-being function W h is continuous and quasi-concave (which means that for any potentially feasible choice X ′ h in J h, the set of X h in J h for which W h (X h) is greater than or equal to W h (X ′ h) is convex).

### D5. 社会均衡

- **英文术语:** social equilibrium
- **证据位置:** PDF p.922-924; confidence `high`

**中文结构化表述：** 原文将该对象命名为“社会均衡”；严格条件见英文陈述。

**原文严谨表述：**

> In Becky’s world, a social equilibrium is called a market equilibrium.

### D6. 社会均衡

- **英文术语:** social equilibrium
- **证据位置:** PDF p.922-924; confidence `medium`

**中文结构化表述：** “社会均衡”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> Moreover, except for the most artificial examples, social equilibrium is not unique—which means that a study of equilibria per se leaves open the question of which social equilibrium we should expect to observe.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.922 · `high`

$$
Y_{i}(j)
$$

- **原始转写:** `Yi(j)`
- **英文上下文:** Social Equilibrium Yi. (Thus, X(j) =
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.922 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
Y_{i}. (Thus, X(j) =
```

- **原始转写:** `Yi. (Thus, X(j) =`
- **英文上下文:** tionships explain why Becky’s father’s skills as a lawyer Social Equilibrium Yi(j) is the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F3. mathematical-expression · PDF p.923 · `high`

$$
W_{h}(X_{h})
$$

- **原始转写:** `Wh(Xh)`
- **英文上下文:** and let Wh(Xh) be h’s well-being.
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.923 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(X_{1}, . . . ,
```

- **原始转写:** `(X1,...,`
- **英文上下文:** holds. That is, it is a function of the sequence (X1,...,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F5. mathematical-expression · PDF p.923 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
X_{h - 1} ,X_{h + 1} , . . . ,X_{H} )
```

- **原始转写:** `Xh-1,Xh+1,...,XH)`
- **英文上下文:** that Fh depends on the consumptions of other households. That is, it is a function of the sequence (X1,..., this sequence, which consists of every household’s consumption vector except h’s, by X-h. Formally, Fh
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.923 · `high`

$$
F_{h}(X_{- h} )
$$

- **原始转写:** `Fh(X-h)`
- **英文上下文:** sumption Xh from its feasible set Fh(X-h) in such a
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.923 · `high`

$$
F_{h}(X_{- h} ).
$$

- **原始转写:** `Fh(X-h).`
- **英文上下文:** way as to maximize its well-being Wh(Xh). The optimum choice depends on h’s beliefs about X-h and the Meanwhile, all other households are making similar calculations. How can we unravel the feedbacks?
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.923 · `medium`

$$
(X\frac{\ast}{1},..., X\frac{\ast}{H})
$$

- **原始转写:** `(X1∗,..., XH∗)`
- **英文上下文:** that give rise to those very feedbacks. We call any such state of affairs a social equilibrium. Formally, a a social equilibrium if, for every h, the choice X∗ hof
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.923 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
F_{h}(X^{\ast}
```

- **原始转写:** `Fh(X∗`
- **英文上下文:** choices of Xh in its feasible set Fh(X∗
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F10. mathematical-expression · PDF p.923 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
)_{- h}.
```

- **原始转写:** `-h).`
- **英文上下文:** household h maximizes the well-being Wh(Xh) over all choices of Xh in its feasible set Fh(X∗
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F11. mathematical-expression · PDF p.924 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
W_{h}(X^{′}
```

- **原始转写:** `Wh(X′`
- **英文上下文:** equilibria here. of Xh in Jh for which Wh(Xh) is greater than or equal to h) is convex). Assume also that for every household h, the feasible set Fh (recall that this is a subset
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. inequality · PDF p.924 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
P^{\ast} (\ge 0
```

- **原始转写:** `P∗(⩾0`
- **英文上下文:** tor P∗(⩾0) and a consumption vector X∗
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.924 · `high`

$$
maximizes_{h} W_{h}(X_{h})
$$

- **原始转写:** `hmaximizes Wh(Xh)`
- **英文上下文:** ety the law has that same property, as has the state: not household h, such that X∗ only is consumption not rivalrous, but in addition, no to the budget constraint P∗· (Xh -Mh) ⩽0, and such
- **转写说明:** clean mathematical typography

### F14. inequality · PDF p.924 · `high`

$$
P^{\ast} \cdot (X_{h} -M_{h}) \le
$$

- **原始转写:** `P∗· (Xh -Mh) ⩽`
- **英文上下文:** to the budget constraint P∗· (Xh -Mh) ⩽0, and such
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.924 · `high`

$$
(X_{h} -M_{h}) \le 0
$$

- **原始转写:** `(Xh -Mh) ⩽0`
- **英文上下文:** of the entire amount available in the economy. Public holds are feasible (i.e., goods are goods of this second kind. One models the equilibria are social equilibria, in the sense in which we
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.922-924 · `medium`

**中文导读：** 这是“Social Equilibrium”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In fact, it was a firm belief that lawyers would continue to prove valuable in the United States that encouraged Becky’s father to be a lawyer.

### T2. 定理 · PDF p.922-924 · `high`

**中文导读：** 这是“Social Equilibrium”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The proof that under the above conditions a social equilibrium always exists is a relatively straightforward use of the kakutani fixed point theorem [V.11 §2], which is itself a generalization of Brouwer’s fixed point theorem.


## 数学概念清单

- **be — be** · PDF p.923
- **tef — tef** · PDF p.923
- **equilibrium — equilibrium** · PDF p.923
- **社会均衡 — social equilibrium** · PDF p.923
- **quasi-concave — quasi-concave** · PDF p.924
- **private — private** · PDF p.924
- **goods — goods** · PDF p.924
- **public goods — public goods** · PDF p.924
- **mar — mar-** · PDF p.924
- **ket equilibrium — ket equilibrium** · PDF p.924
- **非 — not** · PDF p.924

## 展开的原书交叉引用

### R1. Brouwer’s Fixed Point Theorem (V.11 §2)

- **对应英文:** Brouwer’s Fixed Point Theorem
- **图谱节点:** `section-result-fixed-point-2-brouwer-s-fixed-point-theorem-db5a451`
- **出现次数:** 1
- **证据 PDF 页:** 924
> 原文在 PDF 第 924 页显式引用“Brouwer’s Fixed Point Theorem（V.11 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
