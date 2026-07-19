---
id: section-field-algebraic-numbers-7-class-numbers-and-the-unique-factorization-prope-7135c62
lang: cn
name: 类数与唯一分解性质
name_other: Class Numbers and the Unique Factorization Property
name_cn: 类数与唯一分解性质
name_en: Class Numbers and the Unique Factorization Property
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“类数与唯一分解性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_cn: 本节围绕“类数与唯一分解性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。
summary_en: Within “Algebraic Numbers,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Class Numbers and the Unique Factorization Property.” It is indexed as part of Number Theory and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 理想类群
- ideal
- multiple
- principal ideal
- nonzero 理想
- cannot
- unit
- 理想的multiplication
- 非
- splits
- remains prime
- class 数
- ramifies
- prime
- 解析
- 公式
- ideal class
- respects 积
- ideal classes的multiplication
- Cohen-Lenstra heuristics
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.1 §7
book_page: 322
book_page_end: 324
pdf_page: 345
pdf_page_end: 347
author: Barry Mazur
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#facc15'
keywords:
- 类数与唯一分解性质
- Class Numbers and the Unique Factorization Property
- IV.1 §7
- 代数数论
- Algebraic Numbers
- 理想类群
- ideal
- multiple
- principal ideal
- nonzero 理想
- cannot
- unit
- 理想的multiplication
- 非
- splits
- remains prime
- class 数
- ramifies
- prime
- 解析
- 公式
- ideal class
- respects 积
- ideal classes的multiplication
- Cohen-Lenstra heuristics
source_synopsis_en: ''
outline: []
parent: field-algebraic-numbers
parent_article: field-algebraic-numbers
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: cb0172a1a67d113d0927910798ebd4723c8dbfd8ab40dac39a269cb0537f7f8d
source_character_count: 9487
content_path: cn/number-theory/section-field-algebraic-numbers-7-class-numbers-and-the-unique-factorization-prope-7135c62.md
relations:
- target: field-algebraic-numbers
  type: belongs_to
  label: 归属
  note: “类数与唯一分解性质”是“代数数论”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“类数与唯一分解性质”显式引用“Groups（I.3 §2.1）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 345
  count: 1
  evidence_en:
  - 'implies, to describe this we must use the vocabulary of ideals [III.81 §2] and groups [I.3 §2.1]. A subset I of R d is
    an ideal if it has the following closure properties:'
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“类数与唯一分解性质”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 346
  count: 1
  evidence_en:
  - can be attacked by the methods of complex analysis [I.3 §5.6]. Here is a sample of them. (i) If d > 0 is a square-free
    integer and D is either
- target: section-concept-rings-ideals-modules-2-ideals-df68032
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“类数与唯一分解性质”显式引用“Ideals（III.81 §2）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 345
  count: 1
  evidence_en:
  - 'implies, to describe this we must use the vocabulary of ideals [III.81 §2] and groups [I.3 §2.1]. A subset I of R d is
    an ideal if it has the following closure properties:'
- target: section-core-axiom-2-3-relations-a58f68b
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“类数与唯一分解性质”显式引用“Relations（I.2 §2.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 346
  count: 1
  evidence_en:
  - ideal you get the same ideal as a result. This is a natural equivalence relation [I.2 §2.3] on ideals. It is also one
    that respects products , meaning that if I and
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-numbers-7-class-numbers-and-the-unique-factorization-prope-7135c62
definition_count: 8
theory_statement_count: 8
formula_count: 19
concept_marker_count: 20
expanded_reference_count: 4
formula_confidence:
  high: 18
  low: 1
---

# 类数与唯一分解性质

> English: **Class Numbers and the Unique Factorization Property**

## 概览

本节围绕“类数与唯一分解性质”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数数论”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.1 §7**
- 书中页码：**322**
- PDF 页码：**345**
- 作者：**Barry Mazur**
- 所属文章：**代数数论** / Algebraic Numbers

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **代数数论**：“类数与唯一分解性质”是“代数数论”之下的原文章节节点。
- **书内交叉引用** → **群**：原书在“类数与唯一分解性质”中显式指向“群”（聚合 1 次）。
- **书内交叉引用** → **全纯函数**：原书在“类数与唯一分解性质”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **理想**：原书在“类数与唯一分解性质”中显式指向“理想”（聚合 1 次）。
- **书内交叉引用** → **关系**：原书在“类数与唯一分解性质”中显式指向“关系”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Class Numbers and the Unique Factorization Property：完整数学理论卡

