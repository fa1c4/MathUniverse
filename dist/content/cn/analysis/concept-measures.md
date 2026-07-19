---
id: concept-measures
lang: cn
name: 测度
name_other: Measures
name_cn: 测度
name_en: Measures
kind: concept
kind_label: 数学概念
branch: analysis
branch_name: 分析
summary: 把长度、面积、质量和概率统一为对集合的可加大小函数。
summary_cn: 把长度、面积、质量和概率统一为对集合的可加大小函数。
summary_en: Measures is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- 有限
- 是
- Borel
- 集合
- additive
- 能够
- countable
- measure
- measurable
- Lebesgue integral
- sigma-algebra
- countably
- Lebesgue measure
key_ideas: []
questions:
- 极限是否存在？
- 误差能否被控制？
section: III.55
book_page: 246
book_page_end: 247
pdf_page: 269
pdf_page_end: 270
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 测度
- Measures
- III.55
- 分析
- Analysis
- 有限
- 是
- Borel
- 集合
- additive
- 能够
- countable
- measure
- measurable
- Lebesgue integral
- sigma-algebra
- countably
- Lebesgue measure
source_synopsis_en: Measures is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: f5ab7f56b05473a1d6b1d70e3558c939c535391cf33d91f2061b650b14cbcb44
source_character_count: null
content_path: cn/analysis/concept-measures.md
relations:
- target: branch-analysis
  type: belongs_to
  label: 归属
  note: 测度在本图中主要归入分析。
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: concept-probability-distributions
  type: foundation_of
  label: 基础
  note: 概率分布是总质量为 1 的测度。
  directed: true
  weight: 1.0
  hidden: false
  layer: curated
- target: concept-probability-distributions
  type: prerequisite
  label: 先修
  note: 理解后者通常需要先掌握前者的核心思想。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
- target: concept-countability
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“测度”显式引用“可数集与不可数集（III.11）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 269
  count: 1
  evidence_en:
  - rationals as q 1 , q 2 , . . . (see countable and uncountable sets [III.11]), and then put an interval of length 1 around
    q 1 , one of length 1
- target: concept-dimension
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“测度”显式引用“维数（III.17）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 270
  count: 1
  evidence_en:
  - sets of measure zero that are uncountable (an example is the cantor set [III.17]). It turns out that, even with this definition,
    there are
- target: section-field-set-theory-9-projective-sets-and-descriptive-set-theory-04c236e
  type: cross_reference
  label: 书内交叉引用
  note: 原书从“测度”显式引用“Projective Sets and Descriptive Set Theory（IV.22 §9）”，聚合 1 次。
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 270
  count: 1
  evidence_en:
  - 'sets are one of the basic notions of descriptive set theory [IV.22 §9]: in a certain technical sense they are “easily
    describable.”'
math_content_version: 0.5.0
source_catalog_id: concept-measures
definition_count: 1
theory_statement_count: 3
formula_count: 19
concept_marker_count: 13
expanded_reference_count: 3
formula_confidence:
  medium: 3
  high: 9
  low: 7
---

# 测度

> English: **Measures**

## 概览

把长度、面积、质量和概率统一为对集合的可加大小函数。

## 知识地图坐标

- 类型：**数学概念**
- 分支：**分析**
- 原书位置：**III.55**
- 书中页码：**246**
- PDF 页码：**269**

## 核心问题

- 极限是否存在？
- 误差能否被控制？

## 直接联系

- **归属** → **分析**：测度在本图中主要归入分析。
- **基础** → **概率分布**：概率分布是总质量为 1 的测度。
- **先修** → **概率分布**：理解后者通常需要先掌握前者的核心思想。
- **书内交叉引用** → **可数集与不可数集**：原书在“测度”中显式指向“可数集与不可数集”（聚合 1 次）。
- **书内交叉引用** → **维数**：原书在“测度”中显式指向“维数”（聚合 1 次）。
- **书内交叉引用** → **射影集合与描述集合论**：原书在“测度”中显式指向“射影集合与描述集合论”（聚合 1 次）。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# 测度：完整数学理论卡

> English: **Measures**

## 来源与覆盖

- **原书位置:** III.55
- **数学分支:** analysis
- **定义陈述:** 1
- **理论陈述:** 3
- **公式:** 19
- **概念标记:** 13
- **显式引用:** 3

## 严谨定义与定义性陈述

