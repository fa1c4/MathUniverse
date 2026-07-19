---
id: concept-modular-arithmetic
lang: cn
name: 模算术
name_other: Modular Arithmetic
name_cn: 模算术
name_en: Modular Arithmetic
kind: concept
kind_label: 数学概念
branch: number-theory
branch_name: 数论
summary: 只保留除以某个整数后的余数进行运算。
summary_cn: 只保留除以某个整数后的余数进行运算。
summary_en: Modular Arithmetic is presented as a central concept associated with Number Theory. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- residue
- 是
- cance
- lation law
- Fermat’s little theo
- rem
- Euler’s 定理
- coprime
- Euler’s
- totient 函数
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
section: III.58
book_page: 249
book_page_end: 250
pdf_page: 272
pdf_page_end: 273
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#facc15'
keywords:
- 模算术
- Modular Arithmetic
- III.58
- 数论
- Number Theory
- Ben Green
- residue
- 是
- cance
- lation law
- Fermat’s little theo
- rem
- Euler’s 定理
- coprime
- Euler’s
- totient 函数
source_synopsis_en: Modular Arithmetic is presented as a central concept associated with Number Theory. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: abca8b83787e4f350c6592d2d182fe309bbe4e734d3884fe868bd8e1c3ba25b7
source_character_count: null
content_path: cn/number-theory/concept-modular-arithmetic.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: 模算术在本图中主要归入数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-computational-number-theory
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“模算术”显式引用“计算数论（IV.3）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 273
  count: 1
  evidence_en:
  - ics and cryptography [VII.7], computational number theory [IV.3], and the weil conjectures [V.35]. The final question
    from above—whether n 7 - 77 is
- target: application-cryptography
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“模算术”显式引用“数学与密码学（VII.7）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 273
  count: 1
  evidence_en:
  - cussion of the Fermat-Euler theorem, see mathematics and cryptography [VII.7], computational number theory [IV.3], and
    the weil conjectures [V.35].
- target: result-weil
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“模算术”显式引用“Weil 猜想（V.35）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 273
  count: 1
  evidence_en:
  - ics and cryptography [VII.7], computational number theory [IV.3], and the weil conjectures [V.35]. The final question
    from above—whether n 7 - 77 is
math_content_version: 0.5.0
source_catalog_id: concept-modular-arithmetic
definition_count: 7
theory_statement_count: 9
formula_count: 24
concept_marker_count: 11
expanded_reference_count: 3
formula_confidence:
  high: 10
  low: 4
  medium: 10
---

# 模算术

> English: **Modular Arithmetic**

## 概览

只保留除以某个整数后的余数进行运算。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**数论**
- 原书位置：**III.58**
- 书中页码：**249**
- PDF 页码：**272**
- 作者：**Ben Green**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 直接联系

- **归属** → **数论**：模算术在本图中主要归入数论。
- **书内交叉引用** → **计算数论**：原书在“模算术”中显式指向“计算数论”（聚合 1 次）。
- **书内交叉引用** → **数学与密码学**：原书在“模算术”中显式指向“数学与密码学”（聚合 1 次）。
- **书内交叉引用** → **Weil 猜想**：原书在“模算术”中显式指向“Weil 猜想”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 模算术：完整数学理论卡

> English: **Modular Arithmetic**

## 来源与覆盖

- **原书位置:** III.58
- **数学分支:** number-theory
- **定义陈述:** 7
- **理论陈述:** 9
- **公式:** 24
- **概念标记:** 11
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. rem

- **英文术语:** rem
- **证据位置:** PDF p.272-273; confidence `medium`

**中文结构化表述：** “rem”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> If two numbers (like n and r) leave the same remainder on division by 10, then we say that they are congruent modulo 10 and write n ≡ r mod 10.

### D2. rem

- **英文术语:** rem
- **证据位置:** PDF p.272-273; confidence `medium`

**中文结构化表述：** “rem”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Everything we have just said applies equally well if we replace 10 by an arbitrary modulus m : if n and r leave the same remainder on division by m, then we say that n and r are congruent modulo m and we write n ≡ r mod m.

### D3. 是

- **英文术语:** is
- **证据位置:** PDF p.272-273; confidence `medium`