> English: **Class Numbers and the Unique Factorization Property**

## 来源与覆盖

- **原书位置:** IV.1 §7
- **数学分支:** number-theory
- **定义陈述:** 8
- **理论陈述:** 8
- **公式:** 19
- **概念标记:** 20
- **显式引用:** 4

## 严谨定义与定义性陈述

### D1. multiple

- **英文术语:** multiple
- **证据位置:** PDF p.345-347; confidence `medium`

**中文结构化表述：** “multiple”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (The first and third properties imply together that any integer combination of α and β belongs to I.) The basic example of such an ideal is the set of all multiples of some fixed, nonzero element γ of R d, where by a multiple of γ we mean the product of γ and an element of R d.

### D2. ideal

- **英文术语:** ideal
- **证据位置:** PDF p.345-347; confidence `medium`

**中文结构化表述：** ideal 的充要条件为：every ideal in R d is principal。

**原文严谨表述：**

> The unique factorization principle is valid in R d if and only if every ideal in R d is principal.

### D3. 理想的multiplication

- **英文术语:** multiplication of ideals
- **证据位置:** PDF p.345-347; confidence `medium`

**中文结构化表述：** “理想的multiplication”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> With this new notion of multiplication of ideals we can now give the general definition of what it means for a prime number p to split or to remain prime in a ring R d, the definition we promised in section 4.

### D4. principal ideal

- **英文术语:** principal ideal
- **证据位置:** PDF p.345-347; confidence `medium`

**中文结构化表述：** “principal ideal”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Algebraic Numbers necessarily principal ideals, this is the whole point) in R d, and if neither of these is the unit ideal (1) = R d, then we say that p splits in R d.

### D5. remains prime

- **英文术语:** remains prime
- **证据位置:** PDF p.345-347; confidence `medium`

**中文结构化表述：** “remains prime”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If, on the other hand, no factorization of the ideal (p) can be made without one of the factors being the ideal (1) = R d, then we say that p remains prime in R d.

### D6. principal ideal

- **英文术语:** principal ideal
- **证据位置:** PDF p.345-347; confidence `medium`

**中文结构化表述：** “principal ideal”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> There is also a third important definition: if the principal ideal (p) can be expressed as the square of another ideal I, then we say that p ramifies in R d.

### D7. ideal classes的multiplication

- **英文术语:** multiplication of ideal classes
- **证据位置:** PDF p.345-347; confidence `medium`

**中文结构化表述：** “ideal classes的multiplication”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> (In other words, if I ′ is in the same ideal class as I and J ′ is in the same ideal class as J ′, then I ′ · J ′ is in the same ideal class as I · J.) We can therefore say what we mean by multiplication of ideal classes : to multiply two classes, pick an ideal from each, multiply those, and take the ideal class of the resulting product.

### D8. class 数

- **英文术语:** class number
- **证据位置:** PDF p.345-347; confidence `medium`

**中文结构化表述：** class 数 的充要条件为：its class number is 1。

**原文严谨表述：**

> So, the obstruction to unique factorization of R d is given by the nontriviality of the group H d; equivalently, unique factorization holds for R d if and only if its class number is 1.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.345 · `high`

$$
(1) = 1\cdot R_{d} = R_{d}.
$$

- **原始转写:** `(1) = 1·Rd = Rd.`
- **英文上下文:** laconic terminology, it can be denoted (1) = 1·Rd = Rd.
- **转写说明:** clean mathematical typography

### F2. mathematical-expression · PDF p.345 · `high`

$$
\gamma \cdot R_{d}
$$

- **原始转写:** `γ · Rd`
- **英文上下文:** in Rd is of the form γ · Rd for some number γ in Rd
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.345 · `high`

$$
\tau _{- 23}
$$

- **原始转写:** `τ-23`
- **英文上下文:** (think of τ-23 and 2, as in the previous section) such
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.345 · `high`

$$
(\gamma _{1}) \cdot (\gamma _{2})
$$

- **原始转写:** `(γ1) · (γ2)`
- **英文上下文:** is in J. The product of two principal ideals (γ1) · (γ2)
- **转写说明:** clean mathematical typography

### F5. mathematical-expression · PDF p.345 · `high`

$$
(\gamma _{1} \cdot \gamma _{2})
$$

- **原始转写:** `(γ1 · γ2)`
- **英文上下文:** is the principal ideal (γ1 · γ2) so, just as one would
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.345 · `high`