### D1. Lebesgue measure

- **英文术语:** Lebesgue measure on
- **证据位置:** PDF p.269-270; confidence `high`

**中文结构化表述：** 原文将该对象命名为“Lebesgue measure”；严格条件见英文陈述。

**原文严谨表述：**

> More generally, in many other settings, one wants to end up with a sigma-algebra, containing all the sets one is interested in, on which we can define a countably additive measure, or “length function.” The above example is called Lebesgue measure on [0, 1].


## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. mathematical-expression · PDF p.269 · `medium`

$$
[0, 1]
$$

- **原始转写:** `[0, 1]`
- **英文上下文:** that the intervals cannot cover [0, 1]? Another tempt-
- **转写说明:** fragment, residual prose, or long multi-line expression

### F2. equation-or-identity · PDF p.269 · `high`

$$
b_{n}-a_{n} = d_{n}
$$

- **原始转写:** `bn-an = dn`
- **英文上下文:** nth interval has length bn-an = dn, then just translate
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.269 · `high`

$$
[0, d_{1}], [d_{1}, d_{1}+d_{2}],....
$$

- **原始转写:** `[0, d1], [d1, d1+d2],....`
- **英文上下文:** the intervals to be the intervals [0, d1], [d1, d1+d2],....
- **转写说明:** clean mathematical typography

### F4. mathematical-expression · PDF p.269 · `medium`

$$
[0, 1] \cap \mathbb{Q}
$$

- **原始转写:** `[0, 1] ∩Q`
- **英文上下文:** val [0, 1] ∩Q. If our intervals have lengths1
- **转写说明:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.269 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0,^{1}
```

- **原始转写:** `[0,1`
- **英文上下文:** 2, then certainly the left-to-right intervals will cover only the inter- 2]∩Q, but it is possible for the original intervals to cover all of [0, 1]∩Q, since we can just enumerate the
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.269 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
]_{2}\cap \mathbb{Q}
```

- **原始转写:** `2]∩Q`
- **英文上下文:** 2]∩Q, but it is possible for the original intervals
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F7. mathematical-expression · PDF p.269 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
, . . ._{4} }, or\mathbb{Q}
```

- **原始转写:** `4,...}, or Q`
- **英文上下文:** 2, 1 3, 1 A natural first attempt would be to use finite unions of intervals: one could take the length of a set A to be
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F8. mathematical-expression · PDF p.269 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
(b_{1} -a_{1}) +
```

- **原始转写:** `(b1 -a1) +`
- **英文上下文:** the length of A to be the infimum of (b1 -a1) +
- **转写说明:** expression appears truncated

### F9. mathematical-expression · PDF p.269 · `high`

$$
\cdot \cdot \cdot +(b_{n} -a_{n})
$$

- **原始转写:** `· · ·+(bn -an)`
- **英文上下文:** · · ·+(bn -an), taken over all finite unions of intervals
- **转写说明:** clean mathematical typography

### F10. definition · PDF p.269 · `high`

$$
[a_{1}, b_{1}] \cup \cdot \cdot \cdot \cup [a_{n}, b_{n}]
$$

- **原始转写:** `[a1, b1] ∪· · · ∪[an, bn]`
- **英文上下文:** the length of A to be the infimum of (b1 -a1) + · · ·+(bn -an), taken over all finite unions of intervals Unfortunately, this definition has some very undesirable properties. For example, the length of the set of all
- **转写说明:** clean mathematical typography

### F11. mathematical-expression · PDF p.269 · `high`

$$
[a_{1}, b_{1}], [a_{2}, b_{2}],...
$$

- **原始转写:** `[a1, b1], [a2, b2],...`
- **英文上下文:** other words, given intervals [a1, b1], [a2, b2],..., with
- **转写说明:** clean mathematical typography

### F12. mathematical-expression · PDF p.269 · `medium`

$$
[0, 1].
$$

- **原始转写:** `[0, 1].`
- **英文上下文:** as would the length of all irrational numbers in [0, 1].
- **转写说明:** fragment, residual prose, or long multi-line expression

### F13. inequality · PDF p.269 · `high`

$$
(b_{n} -a_{n}) <
$$

- **原始转写:** `(bn -an) <`
- **英文上下文:** (bn -an) < 1, is it possible that their union equals
- **转写说明:** clean mathematical typography

### F14. mathematical-expression · PDF p.270 · `low`

