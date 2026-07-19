---
id: concept-variational-methods
lang: en
name: Variational Methods
name_other: 变分方法
name_cn: 变分方法
name_en: Variational Methods
kind: concept
kind_label: Mathematical concept
branch: analysis
branch_name: Analysis
summary: Variational Methods is presented as a central concept associated with Analysis. The knowledge card records its mathematical
  role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 通过极小化或驻值条件研究函数、曲线、曲面及微分方程解。
summary_en: Variational Methods is presented as a central concept associated with Analysis. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Lawrence C. Evans
- calculus of variations
- functional
- Euler-Lagrange equation
- Newton’s second law of motion
- curvature
- Lagrangian
- system
- Christoffel symbols
- geodesics
- lengthminimizing curves are geodesics
- partial
- minimal surface
- equation
- mean curvature
- a minimal surface has
- zero mean curvature everywhere
- variational
- nonlinear Poisson equation
- first
- variation
- second variation
- tangent plane
- vector bundle of rank
- local triviality
- trivial bundle
key_ideas: []
questions:
- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?
section: III.94
book_page: 310
book_page_end: 313
pdf_page: 333
pdf_page_end: 336
author: Lawrence C. Evans
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#fb7185'
keywords:
- 变分方法
- Variational Methods
- III.94
- 分析
- Analysis
- Lawrence C. Evans
- calculus of variations
- functional
- Euler-Lagrange equation
- Newton’s second law of motion
- curvature
- Lagrangian
- system
- Christoffel symbols
- geodesics
- lengthminimizing curves are geodesics
- partial
- minimal surface
- equation
- mean curvature
- a minimal surface has
- zero mean curvature everywhere
- variational
- nonlinear Poisson equation
- first
- variation
- second variation
- tangent plane
- vector bundle of rank
- local triviality
- trivial bundle
source_synopsis_en: Variational Methods is presented as a central concept associated with Analysis. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline:
- number: '1'
  title_en: Critical Points
  title_cn: 临界点
  pdf_page: 333
  book_page: 310
- number: '2'
  title_en: One-Dimensional Problems
  title_cn: 一维问题
  pdf_page: 333
  book_page: 310
- number: '2.1'
  title_en: Shortest Distance
  title_cn: 最短距离
  pdf_page: 333
  book_page: 310
- number: '2.2'
  title_en: 'Generalization: The Euler-Lagrange Equations'
  title_cn: 推广：欧拉–拉格朗日方程
  pdf_page: 334
  book_page: 311
- number: '2.3'
  title_en: Systems
  title_cn: 系统
  pdf_page: 334
  book_page: 311
- number: '3'
  title_en: Higher-Dimensional Problems
  title_cn: 高维问题
  pdf_page: 335
  book_page: 312
- number: '3.1'
  title_en: Least Area
  title_cn: 最小面积
  pdf_page: 335
  book_page: 312
- number: '3.2'
  title_en: 'Generalization: The Euler-Lagrange Equations'
  title_cn: 推广：欧拉–拉格朗日方程
  pdf_page: 335
  book_page: 312
- number: '4'
  title_en: Further Issues in the Calculus of Variations
  title_cn: 变分法中的进一步问题
  pdf_page: 335
  book_page: 312
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 8c66d96ffbcb787d3d5f267473acdde30ad88b7ec9cb3c2ac7301076b71e5aa5
source_character_count: null
content_path: en/analysis/concept-variational-methods.md
relations:
- target: branch-analysis
  type: belongs_to
  label: belongs to
  note: Variational Methods belongs to Analysis.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Variational Methods to Partial Differential Equations (I.3 §5.4); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 335
  count: 1
  evidence_en:
  - k = 1 u x k x k is the laplacian [I.3 §5.4] of u . We have shown that this important PDE is variational. This is a valuable
    insight, since
- target: section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Variational Methods to Riemannian Metrics (I.3 §6.10); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 334
  count: 1
  evidence_en:
  - so that F[ u ] is the length of the curve u in the riemannian metric [I.3 §6.10] determined by the g ij . When u 0 is
    a curve of constant unit speed, the Euler-Lagrange
math_content_version: 0.5.0
source_catalog_id: concept-variational-methods
definition_count: 5
theory_statement_count: 6
formula_count: 69
concept_marker_count: 28
expanded_reference_count: 2
formula_confidence:
  high: 41
  low: 24
  medium: 4
