---
id: result-pnt-rh
lang: cn
name: 素数定理与黎曼猜想
name_other: Prime Number Theorem and the Riemann Hypothesis
name_cn: 素数定理与黎曼猜想
name_en: Prime Number Theorem and the Riemann Hypothesis
kind: problem
kind_label: 问题
branch: number-theory
branch_name: 数论
summary: 素数定理给出素数密度；黎曼猜想断言 ζ 函数非平凡零点实部均为 1/2。
summary_cn: 素数定理给出素数密度；黎曼猜想断言 ζ 函数非平凡零点实部均为 1/2。
summary_en: This result entry situates Prime Number Theorem and the Riemann Hypothesis in its mathematical setting. It records
  whether the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects:
- 估计
- Goldbach 猜想
- twin prime 猜想
- Waring’s 问题
- additive 数论
- sumset
- dif
- 临界 strip
- ference 集合
- 黎曼猜想
- Vinogradov’s three-primes theo
- rem
- odd
- 三
- ternary Gold
- bach 问题
- “logarithmic V的li (N) (which stands
- 黎曼 ζ 函数
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
section: V.26
book_page: 714
book_page_end: 715
pdf_page: 737
pdf_page_end: 738
author: null
status: 部分已证明 / 核心猜想开放
status_cn: 部分已证明 / 核心猜想开放
status_en: Partly proved; central conjecture remains open
level: 3
value: 5.5
color: '#facc15'
keywords:
- 素数定理与黎曼猜想
- Prime Number Theorem and the Riemann Hypothesis
- V.26
- 数论
- Number Theory
- 估计
- Goldbach 猜想
- twin prime 猜想
- Waring’s 问题
- additive 数论
- sumset
- dif
- 临界 strip
- ference 集合
- 黎曼猜想
- Vinogradov’s three-primes theo
- rem
- odd
- 三
- ternary Gold
- bach 问题
- “logarithmic V的li (N) (which stands
- 黎曼 ζ 函数
source_synopsis_en: This result entry situates Prime Number Theorem and the Riemann Hypothesis in its mathematical setting.
  It records whether the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields
  it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: af41d4632504213d316f29fe2009e32069bcb47699b561b5d8184b44259b03fe
source_character_count: null
content_path: cn/number-theory/result-pnt-rh.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: 归属
  note: 素数定理与黎曼猜想主要属于数论。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-analytic-number-theory
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-l-functions
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: core-prime
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-riemann-zeta
  type: theorem_about
  label: 定理/问题涉及
  note: 该定理、猜想或问题直接涉及这一对象或分支。
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“素数定理与黎曼猜想”显式引用“Holomorphic Functions（I.3 §5.6）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 738
  count: 1
  evidence_en:
  - 1; this expression defines a holomorphic function [I.3 §5.6], which can be extended (by analytic continuation) to a function
    that is holomorphic on the entire
- target: concept-l-functions
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“素数定理与黎曼猜想”显式引用“L 函数（III.47）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 738
  count: 1
  evidence_en:
  - one considers generalizations of the Riemann hypothesis that apply to a wider class of L -functions [III.47]. For example,
    analogues of the Riemann hypothesis for
- target: section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“素数定理与黎曼猜想”显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”，聚合 2 次。
  directed: true
  weight: 0.48
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 738
  count: 2
  evidence_en:
  - proofs of Hadamard and de la Vallée Poussin used the riemann zeta function [IV.2 §3] ζ(s) . The Riemann zeta function
    is defined to be 1 - s + 2 - s + 3 - s +· · · when-
  - esis are discussed in more detail in analytic number theory [IV.2 §3]. V.27
math_content_version: 0.5.0
source_catalog_id: result-pnt-rh
definition_count: 5
theory_statement_count: 7
formula_count: 14
concept_marker_count: 18
expanded_reference_count: 3
formula_confidence:
  medium: 7
  low: 4
  high: 3
---

# 素数定理与黎曼猜想

> English: **Prime Number Theorem and the Riemann Hypothesis**

## 概览

素数定理给出素数密度；黎曼猜想断言 ζ 函数非平凡零点实部均为 1/2。

## 知识地图坐标

- 类型：**问题**
- 分支：**数论**
- 原书位置：**V.26**
- 书中页码：**714**
- PDF 页码：**737**

## 核心问题

- 整数解是否存在？
- 素数如何分布？

## 直接联系

- **归属** → **数论**：素数定理与黎曼猜想主要属于数论。
- **定理/问题涉及** → **解析数论**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **L 函数**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **素数**：该定理、猜想或问题直接涉及这一对象或分支。
- **定理/问题涉及** → **黎曼 ζ 函数**：该定理、猜想或问题直接涉及这一对象或分支。
- **书内交叉引用** → **全纯函数**：原书在“素数定理与黎曼猜想”中显式指向“全纯函数”（聚合 1 次）。
- **书内交叉引用** → **L 函数**：原书在“素数定理与黎曼猜想”中显式指向“L 函数”（聚合 1 次）。
- **书内交叉引用** → **解析数论中的“分析”**：原书在“素数定理与黎曼猜想”中显式指向“解析数论中的“分析””（聚合 2 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 素数定理与黎曼猜想：完整数学理论卡

> English: **The Prime Number Theorem and the Riemann Hypothesis**

## 来源与覆盖

- **原书位置:** V.26
- **数学分支:** number-theory
- **定义陈述:** 5
- **理论陈述:** 7
- **公式:** 14
- **概念标记:** 18
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. “logarithmic V的li (N) (which stands

- **英文术语:** li (n) (which stands for the “logarithmic V
- **证据位置:** PDF p.737-738; confidence `high`

**中文结构化表述：** 原文将该对象命名为““logarithmic V的li (N) (which stands”；严格条件见英文陈述。

**原文严谨表述：**

> The function defined by the integral on the right-hand side is called li (n) (which stands for the “logarithmic V.27.

### D2. rem

- **英文术语:** rem
- **证据位置:** PDF p.737-738; confidence `medium`

**中文结构化表述：** “rem”的严格含义由下列英文陈述给出。

**原文严谨表述：**

> This result is considered one of the great theorems of all time, but it is by no means the end of the story.

### D3. 黎曼 ζ 函数

- **英文术语:** Riemann zeta function
- **证据位置:** PDF p.737-738; confidence `high`

**中文结构化表述：** “黎曼 ζ 函数”按英文陈述中的等式、集合或公理条件定义。

**原文严谨表述：**

> The Riemann zeta function is defined to be 1 - s + 2 - s + 3 - s +· · · whenever s is a complex number with real part greater than 1; this expression defines a holomorphic function [I.3 §5.6], which can be extended (by analytic continuation) to a function that is holomorphic on the entire complex plane, except for a pole at 1.

### D4. 临界 strip

- **英文术语:** critical strip
- **证据位置:** PDF p.737-738; confidence `medium`

**中文结构化表述：** “临界 strip”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Riemann proved that the prime number theorem was equivalent to the assertion that the only “nontrivial zeros” were inside the critical strip, which consists of those complex numbers with real part strictly between 0 and 1.

### D5. rem

- **英文术语:** rem
- **证据位置:** PDF p.737-738; confidence `medium`

**中文结构化表述：** “rem”的严格条件保留如下英文数学陈述，以避免自动翻译改变逻辑量词或公式含义。

**原文严谨表述：**

> Since li (n) is around n/ log n, which is much bigger than √ n log n, this would mean that the error | π(n) - li (n) | was extremely small compared with π(n) or li (n) themselves.


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. definition · PDF p.737 · `medium`

$$
\pi (n) \simeq
$$

- **原始转写:** `π(n) ≃`
- **英文上下文:** n dx log x. The function defined by the integral on the right-hand
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. definition · PDF p.738 · `low`

$$
+^{- s}2^{- s} +3^{- s} +\cdot \cdot \cdot
$$

- **原始转写:** `-s+2-s+3-s+· · ·`
- **英文上下文:** zeta function is defined to be 1-s+2-s+3-s+· · · when-
- **转写说明:** expression appears truncated

### F3. mathematical-expression · PDF p.738 · `high`

$$
A + A,
$$

- **原始转写:** `A + A,`
- **英文上下文:** itive integers. Then the sumset of A, denoted A + A,
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.738 · `medium`

$$
{1, 5, 9, 10, 13}
$$

- **原始转写:** `{1, 5, 9, 10, 13}`
- **英文上下文:** A is the set {1, 5, 9, 10, 13}, then A + A is the set {2, 6,
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.738 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
{2, 6,
```

- **原始转写:** `{2, 6,`
- **英文上下文:** A is the set {1, 5, 9, 10, 13}, then A + A is the set {2, 6,
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.738 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
10, 11, 14, 15, 18, 19, 20, 22, 23, 26}
```

- **原始转写:** `10, 11, 14, 15, 18, 19, 20, 22, 23, 26}`
- **英文上下文:** 10, 11, 14, 15, 18, 19, 20, 22, 23, 26}. Similarly, the dif-
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. equation-or-identity · PDF p.738 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
A-A =
```

- **原始转写:** `A-A =`
- **英文上下文:** x and y both belong to A. In the above example, A-A =
- **转写说明:** expression appears truncated

### F8. mathematical-expression · PDF p.738 · `medium`

$$
{-12, -9, -8, -5, -4, -3, -1, 0, 1, 3, 4, 5, 8, 9, 12}.
$$

- **原始转写:** `{-12, -9, -8, -5, -4, -3, -1, 0, 1, 3, 4, 5, 8, 9, 12}.`
- **英文上下文:** x and y both belong to A. In the above example, A-A = 0 and 1. He also formulated what is often held to be the most important unsolved problem in mathemat- Using this language, we can state two of our three
- **转写说明:** fragment, residual prose, or long multi-line expression

### F9. mathematical-expression · PDF p.738 · `medium`

$$
{6, 8, 10, 12,... }
$$

- **原始转写:** `{6, 8, 10, 12,...}`
- **英文上下文:** set {6, 8, 10, 12,...}, and the special case of Waring’s
- **转写说明:** fragment, residual prose, or long multi-line expression

### F10. inequality · PDF p.738 · `high`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(n)| \le \sqrt{}n
```

- **原始转写:** `(n)| ⩽√n`
- **英文上下文:** tends to 1, but even that |π(n) -li(n)| ⩽√n log n for
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.738 · `medium`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
|\pi (n) -
```

- **原始转写:** `|π(n) -`
- **英文上下文:** tends to 1, but even that |π(n) -li(n)| ⩽√n log n for
- **转写说明:** fragment, residual prose, or long multi-line expression

### F12. mathematical-expression · PDF p.738 · `high`

$$
C + C + C + C
$$

- **原始转写:** `C + C + C + C`
- **英文上下文:** belongs to C + C + C + C. The twin prime conjecture
- **转写说明:** clean mathematical typography

### F13. mathematical-expression · PDF p.738 · `medium`

$$
(n)
$$

- **原始转写:** `(n)`
- **英文上下文:** error |π(n)-li(n)| was extremely small compared with many times.” (In a similar way, if A is the set in the previous paragraph, then A -A contains the number 4 The importance of the Riemann hypothesis goes far
- **转写说明:** fragment, residual prose, or long multi-line expression

### F14. mathematical-expression · PDF p.738 · `medium`

$$
\pi (n)
$$

- **原始转写:** `π(n)`
- **英文上下文:** error |π(n)-li(n)| was extremely small compared with many times.” (In a similar way, if A is the set in the previous paragraph, then A -A contains the number 4 The importance of the Riemann hypothesis goes far
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 公式性陈述 · PDF p.737-738 · `medium`

**中文导读：** 这是“素数定理与黎曼猜想”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> A natural first reaction to this question is to define π(n) to be the number of prime numbers between 1 and n and to search for a formula for π(n).

### T2. 公式性陈述 · PDF p.737-738 · `medium`

**中文导读：** 这是“素数定理与黎曼猜想”条目中的公式性陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, the primes do not have any obvious pattern to them and it has become clear that no such formula exists (unless one counts highly artificial formulas that do not actually help one to calculate π(n)).

### T3. 猜想 · PDF p.737-738 · `high`

**中文导读：** 这是“素数定理与黎曼猜想”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The modern form of the prime number theorem was first conjectured by gauss [VI.26] (though a closely related conjecture had been made by legendre [VI.24] a few years earlier).

### T4. 定理 · PDF p.737-738 · `high`

**中文导读：** 这是“素数定理与黎曼猜想”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The prime number theorem, proved independently by hadamard [VI.65] and de la vallée poussin [VI.67] in 1896, states that li (n) is indeed a good approximation to π(n), in the sense that the ratio of the two functions tends to 1 as n tends to infinity.

### T5. 定理 · PDF p.737-738 · `high`

**中文导读：** 这是“素数定理与黎曼猜想”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Riemann proved that the prime number theorem was equivalent to the assertion that the only “nontrivial zeros” were inside the critical strip, which consists of those complex numbers with real part strictly between 0 and 1.

### T6. 定理 · PDF p.737-738 · `high`

**中文导读：** 这是“素数定理与黎曼猜想”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This assertion about the zeros of the zeta function has been shown to be equivalent to a stronger form of the prime number theorem, which states not just that π(n)/ li (n) tends to 1, but even that | π(n) - li (n) | ⩽ √ n log n for every n ⩾ 3.

### T7. 定理 · PDF p.737-738 · `high`

**中文导读：** 这是“素数定理与黎曼猜想”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> The prime number theorem and the Riemann hypothesis are discussed in more detail in analytic number theory [IV.2 §3].


## 数学概念清单

- **估计 — estimates** · PDF p.737
- **Goldbach 猜想 — Goldbach conjecture** · PDF p.738
- **twin prime 猜想 — twin prime conjecture** · PDF p.738
- **Waring’s 问题 — Waring’s problem** · PDF p.738
- **additive 数论 — additive number theory** · PDF p.738
- **sumset — sumset** · PDF p.738
- **dif — dif-** · PDF p.738
- **临界 strip — critical strip** · PDF p.738
- **ference 集合 — ference set** · PDF p.738
- **黎曼猜想 — Riemann hypothesis** · PDF p.738
- **Vinogradov’s three-primes theo — Vinogradov’s three-primes theo-** · PDF p.738
- **rem — rem** · PDF p.738
- **odd — odd** · PDF p.738
- **三 — three** · PDF p.738
- **ternary Gold — ternary Gold-** · PDF p.738
- **bach 问题 — bach problem** · PDF p.738
- **“logarithmic V的li (N) (which stands — li (n) (which stands for the “logarithmic V** · PDF p.737
- **黎曼 ζ 函数 — Riemann zeta function** · PDF p.737

## 展开的原书交叉引用

### R1. The “Analysis” in Analytic Number Theory (IV.2 §3)

- **对应英文:** The “Analysis” in Analytic Number Theory
- **图谱节点:** `section-field-analytic-number-theory-3-the-analysis-in-analytic-number-theory-2e2ebee`
- **出现次数:** 2
- **证据 PDF 页:** 738
> 原文在 PDF 第 738 页显式引用“The “Analysis” in Analytic Number Theory（IV.2 §3）”。

### R2. Holomorphic Functions (I.3 §5.6)

- **对应英文:** Holomorphic Functions
- **图谱节点:** `section-article-i-3-some-fundamental-mathematical-definitions-5-6-holomorphic-functions-bc85223`
- **出现次数:** 1
- **证据 PDF 页:** 738
> 原文在 PDF 第 738 页显式引用“Holomorphic Functions（I.3 §5.6）”。

### R3. L 函数 (III.47)

- **对应英文:** L-Functions
- **图谱节点:** `concept-l-functions`
- **出现次数:** 1
- **证据 PDF 页:** 738
> 原文在 PDF 第 738 页显式引用“L 函数（III.47）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