**中文结构化表述：** “是”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This means that N = a d 10 d + a d - 1 10 d - 1 + · · · + a 1 10 + a 0.

### D4. 是

- **英文术语:** is
- **证据位置:** PDF p.272-273; confidence `medium`

**中文结构化表述：** “是”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> That would mean that n 2 ≡ 5 mod 8, but this is never the case.

### D5. Definition 5

- **英文术语:** Definition 5
- **证据位置:** PDF p.272-273; confidence `medium`

**中文结构化表述：** “”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> To say that ac ≡ bc mod m means that m divides ac - bc = (a - b) × c.

### D6. 是

- **英文术语:** is
- **证据位置:** PDF p.272-273; confidence `medium`

**中文结构化表述：** “是”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> But this clearly does not mean that m divides a - b, since m could divide c (or at least have a common factor with it).

### D7. coprime

- **英文术语:** coprime to
- **证据位置:** PDF p.272-273; confidence `medium`

**中文结构化表述：** “coprime”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> It states that if m is a positive integer and a is another positive integer that is coprime to m (this means that a and m have no common factor), then a φ(m) ≡ 1 mod m.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.272 · `high`

$$
n^{2} === ( 100 1010(q10q +^{2}q+ r)_{2} 20+^{2} 2qrqr) + + r^{2} r_{2}.
$$

- **原始转写:** `n2=== (100 1010(q10q +2q+ r)2 20+2 2qrqr) + + r2 r2.`
- **英文上下文:** is precisely one value of r between 0 and m -1 such 1, 4, 9, 6, 5, 6, 9, 4, 1, 0, 1, 4, 9, 6, 5, 6,..., N = ad10d+ ad-110d-1+ · · · + a110 + a0. N ≡ad + ad-1 + · · · + a1 + a0 mod 9.
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.272 · `high`

$$
N = a_{d}10^{d} + a_{d - 1} 10^{d - 1} + \cdot \cdot \cdot + a_{1}10 + a_{0}.
$$

- **原始转写:** `N = ad10d+ ad-110d-1+ · · · + a110 + a0.`
- **英文上下文:** = 100q2+ 20qr + r2 = 10(10q2+ 2qr) + r2. N ≡ad + ad-1 + · · · + a1 + a0 mod 9.
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.272 · `high`

$$
N \equiv a_{d} + a_{d - 1} + \cdot \cdot \cdot + a_{1} + a_{0} \operatorname{mod} 9.
$$

- **原始转写:** `N ≡ad + ad-1 + · · · + a1 + a0 mod 9.`
- **英文上下文:** = 10(10q2+ 2qr) + r2. N = ad10d+ ad-110d-1+ · · · + a110 + a0.
- **转写说明:** clean mathematical typography

### F4. equation-or-identity · PDF p.272 · `low`

$$
N = 9 \times
$$

- **原始转写:** `N = 9 ×`
- **英文上下文:** by 9. So N is a multiple of 9 (in fact N = 9 × 48 705).
- **转写说明:** expression appears truncated

### F5. mathematical-expression · PDF p.273 · `medium`

$$
n \equiv r
$$

- **原始转写:** `n ≡r`
- **英文上下文:** mod m. This number r is often called the least residue or simply the residue of n to the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.273 · `high`

$$
a^{p - 1} (p -1)! \equiv (p -1)! \operatorname{mod} p.
$$

- **原始转写:** `ap-1(p -1)! ≡(p -1)! mod p.`
- **英文上下文:** of the numbers in these two sets are the same, which implies that Since (p -1)! is not a multiple of p, we can apply the cancelation law again and divide both sides by (p -1)!.
- **转写说明:** clean mathematical typography

### F7. mathematical-expression · PDF p.273 · `medium`

$$
(p -1)
$$

- **原始转写:** `(p -1)`
- **英文上下文:** Since (p -1)! is not a multiple of p, we can apply the
- **转写说明:** fragment, residual prose, or long multi-line expression

### F8. equation-or-identity · PDF p.273 · `high`

$$
-^{2}5 = 4
$$

- **原始转写:** `2-5 = 4`
- **英文上下文:** n2-5 is a power of two. When n = 3, 32-5 = 4 is
- **转写说明:** clean mathematical typography

