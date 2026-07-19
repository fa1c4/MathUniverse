---
id: section-field-arithmetic-geometry-5-2-rational-points-on-curves-7559d96
lang: cn
name: 曲线上的有理点
name_other: Rational Points on Curves
name_cn: 曲线上的有理点
name_en: Rational Points on Curves
kind: section
kind_label: 原文章节
branch: number-theory
branch_name: 数论
summary: 本节围绕“曲线上的有理点”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算术几何”以及数论知识体系中的位置。
summary_cn: 本节围绕“曲线上的有理点”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算术几何”以及数论知识体系中的位置。
summary_en: Within “Arithmetic Geometry,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Rational Points on Curves.” It is indexed as part of Number Theory and connected to the source hierarchy
  and every explicit cross-reference detected in the book.
intuition: ''
objects:
- 'no'
- prove
- 具有几何
- 什么 this geom
- 连通性
- etry 是 like
- components
- 代数几何的历史
- 椭圆上的Rational 点
- 曲线
key_ideas: []
questions:
- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？
section: IV.5 §5.2
book_page: 382
book_page_end: 383
pdf_page: 405
pdf_page_end: 406
author: Jordan S. Ellenberg
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#facc15'
keywords:
- 曲线上的有理点
- Rational Points on Curves
- IV.5 §5.2
- 算术几何
- Arithmetic Geometry
- 'no'
- prove
- 具有几何
- 什么 this geom
- 连通性
- etry 是 like
- components
- 代数几何的历史
- 椭圆上的Rational 点
- 曲线
source_synopsis_en: ''
outline: []
parent: section-field-arithmetic-geometry-5-some-problems-in-classical-and-contemporary-arit-353e96a
parent_article: field-arithmetic-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 84a2d39990dde57b170d6d80fbfa0f9762839e994bb2d0e18ef4231bce2387b4
source_character_count: 3806
content_path: cn/number-theory/section-field-arithmetic-geometry-5-2-rational-points-on-curves-7559d96.md
relations:
- target: section-field-arithmetic-geometry-5-some-problems-in-classical-and-contemporary-arit-353e96a
  type: belongs_to
  label: 归属
  note: “曲线上的有理点”是“经典与当代算术几何中的若干问题”之下的原文章节节点。
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-arithmetic-geometry-5-2-rational-points-on-curves-7559d96
definition_count: 0
theory_statement_count: 11
formula_count: 8
concept_marker_count: 10
expanded_reference_count: 0
formula_confidence:
  high: 5
  low: 2
  medium: 1
---

# 曲线上的有理点

> English: **Rational Points on Curves**

## 概览

本节围绕“曲线上的有理点”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算术几何”以及数论知识体系中的位置。

## 知识地图坐标

- 类型：**原文章节**
- 分支：**数论**
- 原书位置：**IV.5 §5.2**
- 书中页码：**382**
- PDF 页码：**405**
- 作者：**Jordan S. Ellenberg**
- 所属文章：**算术几何** / Arithmetic Geometry

## 核心问题

- 整数解是否存在？
- 素数如何分布？
- 局部信息能否决定整体解？

## 直接联系

- **归属** → **经典与当代算术几何中的若干问题**：“曲线上的有理点”是“经典与当代算术几何中的若干问题”之下的原文章节节点。

## 来源与范围

本知识卡是依据原书文章层级、页码与显式交叉引用制作的原创结构化摘要，不是原书全文或逐段译文。

<!-- MATH-CONTENT:START -->

# Rational Points on Curves：完整数学理论卡

> English: **Rational Points on Curves**

## 来源与覆盖

- **原书位置:** IV.5 §5.2
- **数学分支:** number-theory
- **定义陈述:** 0
- **理论陈述:** 11
- **公式:** 8
- **概念标记:** 10
- **显式引用:** 0

## 严谨定义与定义性陈述

本条目未检测到显式定义句；请结合下方理论陈述与公式阅读。

## 完整公式与数学表达式

公式由 PDF 数学字体、上下标位置和版面结构转写为 Markdown LaTeX。每条均保留原始 Unicode 转写、页码和置信度；`low`/`medium` 项应与原页核对。 不完整或混合了正文的公式候选会保留为纯文本来源片段，不再交给数学公式渲染器。

### F1. equation-or-identity · PDF p.405 · `high`

$$
y^{2} = f(x)
$$

- **原始转写:** `y2= f(x)`
- **英文上下文:** the curve y2= f(x) turns out to have genus 2; so by
- **转写说明:** clean mathematical typography

### F2. equation-or-identity · PDF p.405 · `high`

$$
y^{2} = f(x).
$$

- **原始转写:** `y2= f(x).`
- **英文上下文:** rational numbers (x, y) satisfying y2= f(x).
- **转写说明:** clean mathematical typography