---

# Variational Methods

> 中文：**变分方法**

## Overview

Variational Methods is presented as a central concept associated with Analysis. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Analysis**
- Source location: **III.94**
- Printed page: **310**
- PDF page: **333**
- Author: **Lawrence C. Evans**

## Guiding questions

- Does a limit exist?
- Can error be controlled?
- What does the spectrum of a function or operator reveal?

## Source article outline

- **1 Critical Points** (PDF p.333)
- **2 One-Dimensional Problems** (PDF p.333)
- **2.1 Shortest Distance** (PDF p.333)
- **2.2 Generalization: The Euler-Lagrange Equations** (PDF p.334)
- **2.3 Systems** (PDF p.334)
- **3 Higher-Dimensional Problems** (PDF p.335)
- **3.1 Least Area** (PDF p.335)
- **3.2 Generalization: The Euler-Lagrange Equations** (PDF p.335)
- **4 Further Issues in the Calculus of Variations** (PDF p.335)

## Direct connections

- **belongs to** → **Analysis**: Variational Methods belongs to Analysis.
- **book cross-reference** → **Partial Differential Equations**: The source explicitly points from Variational Methods to Partial Differential Equations (1 aggregated occurrence).
- **book cross-reference** → **Riemannian Metrics**: The source explicitly points from Variational Methods to Riemannian Metrics (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Variational Methods: complete mathematical theory card

> 中文: **变分方法**

## Source and coverage

- **Source location:** III.94
- **Branch:** analysis
- **Definition statements:** 5
- **Theory statements:** 6
- **Formulae:** 69
- **Concept markers:** 28
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Euler-Lagrange equation

- **Chinese term:** Euler-Lagrange 方程
- **Evidence:** PDF p.333-336; confidence `high`

This nonlinear ordinary differential equation for the function u 0 is called the Euler-Lagrange equation.

### D2. geodesics

- **Chinese term:** geodesics
- **Evidence:** PDF p.333-336; confidence `medium`

Solutions of this system of ordinary differential equations are called geodesics.

### D3. mean curvature

- **Chinese term:** 含义曲率
- **Evidence:** PDF p.333-336; confidence `medium`

The left-hand side turns out to be a formula for (twice) the mean curvature of the graph of u 0.

### D4. zero mean curvature everywhere

- **Chinese term:** zero 含义曲率 everywhere
- **Evidence:** PDF p.333-336; confidence `medium`

Consequently, we have shown that a minimal surface has zero mean curvature everywhere.

### D5. variational

- **Chinese term:** variational
- **Evidence:** PDF p.333-336; confidence `high`

A given PDE is called variational if it has this form.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.333 · `high`

$$
(df/dt)(t_{0}) = 0.
$$

- **Source transcription:** `(df/dt)(t0) = 0.`
- **Context:** III. Mathematical Concepts has a local minimum (or maximum) at a point t0, then The calculus of variations vastly extends this insight. The basic object to be considered is a functional F,
- **Transcription note:** clean mathematical typography

### F2. inequality · PDF p.333 · `high`

$$
F(u_{0}) \le F(u)
$$

- **Source transcription:** `F(u0) ⩽F(u)`
- **Context:** If u0 is a minimizer of F (that is, F(u0) ⩽F(u) for
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.333 · `high`

$$
I = [a, b]
$$

- **Source transcription:** `I = [a, b]`
- **Context:** on some interval I = [a, b], such that u(a) = P and
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.333 · `high`

$$
u(a) = P
$$

- **Source transcription:** `u(a) = P`
- **Context:** on some interval I = [a, b], such that u(a) = P and
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.333 · `high`

$$
u(b) = Q
$$

- **Source transcription:** `u(b) = Q`
- **Context:** u(b) = Q. The length of this curve is
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.333 · `high`

$$
F[u] = (1 + (u^{\\text{prime}})^{2})^{1 / 2} dx,
$$

- **Source transcription:** `F[u] =(1 + (u′)2)1/2dx,`
- **Context:** on some interval I = [a, b], such that u(a) = P and u(b) = Q. The length of this curve is I where u = u(x) and a prime denotes differentiation
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.333 · `high`

$$
u = u(x)
$$

- **Source transcription:** `u = u(x)`
- **Context:** where u = u(x) and a prime denotes differentiation
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.333 · `high`

$$
u_{0} + tw
$$

- **Source transcription:** `u0 + tw`
- **Context:** F[u0 + tw]. Since the graph of the function u0 + tw
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.333 · `high`

$$
F[u_{0} + tw]
$$

- **Source transcription:** `F[u0 + tw]`
- **Context:** F[u0 + tw]. Since the graph of the function u0 + tw
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.333 · `high`

$$
f = f(t)
$$

- **Source transcription:** `f = f(t)`
- **Context:** year calculus, where we learn that if f = f(t) is a
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
t)(0) =
```

- **Source transcription:** `t)(0) =`
- **Context:** at t = 0. Therefore, (df/dt)(0) = 0. But we can explic-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F12. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
t)(0)
```