### F9. mathematical-expression · PDF p.273 · `high`

$$
a^{\phi (m)} \equiv
$$

- **原始转写:** `aφ(m)≡`
- **英文上下文:** mon factor), then aφ(m)≡1 mod m. Here φ is Euler’s
- **转写说明:** clean mathematical typography

### F10. equation-or-identity · PDF p.273 · `high`

$$
m = 9,
$$

- **原始转写:** `m = 9,`
- **英文上下文:** than m that are coprime to m. For instance, if m = 9,
- **转写说明:** clean mathematical typography

### F11. equation-or-identity · PDF p.273 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
\phi (9) =
```

- **原始转写:** `φ(9) =`
- **英文上下文:** 1, 2, 4, 5, 7, and 8, so φ(9) = 6 and we can deduce
- **转写说明:** expression appears truncated

### F12. mathematical-expression · PDF p.273 · `medium`

$$
ac \equiv bc
$$

- **原始转写:** `ac ≡bc`
- **英文上下文:** if we are given that ac ≡bc mod m, it is not, in
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.273 · `high`

$$
a = 2,
$$

- **原始转写:** `a = 2,`
- **英文上下文:** a ≡b mod m: consider, for instance, the case a = 2,
- **转写说明:** clean mathematical typography

### F14. equation-or-identity · PDF p.273 · `high`

$$
b = 4, c = 3, m = 6.
$$

- **原始转写:** `b = 4, c = 3, m = 6.`
- **英文上下文:** general, permissible to divide by c and conclude that a ≡b mod m: consider, for instance, the case a = 2, Let us examine what has just gone wrong. To say that ac ≡bc mod m means that m divides ac -bc =
- **转写说明:** clean mathematical typography

### F15. equation-or-identity · PDF p.273 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
m divides ac -bc =
```