### F3. mathematical-expression · PDF p.405 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2}(x^{2} -9)^{2} -
```

- **原始转写:** `x2(x2-9)2-`
- **英文上下文:** y2= 378 371 081x2(x2-9)2-229 833 600(x2-1)2,
- **转写说明:** expression appears truncated

### F4. mathematical-expression · PDF p.405 · `high`

$$
(x^{2} -1)^{2},
$$

- **原始转写:** `(x2-1)2,`
- **英文上下文:** y2= 378 371 081x2(x2-9)2-229 833 600(x2-1)2,
- **转写说明:** clean mathematical typography

### F5. equation-or-identity · PDF p.405 · `high`

$$
x^{2} + y^{2} = 1.
$$

- **原始转写:** `x2+ y2= 1.`
- **英文上下文:** infinitely many points: namely, the curve x2+ y2= 1.
- **转写说明:** clean mathematical typography

### F6. equation-or-identity · PDF p.405 · `low`

> **格式状态：** 该条目是 PDF 文本层产生的不完整或混合文本片段；现保留为纯文本，不再交给数学公式渲染器。

```text
x^{2} + y^{2} =
```

- **原始转写:** `x2+ y2=`
- **英文上下文:** On the other hand, the curve x2+ y2= 7 also has
- **转写说明:** expression appears truncated

### F7. equation-or-identity · PDF p.405 · `high`

$$
y = f(x)
$$

- **原始转写:** `y = f(x)`
- **英文上下文:** f(x) so that the equations y = f(x) have ever more
- **转写说明:** clean mathematical typography

### F8. mathematical-expression · PDF p.405 · `medium`

$$
X(\mathbb{Q})
$$

- **原始转写:** `X(Q)`
- **英文上下文:** Fact. If X is a curve of genus 0, then X(Q) is either
- **转写说明:** fragment, residual prose, or long multi-line expression


## 定理、命题与理论陈述

### T1. 理论陈述 · PDF p.405-406 · `medium`

**中文导读：** 这是“Rational Points on Curves”条目中的理论陈述。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> On the other hand, the curve x 2 + y 2 = 7 also has genus 0, and a simple modification of the argument of the first section shows that this curve has no rational points.

### T2. 定理 · PDF p.405-406 · `high`

**中文导读：** 这是“Rational Points on Curves”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Branches of Mathematics Genus-1 curves are known to fall into a similar dichotomy, thanks to the theorem of Mazur we alluded to earlier.

### T3. 猜想 · PDF p.405-406 · `high`

**中文导读：** 这是“Rational Points on Curves”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In the early 1920s, Mordell made the following conjecture.

### T4. 猜想 · PDF p.405-406 · `high`

**中文导读：** 这是“Rational Points on Curves”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This conjecture was proved by Faltings in 1983; in fact, he proved a more general theorem of which this conjecture is a special case.

### T5. 定理 · PDF p.405-406 · `high`

**中文导读：** 这是“Rational Points on Curves”条目中的定理。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> For example, if f(x) is a degree 6 polynomial with no repeated roots, the curve y 2 = f(x) turns out to have genus 2; so by Faltings’s theorem there are only finitely many pairs of rational numbers (x, y) satisfying y 2 = f(x).

### T6. 猜想 · PDF p.405-406 · `high`

**中文导读：** 这是“Rational Points on Curves”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Interest in the above question comes from its relation to a conjecture of Lang, which involves points on higher-dimensional varieties.

### T7. 猜想 · PDF p.405-406 · `high`

**中文导读：** 这是“Rational Points on Curves”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Caporaso, Harris, and Mazur showed that Lang’s conjecture implies a positive answer to the question above.

### T8. 猜想 · PDF p.405-406 · `high`

**中文导读：** 这是“Rational Points on Curves”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> This suggests a natural attack on the conjecture: if one can find a way to construct an infinite sequence of degree 6 polynomials f(x) so that the equations y = f(x) have ever more numerous rational solutions, then one has a disproof of Lang’s conjecture!

### T9. 猜想 · PDF p.405-406 · `high`

**中文导读：** 这是“Rational Points on Curves”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> If one could prove that the answer to the question above was affirmative, it would probably bolster our faith in the correctness of Lang’s conjecture, IV.6.

### T10. 猜想 · PDF p.405-406 · `high`

**中文导读：** 这是“Rational Points on Curves”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> Algebraic Topology though of course it would bring us no nearer to turning the conjecture into a theorem.

### T11. 猜想 · PDF p.405-406 · `high`

**中文导读：** 这是“Rational Points on Curves”条目中的猜想。为避免自动翻译改变逻辑量词、条件或公式，以下保留原文完整陈述。

> In this article we have seen only a glimpse of the modern theory of arithmetic geometry, and perhaps I have overemphasized mathematicians’ successes at the expense of the much larger territory of questions, like Lang’s conjecture above, about which we remain wholly ignorant.


## 数学概念清单

- **no — no** · PDF p.405
- **prove — prove** · PDF p.405
- **具有几何 — have geometry** · PDF p.406
- **什么 this geom — what this geom-** · PDF p.406
- **连通性 — connectedness** · PDF p.406
- **etry 是 like — etry is like** · PDF p.406
- **components — components** · PDF p.406
- **代数几何的历史 — History of Algebraic Geometry** · PDF p.406
- **椭圆上的Rational 点 — Rational Points on Elliptic** · PDF p.406
- **曲线 — Curves** · PDF p.406

## 展开的原书交叉引用

本条目没有检测到显式方括号交叉引用。

## 审核边界

定义句、理论句和概念标记来自 PDF 文本层；公式由数学字体与几何位置自动转写。所有条目保留 PDF 页码与置信度。复杂矩阵、分式、根式、上下标或跨行公式仍应点击页码回到原 PDF 复核。

<!-- MATH-CONTENT:END -->