- **Source transcription:** `t)(0)`
- **Context:** itly compute (df /dt)(0) by differentiating under the
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-(L_{v}(u\frac{′}{0}, u_{0}, x))^{′} + L_{z}(u^{′}
```

- **Source transcription:** `-(Lv(u′0, u0, x))′ + Lz(u′`
- **Context:** that can be computed in terms of the gij. Solutions 0, u0, x). This expression 0, u0, x) = 0 (4)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F14. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, u_{0 0}, x) = 0
```

- **Source transcription:** `0, u0, x) = 0`
- **Context:** 0, u0, x))′ + Lz(u′ -(Lv(u′ (4) 2mv2 -W(z), which
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F15. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1 + (u\frac{′}{0})^{2})^{1 / 2} dx = -
```

- **Source transcription:** `(1 + (u′0)2)1/2 dx = -`
- **Context:** 0w′ everywhere on the interval I. This nonlinear ordinary (1 + (u′ 0)2)1/2
- **Transcription note:** expression appears truncated

### F16. mathematical-expression · PDF p.334 · `high`

$$
(1 + (u\frac{\\text{prime} }{0})^{2})^{1 / 2}
$$

- **Source transcription:** `(1 + (u′0)2)1/2`
- **Context:** w dx. (1 + (u′ I
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{0}2)3/2 = 0
```

- **Source transcription:** `0)2)3/2 = 0`
- **Context:** u′′ differential equation, which often contains important (2) =
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. mathematical-expression · PDF p.334 · `high`

$$
)_{0}^{2})^{1 / 2} (1 + (u^{\\text{prime}}
$$

- **Source transcription:** `0)2)1/2(1 + (u′`
- **Context:** = (1 + (u′ geometrical or physical information. For example, take L(v, z, x) =1
- **Transcription note:** clean mathematical typography

### F19. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1 + (u^{′}
```

- **Source transcription:** `(1 + (u′`
- **Context:** (2) = (1 + (u′ 0)2)1/2
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F20. mathematical-expression · PDF p.334 · `high`

$$
mv_{2}^{2} -W(z)
$$

- **Source transcription:** `2mv2 -W(z)`
- **Context:** 0, u0, x) = 0 (4) mu′′ 0= -W ′(u0),
- **Transcription note:** clean mathematical typography

### F21. equation-or-identity · PDF p.334 · `high`

$$
L(v, z, x) =^{1}
$$

- **Source transcription:** `L(v, z, x) =1`
- **Context:** 0)2)1/2 geometrical or physical information. everywhere on the interval I. we interpret as the difference between the kinetic
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.334 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= -_{0}W ′(u_{0}),
```

- **Source transcription:** `0= -W ′(u0),`
- **Context:** 2mv2 -W(z), which mu′′ Systems L(u′, u, x) dx,
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.334 · `high`

$$
(1 + (u^{\\text{prime}})^{2})^{3 / 2},
$$

- **Source transcription:** `(1 + (u′)2)3/2,`
- **Context:** u′′ this fundamental law of physics. κ = 2.3
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.334 · `high`

$$
F[u] = L(u^{\\text{prime}}, u, x) dx,
$$

- **Source transcription:** `F[u] =L(u′, u, x) dx,`
- **Context:** 0= -W ′(u0), Systems (5) I
- **Transcription note:** clean mathematical typography

### F25. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
-(L_{v k} (u\frac{′}{0}, u_{0}, x))^{′} + L_{z k} (u^{′}
```

- **Source transcription:** `-(Lvk(u0′, u0, x))′ + Lzk(u′`
- **Context:** (5) I 0, u0, x) = 0, (6)
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F26. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,_{0} u_{0}, x) = 0,
```

- **Source transcription:** `0, u0, x) = 0,`
- **Context:** 0, u0, x))′ + Lzk(u′ -(Lvk(u′ (6) 0, u0, x). These equations form
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F27. equation-or-identity · PDF p.334 · `high`

$$
F[u] = L(u^{\\text{prime}}, u, x) dx,
$$

- **Source transcription:** `F[u] =L(u′, u, x) dx,`
- **Context:** those discussed above. We obtain the equations tional (1) by a more general functional of the form (3) one for each k. Here Lvk and Lzk represent the partial
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.334 · `high`

$$
L = L(v, z, x)
$$

- **Source transcription:** `L = L(v, z, x)`
- **Context:** where L = L(v, z, x) is a given function, sometimes
- **Transcription note:** clean mathematical typography

### F29. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(u^{′}
```

- **Source transcription:** `(u′`
- **Context:** derivatives of L with respect to the kth variables of u′ where L = L(v, z, x) is a given function, sometimes called the Lagrangian. Then F[u] can be interpreted as a system of coupled ordinary differential equations for
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F30. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
,_{0} u_{0}, x)
```

- **Source transcription:** `0, u0, x)`
- **Context:** 0, u0, x) = 0, (6) 0,..., um 0).
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F31. definition · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
u_{0} = (u^{1}
```

- **Source transcription:** `u0 = (u1`
- **Context:** a system of coupled ordinary differential equations for the “energy” (or “action”) of a given function u defined on the interval I. For a geometric example, put
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F32. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
g_{ij} (z)v^{i}v^{j})^{1 / 2} ,
```

- **Source transcription:** `gij(z)vivj)1/2,`
- **Context:** m \sum L(v, z, x) = (i,j=1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F33. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
L(v, z, x) = (_{i,j = 1}
```

- **Source transcription:** `L(v, z, x) = (i,j=1`
- **Context:** \sum gij(z)vivj)1/2, m
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F34. mathematical-expression · PDF p.334 · `medium`

$$
F[u]
$$

- **Source transcription:** `F[u]`
- **Context:** so that F[u] is the length of the curve u in the rieman-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F35. definition · PDF p.334 · `high`

$$
F[u_{0} + tw]
$$

- **Source transcription:** `F[u0 + tw]`
- **Context:** nian metric [I.3 §6.10] determined by the gij. When u0 define f (t) = is a curve of constant unit speed, the Euler-Lagrange
- **Transcription note:** clean mathematical typography

### F36. mathematical-expression · PDF p.334 · `medium`

$$
f (t)
$$

- **Source transcription:** `f (t)`
- **Context:** first example. We select a smooth function w as above, nian metric [I.3 §6.10] determined by the gij. When u0 F[u0 + tw], observe that f has a =
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F37. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
t)(0) =
```

- **Source transcription:** `t)(0) =`
- **Context:** (df /dt)(0) = 0. As in the previous calculation, we then
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F38. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{0}^{′}(u\frac{j}{0})^{′} = 0
```

- **Source transcription:** `0)′(uj0)′ = 0`
- **Context:** \sum 0)′′ + (uk Γk
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F39. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
)_{0}^{′′} +
```

- **Source transcription:** `0)′′ +`
- **Context:** m \sum 0)′ = 0 0)′(uj
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F40. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(u^{k}
```

- **Source transcription:** `(uk`
- **Context:** 0)′ = 0 0)′(uj Γk ij(ui
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F41. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(u_{ij}^{i}
```

- **Source transcription:** `ij(ui`
- **Context:** (uk Γk (k = 1,..., m) i,j=1
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F42. equation-or-identity · PDF p.334 · `high`

$$
(k = 1,..., m)
$$

- **Source transcription:** `(k = 1,..., m)`
- **Context:** Γk ij(ui i,j=1 ij, called Christoffel symbols,
- **Transcription note:** clean mathematical typography

### F43. mathematical-expression · PDF p.334 · `high`

$$
(-(L_{v})^{\\text{prime}}+ L_{z})w dx.
$$

- **Source transcription:** `(-(Lv)′+ Lz)w dx.`
- **Context:** df Lvw′+ Lzw dx = dt (0) = I
- **Transcription note:** clean mathematical typography

### F44. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
L_{v}w^{′}+ L_{z}w dx =
```

- **Source transcription:** `Lvw′+ Lzw dx =`
- **Context:** explicitly compute this derivative: df (-(Lv)′+ Lz)w dx. dt (0) =
- **Transcription note:** expression appears truncated

### F45. equation-or-identity · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
t (0) =
```

- **Source transcription:** `t (0) =`
- **Context:** Lvw′+ Lzw dx = (-(Lv)′+ Lz)w dx. I
- **Transcription note:** expression appears truncated

### F46. equation-or-identity · PDF p.334 · `high`

$$
i,j=1
$$

- **Source transcription:** `i,j=1`
- **Context:** ij(ui (k = 1,..., m) ij, called Christoffel symbols,
- **Transcription note:** clean mathematical typography

### F47. mathematical-expression · PDF p.334 · `medium`

$$
\partial L/\partial z
$$

- **Source transcription:** `∂L/∂z`
- **Context:** for certain expressions Γk Here, Lv and Lz stand for the partial derivatives ∂L/∂v that can be computed in terms of the gij. Solutions 0, u0, x). This expression
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F48. mathematical-expression · PDF p.334 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, u_{0 0}, x)
```

- **Source transcription:** `0, u0, x)`
- **Context:** and ∂L/∂z, evaluated at (u′ that can be computed in terms of the gij. Solutions 0, u0, x))′ + Lz(u′ -(Lv(u′
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F49. mathematical-expression · PDF p.335 · `high`

$$
m_{2}|v|^{2} -W(z),
$$

- **Source transcription:** `2m|v|2 -W(z),`
- **Context:** called geodesics. Thus, we have deduced that lengthminimizing curves are geodesics. A physical example is L(v, z, x) =1 for which the Euler-Lagrange equation is
- **Transcription note:** clean mathematical typography

### F50. equation-or-identity · PDF p.335 · `high`

$$
L(v, z, x) =^{1}
$$

- **Source transcription:** `L(v, z, x) =1`
- **Context:** minimizing curves are geodesics. 2m|v|2 -W(z), for which the Euler-Lagrange equation is mu′′
- **Transcription note:** clean mathematical typography

### F51. equation-or-identity · PDF p.335 · `high`

$$
F[u] = L(\nabla u, u, x) dx,
$$

- **Source transcription:** `F[u] =L(∇u, u, x) dx,`
- **Context:** itable, to replace the area functional (7) by the general expression (9) U
- **Transcription note:** clean mathematical typography

### F52. equation-or-identity · PDF p.335 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= -\nabla _{0}W(u_{0}).
```

- **Source transcription:** `0= -∇W(u0).`
- **Context:** for which the Euler-Lagrange equation is mu′′ This is Newton’s second law of motion for a particle in Rmmoving under the influence of the potential
- **Transcription note:** clean mathematical typography

### F53. equation-or-identity · PDF p.335 · `high`

$$
-div(\nabla _{v}L(\nabla u_{0}, u_{0}, x)) + L_{z}(\nabla u_{0}, u_{0}, x) = 0.
$$

- **Source transcription:** `-div(∇vL(∇u0, u0, x)) + Lz(∇u0, u0, x) = 0.`
- **Context:** ing that u0 is a minimizer, subject to given boundary conditions, we deduce the Euler-Lagrange equation (10) This is a nonlinear PDE that a minimizer must satisfy.
- **Transcription note:** clean mathematical typography

### F54. definition · PDF p.335 · `high`

$$
|_{2}v|^{2} + G(z),
$$

- **Source transcription:** `2|v|2 + G(z),`
- **Context:** This is a nonlinear PDE that a minimizer must satisfy. A given PDE is called variational if it has this form. If, for example, we take L(v, z, x) = the corresponding Euler-Lagrange equation is the non-
- **Transcription note:** clean mathematical typography

### F55. definition · PDF p.335 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
L(v, z, x) =
```

- **Source transcription:** `L(v, z, x) =`
- **Context:** A given PDE is called variational if it has this form. 2|v|2 + G(z), the corresponding Euler-Lagrange equation is the nonlinear Poisson equation
- **Transcription note:** expression appears truncated

### F56. equation-or-identity · PDF p.335 · `high`

$$
\text{where} g = G^{\\text{prime}} \text{and} \Delta \Delta uu = = g(u),
$$

- **Source transcription:** `where g = G′and ΔΔuu = = g(u),`
- **Context:** the corresponding Euler-Lagrange equation is the nonlinear Poisson equation k=1uxkxkis the laplacian [I.3 §5.4] of u. We have shown that this impor-
- **Transcription note:** clean mathematical typography

### F57. equation-or-identity · PDF p.335 · `high`

$$
u_{k = 1 x k x k}
$$

- **Source transcription:** `k=1uxkxk`
- **Context:** n where g = G′and Δu = cian [I.3 §5.4] of u. We have shown that this important PDE is variational. This is a valuable insight, since
- **Transcription note:** clean mathematical typography

### F58. equation-or-identity · PDF p.335 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
F[u] =
```

- **Source transcription:** `F[u] =`
- **Context:** ers (or other critical points) of the functional F[u] =
- **Transcription note:** expression appears truncated

### F59. mathematical-expression · PDF p.335 · `high`

$$
|\nabla _{2}u|^{2} + G(u) dx.
$$

- **Source transcription:** `2|∇u|2 + G(u) dx.`
- **Context:** we can then find solutions by constructing minimizers (or other critical points) of the functional F[u] = U Further Issues in the Calculus of Variations
- **Transcription note:** clean mathematical typography

### F60. equation-or-identity · PDF p.335 · `high`

$$
F[u] = (1 + |\nabla u|^{2})^{1 / 2} dx.
$$

- **Source transcription:** `F[u] =(1 + |∇u|2)1/2dx.`
- **Context:** dimensional curved surface with a boundary equal to the graph of g. The area of this surface is U Let us assume that a particular function u0 minimizes
- **Transcription note:** clean mathematical typography

### F61. equation-or-identity · PDF p.335 · `high`

$$
f(t) = F[u_{0} + tw],
$$

- **Source transcription:** `f(t) = F[u0 + tw],`
- **Context:** Yet again we proceed by writing f(t) = F[u0 + tw],
- **Transcription note:** clean mathematical typography

### F62. mathematical-expression · PDF p.335 · `high`

$$
(1 + |\nabla \nabla uu\frac{0}{0}|^{2})^{1 / 2}
$$

- **Source transcription:** `(1 + |∇∇uu00|2)1/2`
- **Context:** differentiating with respect to t, and so on. After some calculation we eventually discover that within the region U, where “div” denotes the divergence operator. This nonlinear PDE is the minimal surface
- **Transcription note:** clean mathematical typography

### F63. equation-or-identity · PDF p.335 · `high`

$$
f = f (t)
$$

- **Source transcription:** `f = f (t)`
- **Context:** Many issues remain. For example, if f = f (t) has a
- **Transcription note:** clean mathematical typography

### F64. inequality · PDF p.335 · `medium`

$$
(df/dt)(t_{0}) = 0, but also that (d^{2}f/dt^{2})(t_{0}) \ge 0.
$$

- **Source transcription:** `(df/dt)(t0) = 0, but also that (d2f/dt2)(t0) ⩾0.`
- **Context:** Many issues remain. For example, if f = f (t) has a local minimum at a point t0, then we know not only The attentive reader will correctly guess that a generalization of this observation, called computing the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F65. mathematical-expression · PDF p.336 · `high`

$$
p^{- 1} (x)
$$

- **Source transcription:** `p-1(x)`
- **Context:** ous map p : E →X, such that the inverse image p-1(x)
- **Transcription note:** clean mathematical typography

### F66. mathematical-expression · PDF p.336 · `high`

$$
p : E \to X
$$

- **Source transcription:** `p : E →X`
- **Context:** ous map p : E →X, such that the inverse image p-1(x)
- **Transcription note:** clean mathematical typography

### F67. definition · PDF p.336 · `high`

$$
\mathbb{R}^{n} \times U
$$

- **Source transcription:** `Rn×U`
- **Context:** of U is homeomorphic to Rn×U (this property is called
- **Transcription note:** clean mathematical typography

### F68. definition · PDF p.336 · `high`

$$
\mathbb{R}^{n} \times X
$$

- **Source transcription:** `Rn×X`
- **Context:** local triviality). The most obvious vector bundle of rank end our discussion here, in the hope that our excessive demands upon the reader’s attention have been this is called the trivial bundle. However, the interest-
- **Transcription note:** clean mathematical typography

### F69. definition · PDF p.336 · `high`

$$
p(v, x) = x;
$$

- **Source transcription:** `p(v, x) = x;`
- **Context:** local triviality). The most obvious vector bundle of rank end our discussion here, in the hope that our excessive demands upon the reader’s attention have been this is called the trivial bundle. However, the interest-
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.333-336 · `medium`

(1 + (u ′ (1 + (u ′ 0) 2) 1 / 2 I I This identity holds for all functions w with the properties specified above, and consequently ′ u ′ u ′′ 0) 2) 3 / 2 = 0 (2) = (1 + (u ′ (1 + (u ′ 0) 2) 1 / 2 everywhere on the interval I.

### T2. Theory statement · PDF p.333-336 · `high`

The Euler-Lagrange equation (4) is then mu ′′ 0 = - W ′ (u 0), which is Newton’s second law of motion.

### T3. Theory statement · PDF p.333-336 · `high`

The calculus of variations provides us with an elegant derivation of this fundamental law of physics.

### T4. Theory statement · PDF p.333-336 · `high`

This is Newton’s second law of motion for a particle in R m moving under the influence of the potential energy W.

### T5. Formula / identity · PDF p.333-336 · `medium`

The left-hand side turns out to be a formula for (twice) the mean curvature of the graph of u 0.

### T6. Theory statement · PDF p.333-336 · `medium`

Many of the objects that mathematicians consider most important have an underlying variational principle of some kind.


## Mathematical concept inventory

- **Lawrence C. Evans — Lawrence C. Evans** · PDF p.333
- **calculus of variations — variations的calculus** · PDF p.333
- **functional — functional** · PDF p.333
- **Euler-Lagrange equation — Euler-Lagrange 方程** · PDF p.334
- **Newton’s second law of motion — motion的Newton’s second law** · PDF p.334
- **curvature — 曲率** · PDF p.334
- **Lagrangian — Lagrangian** · PDF p.334
- **system — 系统** · PDF p.334
- **Christoffel symbols — Christoffel symbols** · PDF p.334
- **geodesics — geodesics** · PDF p.335
- **length- — length** · PDF p.335
- **minimizing curves are geodesics — minimizing 曲线是 geodesics** · PDF p.335
- **partial — partial** · PDF p.335
- **minimal surface — minimal surface** · PDF p.335
- **equation — 方程** · PDF p.335
- **mean curvature — 含义曲率** · PDF p.335
- **a minimal surface has — minimal surface 具有** · PDF p.335
- **zero mean curvature everywhere — zero 含义曲率 everywhere** · PDF p.335
- **variational — variational** · PDF p.335
- **non- — non** · PDF p.335
- **linear Poisson equation — 线性 Poisson 方程** · PDF p.335
- **first — first** · PDF p.335
- **variation — variation** · PDF p.335
- **second variation — second variation** · PDF p.335
- **tangent plane — tangent plane** · PDF p.336
- **vector bundle of rank — rank的vector bundle** · PDF p.336
- **local triviality — 局部 triviality** · PDF p.336
- **trivial bundle — trivial bundle** · PDF p.336

## Expanded source cross-references

### R1. Partial Differential Equations (I.3 §5.4)

- **Chinese title:** 偏微分方程
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-5-4-partial-differential-equations-ae45c9a`
- **Occurrences:** 1
- **Evidence PDF pages:** 335
> k = 1 u x k x k is the laplacian [I.3 §5.4] of u. We have shown that this important PDE is variational. This is a valuable insight, since

### R2. Riemannian Metrics (I.3 §6.10)

- **Chinese title:** Riemannian Metrics
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-6-10-riemannian-metrics-47fe301`
- **Occurrences:** 1
- **Evidence PDF pages:** 334
> so that F[u] is the length of the curve u in the riemannian metric [I.3 §6.10] determined by the g ij. When u 0 is a curve of constant unit speed, the Euler-Lagrange


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