- **原始转写:** `m divides ac -bc =`
- **英文上下文:** b = 4, c = 3, m = 6. Let us examine what has just gone wrong. To say (a-b)×c. But this clearly does not mean that m divides a -b, since m could divide c (or at least have a com-
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.273 · `medium`

$$
ac \equiv bc \operatorname{mod} m
$$

- **原始转写:** `ac ≡bc mod m`
- **英文上下文:** b = 4, c = 3, m = 6. Let us examine what has just gone wrong. To say (a-b)×c. But this clearly does not mean that m divides a -b, since m could divide c (or at least have a com-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.273 · `medium`

$$
(a-b)\times c
$$

- **原始转写:** `(a-b)×c`
- **英文上下文:** (a-b)×c. But this clearly does not mean that m divides
- **转写说明:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.273 · `medium`

$$
a \equiv b \operatorname{mod} p.
$$

- **原始转写:** `a ≡b mod p.`
- **英文上下文:** any prime number p we have the very useful cancelation law: if ac ≡bc mod p and c ̸≡0 mod p, then The examples so far may have suggested that the principal uses of modular arithmetic are to do with spe-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F19. mathematical-expression · PDF p.273 · `high`

$$
a^{p - 1} \equiv
$$

- **原始转写:** `ap-1≡`
- **英文上下文:** then ap-1≡1 mod p. Let us quickly prove this. Con-
- **转写说明:** clean mathematical typography

### F20. mathematical-expression · PDF p.273 · `medium`

$$
a, 2a, 3a,..., (p -1)a \operatorname{mod} p
$$

- **原始转写:** `a, 2a, 3a,..., (p -1)a mod p`
- **英文上下文:** rem, which states that if p is a prime and a ̸≡0 mod p, then ap-1≡1 mod p. Let us quickly prove this. Conra ≡sa mod p, then from the cancelation law we can deduce that r ≡s mod p, from which it follows that
- **转写说明:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.273 · `medium`

$$
ra \equiv sa
$$

- **原始转写:** `ra ≡sa`
- **英文上下文:** ra ≡sa mod p, then from the cancelation law we can
- **转写说明:** fragment, residual prose, or long multi-line expression

### F22. mathematical-expression · PDF p.273 · `medium`

$$
a, 2a,..., (p -1)a
$$

- **原始转写:** `a, 2a,..., (p -1)a`
- **英文上下文:** a, 2a,..., (p -1)a are all different modulo p. Further-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F23. mathematical-expression · PDF p.273 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
a, 2a, 3a, . . . , (p -
```

- **原始转写:** `a, 2a, 3a,..., (p -`
- **英文上下文:** forced to conclude that the numbers a, 2a, 3a,..., (p -
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. mathematical-expression · PDF p.273 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, 2, 3, . . . , p -
```

- **原始转写:** `, 2, 3,..., p -`
- **英文上下文:** bers 1, 2, 3,..., p -1 mod p. In particular, the products
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.272-273 · `high`

**中文导读：** 这是“模算术”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In particular, for any prime number p we have the very useful cancelation law : if ac ≡ bc mod p and c ̸≡ 0 mod p, then a ≡ b mod p.

### T2. 定理 · PDF p.272-273 · `high`

**中文导读：** 这是“模算术”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, one of the basic results in number theory is Fermat’s little theorem, which states that if p is a prime and a ̸≡ 0 mod p, then a p - 1 ≡ 1 mod p.

### T3. 理论陈述 · PDF p.272-273 · `high`

**中文导读：** 这是“模算术”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If ra ≡ sa mod p, then from the cancelation law we can deduce that r ≡ s mod p, from which it follows that a, 2 a,..., (p - 1)a are all different modulo p.

### T4. 理论陈述 · PDF p.272-273 · `medium`

**中文导读：** 这是“模算术”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Mathematical Concepts of the numbers in these two sets are the same, which implies that a p - 1 (p - 1)! ≡ (p - 1)! mod p.

### T5. 理论陈述 · PDF p.272-273 · `high`

**中文导读：** 这是“模算术”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Since (p - 1)! is not a multiple of p, we can apply the cancelation law again and divide both sides by (p - 1)!.

### T6. 定理 · PDF p.272-273 · `high`

**中文导读：** 这是“模算术”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Euler’s theorem is a generalization of Fermat’s little theorem to composite moduli.

### T7. 理论陈述 · PDF p.272-273 · `medium`

**中文导读：** 这是“模算术”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> It states that if m is a positive integer and a is another positive integer that is coprime to m (this means that a and m have no common factor), then a φ(m) ≡ 1 mod m.

### T8. 定理 · PDF p.272-273 · `high`

**中文导读：** 这是“模算术”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For instance, if m = 9, then the integers less than m and coprime to m are 1, 2, 4, 5, 7, and 8, so φ(9) = 6 and we can deduce from Euler’s theorem that 5 6 ≡ 1 mod 9.

### T9. 猜想 · PDF p.272-273 · `high`

**中文导读：** 这是“模算术”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For further discussion of the Fermat-Euler theorem, see mathematics and cryptography [VII.7], computational number theory [IV.3], and the weil conjectures [V.35].


## 数学概念清单

- **Ben Green — Ben Green** · PDF p.272
- **residue — residue** · PDF p.273
- **是 — is** · PDF p.273
- **cance — cance-** · PDF p.273
- **lation law — lation law** · PDF p.273
- **Fermat’s little theo — Fermat’s little theo-** · PDF p.273
- **rem — rem** · PDF p.273
- **Euler’s 定理 — Euler’s theorem** · PDF p.273
- **coprime — coprime to** · PDF p.273
- **Euler’s — Euler’s** · PDF p.273
- **totient 函数 — totient function** · PDF p.273

## 展开的原书交叉引用

### R1. 计算数论 (IV.3)

- **对应英文:** Computational Number Theory
- **图谱节点:** `field-computational-number-theory`
- **出现次数:** 1
- **证据 PDF 页:** 273
> 原文在 PDF 第 273 页显式引用“计算数论（IV.3）”。

### R2. Weil 猜想 (V.35)

- **对应英文:** The Weil Conjectures
- **图谱节点:** `result-weil`
- **出现次数:** 1
- **证据 PDF 页:** 273
> 原文在 PDF 第 273 页显式引用“Weil 猜想（V.35）”。

### R3. 数学与密码学 (VII.7)

- **对应英文:** Mathematics and Cryptography
- **图谱节点:** `application-cryptography`
- **出现次数:** 1
- **证据 PDF 页:** 273
> 原文在 PDF 第 273 页显式引用“数学与密码学（VII.7）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
