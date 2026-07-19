---
id: section-field-algebraic-geometry-10-classification-of-curves-3ce7026
lang: en
name: Classification of Curves
name_other: 曲线的分类
name_cn: 曲线的分类
name_en: Classification of Curves
kind: section
kind_label: Source section
branch: geometry
branch_name: Geometry
summary: Within “Algebraic Geometry,” this section studies classification, equivalence, and the invariants used to distinguish
  objects for “Classification of Curves.” It is indexed as part of Geometry and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
summary_cn: 本节围绕“曲线的分类”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“代数几何”以及几何知识体系中的位置。
summary_en: Within “Algebraic Geometry,” this section studies classification, equivalence, and the invariants used to distinguish
  objects for “Classification of Curves.” It is indexed as part of Geometry and connected to the source hierarchy and every
  explicit cross-reference detected in the book.
intuition: ''
objects:
- discrete
- invariants
- genus
- Riemann
- sphere
- hyperelliptic
key_ideas: []
questions:
- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?
section: IV.4 §10
book_page: 369
book_page_end: 371
pdf_page: 392
pdf_page_end: 394
author: János Kollár
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#38bdf8'
keywords:
- 曲线的分类
- Classification of Curves
- IV.4 §10
- 代数几何
- Algebraic Geometry
- discrete
- invariants
- genus
- Riemann
- sphere
- hyperelliptic
source_synopsis_en: ''
outline: []
parent: field-algebraic-geometry
parent_article: field-algebraic-geometry
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: bfe31ce09d145c4aa7429c5bf5ce4d220e8033dce843c8185edbb07cf1485c32
source_character_count: 5803
content_path: en/geometry/section-field-algebraic-geometry-10-classification-of-curves-3ce7026.md
relations:
- target: field-algebraic-geometry
  type: belongs_to
  label: belongs to
  note: Classification of Curves is a source-section node nested under Algebraic Geometry.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: field-differential-topology
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Classification of Curves to Differential Topology (IV.7); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 393
  count: 1
  evidence_en:
  - us that we get a sphere with a certain number of handles attached (see differential topology [IV.7]). The genus of the
    curve is defined to be the number of these
- target: concept-elliptic-curves
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Classification of Curves to Elliptic Curves (III.21); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 393
  count: 1
  evidence_en:
  - f(x) , where f has degree 3. Genus-1 curves are usually called elliptic curves [III.21], since they first appeared (in
    the guise of elliptic integrals) in connec-
- target: field-moduli-spaces-field
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Classification of Curves to Moduli Spaces (IV.8); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 393
  count: 1
  evidence_en:
  - another algebraic variety, called the moduli space [IV.8]. Moreover, we would like the variety used for this parametrization
    to be chosen as economically as pos-
math_content_version: 0.5.0
source_catalog_id: section-field-algebraic-geometry-10-classification-of-curves-3ce7026
definition_count: 4
theory_statement_count: 1
formula_count: 13
concept_marker_count: 6
expanded_reference_count: 3
formula_confidence:
  high: 8
  medium: 4
  low: 1
---

# Classification of Curves

> 中文：**曲线的分类**

## Overview

Within “Algebraic Geometry,” this section studies classification, equivalence, and the invariants used to distinguish objects for “Classification of Curves.” It is indexed as part of Geometry and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Geometry**
- Source location: **IV.4 §10**
- Printed page: **369**
- PDF page: **392**
- Author: **János Kollár**
- Parent article: **Algebraic Geometry** / 代数几何

## Guiding questions

- How do local and global geometry interact?
- How does curvature control shape?
- How can geometric objects be classified?

## Direct connections