$$
(1)\cdot I = I
$$

- **原始转写:** `(1)·I = I`
- **英文上下文:** (1)·I = I; we therefore refer to the ideal (1) as the unit
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.345 · `high`

$$
\gamma \cdot R_{d}.
$$

- **原始转写:** `γ · Rd.`
- **英文上下文:** tersely as (γ), or, slightly more expressively, as γ · Rd.
- **转写说明:** clean mathematical typography

### F8. equation-or-identity · PDF p.346 · `high`

$$
(1) = R_{d},
$$

- **原始转写:** `(1) = Rd,`
- **英文上下文:** Rd, and if neither of these is the unit ideal (1) = Rd,
- **转写说明:** clean mathematical typography

### F9. equation-or-identity · PDF p.346 · `high`

$$
(1) = R_{d}
$$

- **原始转写:** `(1) = Rd`
- **英文上下文:** one of the factors being the ideal (1) = Rd, then we
- **转写说明:** clean mathematical typography

### F10. mathematical-expression · PDF p.346 · `high`

$$
I^{\\text{prime}}\cdot J^{\\text{prime}}
$$

- **原始转写:** `I′· J′`
- **英文上下文:** J′is in the same ideal class as J′, then I′· J′is in the
- **转写说明:** clean mathematical typography

### F11. inequality · PDF p.346 · `high`

$$
h_{d} \cdot \log \varepsilon _{n> 0}^{d}
$$

- **原始转写:** `hd ·log εdn>0`
- **英文上下文:** modulo 4 or not, then \sum where the integers n run through those that are relatively prime to D and the signs ± are chosen
- **转写说明:** clean mathematical typography

### F12. equation-or-identity · PDF p.346 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
w_{- 1} = 4, w_{- 3} =
```

- **原始转写:** `w-1 = 4, w-3 =`
- **英文上下文:** of roots of unity in Rd, then w-1 = 4, w-3 = 6 and
- **转写说明:** expression appears truncated

### F13. inequality · PDF p.346 · `high`

$$
|D| =_{n> 0}
$$

- **原始转写:** `|D| =n>0`
- **英文上下文:** \int n. As d tends to -∞the class number hd tends to infinity.
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.346 · `high`

$$
N(x\alpha + y\beta ) == (x\alpha \alpha \alpha ^{\\text{prime}}x +^{2} y\beta )(x\alpha + (\alpha \beta ^{\\text{prime}}+^{\\text{prime}} \alpha + y\beta ^{\\text{prime}}\beta )xy^{\\text{prime}}) + \beta \beta ^{\\text{prime}}y^{2}.
$$

- **原始转写:** `N(xα + yβ) == (xα αα′x +2 yβ)(xα+ (αβ′+′ α+ yβ′β)xy′) + ββ′y2.`
- **英文上下文:** on the elements of I, that is, We have effective lower bounds for the growth of hd the actual growth (cf. Goldfeld 1985). The effective This is a binary quadratic form in the variable coeffi-
- **转写说明:** clean mathematical typography

### F15. inequality · PDF p.347 · `high`

$$
h_{d} > C(r) \log |D|^{r}
$$

- **原始转写:** `hd > C(r) log |D|r`
- **英文上下文:** r < 1 there is a computable constant C(r) such that hd >1
- **转写说明:** clean mathematical typography

### F16. mathematical-expression · PDF p.347 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
1 -2\sqrt{}p
```

- **原始转写:** `1 -2√p`
- **英文上下文:** r < 1 there is a computable constant C(r) such that hd >1
- **转写说明:** clean mathematical typography

### F17. inequality · PDF p.347 · `high`

$$
h_{d} > 1
$$

- **原始转写:** `hd >1`
- **英文上下文:** 1 -2√p · log |D| p + 1
- **转写说明:** clean mathematical typography