$$
(b_{1}-a_{1})+(b_{2}-a_{2})+\cdot \cdot \cdot
$$

- **原始转写:** `(b1-a1)+(b2-a2)+· · ·`
- **英文上下文:** lows: the length (or measure, to give it its usual name) of transfinite hierarchy of Borel sets.) The sigma-algebra of all Borel sets is smaller than the sigma-algebra of over all unions of intervals [a1, b1]∪[a2, b2]∪· · · that
- **转写说明:** expression appears truncated

### F15. mathematical-expression · PDF p.270 · `low`

$$
[a_{1}, b_{1}]\cup [a_{2}, b_{2}]\cup \cdot \cdot \cdot
$$

- **原始转写:** `[a1, b1]∪[a2, b2]∪· · ·`
- **英文上下文:** over all unions of intervals [a1, b1]∪[a2, b2]∪· · · that
- **转写说明:** expression appears truncated

### F16. mathematical-expression · PDF p.270 · `high`

$$
[0, 1]^{2}
$$

- **原始转写:** `[0, 1]2`
- **英文上下文:** countably additive measure: we could work in [0, 1]2
- **转写说明:** clean mathematical typography

### F17. definition · PDF p.270 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
[0, 1])
```

- **原始转写:** `[0, 1])`
- **英文上下文:** tion f (defined on [0, 1], say, and taking values in [0, 1])
- **转写说明:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. inequality · PDF p.270 · `high`

$$
{(x, y) : y \le f(x)}
$$

- **原始转写:** `{(x, y) : y ⩽f(x)}`
- **英文上下文:** is, the measure of the set {(x, y) : y ⩽f(x)}. Many
- **转写说明:** clean mathematical typography

### F19. mathematical-expression · PDF p.270 · `high`

$$
f_{n}(x)
$$

- **原始转写:** `fn(x)`
- **英文上下文:** and fn(x) converges to f(x) for every x, then f
- **转写说明:** clean mathematical typography


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.269-270 · `medium`

**中文导读：** 这是“测度”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This observation shows that the answer to our problem must involve properties of the reals that are not shared by the rationals, which wrecks any kind of “it is obvious” argument.

### T2. 理论陈述 · PDF p.269-270 · `medium`

**中文导读：** 这是“测度”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> However, it can be shown that for all “reasonable” sets the measure is additive.

### T3. 理论陈述 · PDF p.269-270 · `medium`

**中文导读：** 这是“测度”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This is a very useful fact, since it can be shown that every set that arises naturally in mathematics, or that has an explicit definition, is measurable: intervals, finite unions of intervals, countable unions of intervals, Cantor sets, things involving rationals or irrationals, and so on.


## 数学概念清单

- **有限 — finite** · PDF p.269
- **是 — is** · PDF p.269
- **Borel — Borel** · PDF p.270
- **集合 — sets** · PDF p.270
- **additive — additive** · PDF p.270
- **能够 — can** · PDF p.270
- **countable — countable** · PDF p.270
- **measure — measure** · PDF p.270
- **measurable — measurable** · PDF p.270
- **Lebesgue integral — Lebesgue integral** · PDF p.270
- **sigma-algebra — sigma-algebra** · PDF p.270
- **countably — countably** · PDF p.270
- **Lebesgue measure — Lebesgue measure on** · PDF p.270

## 展开的原书交叉引用

### R1. 可数集与不可数集 (III.11)

- **对应英文:** Countable and Uncountable Sets
- **图谱节点:** `concept-countability`
- **出现次数:** 1
- **证据 PDF 页:** 269
> 原文在 PDF 第 269 页显式引用“可数集与不可数集（III.11）”。

### R2. 维数 (III.17)

- **对应英文:** Dimension
- **图谱节点:** `concept-dimension`
- **出现次数:** 1
- **证据 PDF 页:** 270
> 原文在 PDF 第 270 页显式引用“维数（III.17）”。

### R3. Projective Sets and Descriptive Set Theory (IV.22 §9)

- **对应英文:** Projective Sets and Descriptive Set Theory
- **图谱节点:** `section-field-set-theory-9-projective-sets-and-descriptive-set-theory-04c236e`
- **出现次数:** 1
- **证据 PDF 页:** 270
> 原文在 PDF 第 270 页显式引用“Projective Sets and Descriptive Set Theory（IV.22 §9）”。


## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