- **belongs to** → **Algebraic Geometry**: Classification of Curves is a source-section node nested under Algebraic Geometry.
- **book cross-reference** → **Differential Topology**: The source explicitly points from Classification of Curves to Differential Topology (1 aggregated occurrence).
- **book cross-reference** → **Elliptic Curves**: The source explicitly points from Classification of Curves to Elliptic Curves (1 aggregated occurrence).
- **book cross-reference** → **Moduli Spaces**: The source explicitly points from Classification of Curves to Moduli Spaces (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Classification of Curves: complete mathematical theory card

> 中文: **Classification of Curves**

## Source and coverage

- **Source location:** IV.4 §10
- **Branch:** geometry
- **Definition statements:** 4
- **Theory statements:** 1
- **Formulae:** 13
- **Concept markers:** 6
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. invariants

- **Chinese term:** 不变量
- **Evidence:** PDF p.392-394; confidence `medium`

Such integers are called discrete invariants.

### D2. genus

- **Chinese term:** 亏格
- **Evidence:** PDF p.392-394; confidence `high`

The genus of the curve is defined to be the number of these handles (that is, the genus of the corresponding surface).

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.392-394; confidence `medium`

To see what this means in practice, let us look at some examples.

### D4. sphere

- **Chinese term:** sphere
- **Evidence:** PDF p.392-394; confidence `medium`

(This means that y takes two different values for each x, the positive and negative square roots of x(x - 1)(x - 2), but if one moves x about, one can let y vary in a continuous way.) The sphere minus two slits is topologically like a cylinder, hence the complex cubic is glued together from two cylinders.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.393 · `high`

$$
y^{2} = f(x)
$$

- **Source transcription:** `y2= f(x)`
- **Context:** equation y2= f(x), where f has degree 3. What is the
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.393 · `high`

$$
y^{2} = x(x -1)(x -2).
$$

- **Source transcription:** `y2= x(x -1)(x -2).`
- **Context:** Consider the special case y2= x(x -1)(x -2).
- **Transcription note:** clean mathematical typography

### F3. inequality · PDF p.393 · `high`

$$
0 \le x \le
$$

- **Source transcription:** `0 ⩽x ⩽`
- **Context:** 0 ⩽x ⩽1 and the half line 2 ⩽x ⩽+∞from the Rie-
- **Transcription note:** clean mathematical typography

### F4. inequality · PDF p.393 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\le x \le +\infty
```

- **Source transcription:** `⩽x ⩽+∞`
- **Context:** 0 ⩽x ⩽1 and the half line 2 ⩽x ⩽+∞from the Rie-
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.393 · `medium`

$$
x(x -1)(x -2)
$$

- **Source transcription:** `x(x -1)(x -2)`
- **Context:** 0 ⩽x ⩽1 and the half line 2 ⩽x ⩽+∞from the Rie- \int mann sphere, then the function y = has two branches. (This means that y takes two differ-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.393 · `high`

$$
(d_{2} -1)(d -2)
$$

- **Source transcription:** `2(d -1)(d -2)`
- **Context:** 2(d -1)(d -2), but I find this hard to see
- **Transcription note:** clean mathematical typography

### F7. equation-or-identity · PDF p.393 · `high`

$$
y = x^{2}
$$

- **Source transcription:** `y = x2`
- **Context:** by an equation y = x2. The polynomial map t ↦(t, t2),
- **Transcription note:** clean mathematical typography

### F8. mathematical-expression · PDF p.393 · `high`

$$
t \mapsto (t, t^{2}),
$$

- **Source transcription:** `t ↦(t, t2),`
- **Context:** by an equation y = x2. The polynomial map t ↦(t, t2),
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.393 · `medium`

$$
f(x), \text{where} f
$$

- **Source transcription:** `f(x), where f`
- **Context:** Genus 2. Every curve of genus 2 can be given by an equation of the form y2 = degree 5. (These curves are singular at infinity.) More
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F10. mathematical-expression · PDF p.393 · `medium`

$$
(x, y) \mapsto x
$$

- **Source transcription:** `(x, y) ↦x`
- **Context:** with its inverse (x, y) ↦x, shows that this parabola is
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F11. equation-or-identity · PDF p.393 · `high`

$$
y = x^{3}
$$

- **Source transcription:** `y = x3`
- **Context:** ing is that y = x3is the wrong cubic to look at. It is
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.394 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x, y) \mapsto (-x, \pm
```

- **Source transcription:** `(x, y) ↦(-x, ±`
- **Context:** tic curve y2 not form a separate family. One can move continuously from any hyperelliptic curve to a general curve of the (An unusual feature of elliptic curves is that they all
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F13. mathematical-expression · PDF p.394 · `medium`

$$
\mathbb{C} \ {0, 1}.
$$

- **Source transcription:** `C \ {0, 1}.`
- **Context:** tations of a three-element set) on the set C \ {0, 1}.
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.392-394 · `medium`

The polynomial map t ↦ (t, t 2), with its inverse (x, y) ↦ x, shows that this parabola is isomorphic to a line, so again has genus 0.


## Mathematical concept inventory

- **discrete — 离散** · PDF p.393
- **invariants — 不变量** · PDF p.393
- **genus — 亏格** · PDF p.393
- **Riemann — 黎曼** · PDF p.393
- **sphere — sphere** · PDF p.393
- **hyperelliptic — hyperelliptic** · PDF p.393

## Expanded source cross-references

### R1. Elliptic Curves (III.21)

- **Chinese title:** 椭圆曲线
- **Graph node:** `concept-elliptic-curves`
- **Occurrences:** 1
- **Evidence PDF pages:** 393
> f(x), where f has degree 3. Genus-1 curves are usually called elliptic curves [III.21], since they first appeared (in the guise of elliptic integrals) in connec-

### R2. Differential Topology (IV.7)

- **Chinese title:** 微分拓扑
- **Graph node:** `field-differential-topology`
- **Occurrences:** 1
- **Evidence PDF pages:** 393
> us that we get a sphere with a certain number of handles attached (see differential topology [IV.7]). The genus of the curve is defined to be the number of these

### R3. Moduli Spaces (IV.8)

- **Chinese title:** 模空间理论
- **Graph node:** `field-moduli-spaces-field`
- **Occurrences:** 1
- **Evidence PDF pages:** 393
> another algebraic variety, called the moduli space [IV.8]. Moreover, we would like the variety used for this parametrization to be chosen as economically as pos-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