### F18. mathematical-expression · PDF p.347 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
p_{p | D} + 1 \cdot \log |D|
```

- **原始转写:** `p|Dp + 1· log |D|`
- **英文上下文:** hd >1 if (D, 5077) = 1. It is a striking lacuna in our theory that, even today,
- **转写说明:** clean mathematical typography

### F19. equation-or-identity · PDF p.347 · `high`

$$
(D, 5077) = 1.
$$

- **原始转写:** `(D, 5077) = 1.`
- **英文上下文:** p + 1 p|D It is a striking lacuna in our theory that, even today, nobody knows how to prove that there are infinitely
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.345-347 · `medium`

**中文导读：** 这是“Class Numbers and the Unique Factorization Property”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> As a direct counterpart to the obstruction principle involving binary quadratic forms that was described in the previous section, we have the following obstruction principle involving ideals.

### T2. 理论陈述 · PDF p.345-347 · `medium`

**中文导读：** 这是“Class Numbers and the Unique Factorization Property”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The unique factorization principle is valid in R d if and only if every ideal in R d is principal.

### T3. 理论陈述 · PDF p.345-347 · `high`

**中文导读：** 这是“Class Numbers and the Unique Factorization Property”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The set H d of ideal classes of R d, given this operation of multiplication, forms an Abelian group, in the sense that the multiplication law we have just defined is associative and commutative, and there are inverses.

### T4. 公式性陈述 · PDF p.345-347 · `medium`

**中文导读：** 这是“Class Numbers and the Unique Factorization Property”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The identity element is the principal ideal R d itself.

### T5. 理论陈述 · PDF p.345-347 · `medium`

**中文导读：** 这是“Class Numbers and the Unique Factorization Property”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It can be shown that there are only a finite number of distinct ideal classes of R d; that is, the ideal class group H d is finite.

### T6. 公式性陈述 · PDF p.345-347 · `medium`

**中文导读：** 这是“Class Numbers and the Unique Factorization Property”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> (ii) If d < 0 we have a somewhat simpler formula: there is no fundamental unit ε d in R d to contend with, but when d = - 1 or - 3, there are more roots of unity than merely ± 1.

### T7. 公式性陈述 · PDF p.345-347 · `medium`

**中文导读：** 这是“Class Numbers and the Unique Factorization Property”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If w d denotes the number of roots of unity in R d, then w - 1 = 4, w - 3 = 6 and otherwise w d = 2, and then one has a formula of the following type: ∑ h d ± 1 ∫ n. | D | = w d n> 0 As d tends to -∞ the class number h d tends to infinity.

### T8. 猜想 · PDF p.345-347 · `high`

**中文导读：** 这是“Class Numbers and the Unique Factorization Property”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Our expectations are even more precise than that, thanks to Henri Cohen and Hendrik Lenstra, who make use of certain probabilistic expectations (now known as the Cohen-Lenstra heuristics) to conjecture that the density of positive fundamental discriminants of class number 1 among all positive fundamental discriminants is 0.


## 数学概念清单

- **理想类群 — ideal class group** · PDF p.345
- **ideal — ideal** · PDF p.345
- **multiple — multiple** · PDF p.345
- **principal ideal — principal ideal** · PDF p.345
- **nonzero 理想 — nonzero ideals** · PDF p.345
- **cannot — cannot** · PDF p.345
- **unit — the unit** · PDF p.345
- **理想的multiplication — multiplication of ideals** · PDF p.345
- **非 — not** · PDF p.345
- **splits — splits** · PDF p.346
- **remains prime — remains prime** · PDF p.346
- **class 数 — class number** · PDF p.346
- **ramifies — ramifies** · PDF p.346
- **prime — prime** · PDF p.346
- **解析 — analytic** · PDF p.346
- **公式 — formulas** · PDF p.346
- **ideal class — ideal class** · PDF p.346
- **respects 积 — respects products** · PDF p.346
- **ideal classes的multiplication — multiplication of ideal classes** · PDF p.346
- **Cohen-Lenstra heuristics — Cohen-Lenstra heuristics** · PDF p.347

## 展开的原书交叉引用

### R1. Relations (I.2 §2.3)

- **对应英文:** Relations
- **图谱节点:** `section-core-axiom-2-3-relations-a58f68b`
- **出现次数:** 1
- **证据 PDF 页:** 346
> 原文在 PDF 第 346 页显式引用“Relations（I.2 §2.3）”。

### R2. Groups (I.3 §2.1)

- **对应英文:** Groups
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-2-1-groups-0aca589`
- **出现次数:** 1
- **证据 PDF 页:** 345
> 原文在 PDF 第 345 页显式引用“Groups（I.3 §2.1）”。

### R3. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 346
> 原文在 PDF 第 346 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R4. Ideals (III.81 §2)

- **对应英文:** Ideals
- **图谱节点:** `section-concept-rings-ideals-modules-2-ideals-df68032`
- **出现次数:** 1
- **证据 PDF 页:** 345
> 原文在 PDF 第 345 页显式引用“Ideals（III.81 §2）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
