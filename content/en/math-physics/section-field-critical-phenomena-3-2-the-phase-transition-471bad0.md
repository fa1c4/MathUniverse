---
id: section-field-critical-phenomena-3-2-the-phase-transition-471bad0
lang: en
name: The Phase Transition
name_other: 相变
name_cn: 相变
name_en: The Phase Transition
kind: section
kind_label: Source section
branch: math-physics
branch_name: Mathematical Physics
summary: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “The Phase Transition.” It is indexed as part of Mathematical Physics and connected to
  the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“相变”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“临界现象的概率模型”以及数学物理知识体系中的位置。
summary_en: Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions,
  examples, and conceptual relationships for “The Phase Transition.” It is indexed as part of Mathematical Physics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- path
- connected
- component
- cluster
- degree
- neighbors
- limiting
- distribution
- subcritical phase
- supercritical phase
key_ideas: []
questions:
- Which mathematical structures encode physical laws?
- Which conservation laws follow from symmetry?
- How can physical predictions be made rigorous?
section: IV.25 §3.2
book_page: 660
book_page_end: 661
pdf_page: 683
pdf_page_end: 684
author: Gordon Slade
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#f97316'
keywords:
- 相变
- The Phase Transition
- IV.25 §3.2
- 临界现象的概率模型
- Probabilistic Models of Critical Phenomena
- path
- connected
- component
- cluster
- degree
- neighbors
- limiting
- distribution
- subcritical phase
- supercritical phase
source_synopsis_en: ''
outline: []
parent: section-field-critical-phenomena-3-random-graphs-2984feb
parent_article: field-critical-phenomena
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 46858e73aea62c2b78e2a603e1cf3038606c4f09cd29ccbdd1f18baf982c258b
source_character_count: 4191
content_path: en/math-physics/section-field-critical-phenomena-3-2-the-phase-transition-471bad0.md
relations:
- target: section-field-critical-phenomena-3-random-graphs-2984feb
  type: belongs_to
  label: belongs to
  note: The Phase Transition is a source-section node nested under Random Graphs.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-field-critical-phenomena-3-2-the-phase-transition-471bad0
definition_count: 4
theory_statement_count: 2
formula_count: 17
concept_marker_count: 11
expanded_reference_count: 0
formula_confidence:
  medium: 3
  high: 14
---

# The Phase Transition

> 中文：**相变**

## Overview

Within “Probabilistic Models of Critical Phenomena,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “The Phase Transition.” It is indexed as part of Mathematical Physics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Mathematical Physics**
- Source location: **IV.25 §3.2**
- Printed page: **660**
- PDF page: **683**
- Author: **Gordon Slade**
- Parent article: **Probabilistic Models of Critical Phenomena** / 临界现象的概率模型

## Guiding questions

- Which mathematical structures encode physical laws?
- Which conservation laws follow from symmetry?
- How can physical predictions be made rigorous?

## Direct connections

- **belongs to** → **Random Graphs**: The Phase Transition is a source-section node nested under Random Graphs.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Phase Transition: complete mathematical theory card

> 中文: **The Phase Transition**

## Source and coverage

- **Source location:** IV.25 §3.2
- **Branch:** math-physics
- **Definition statements:** 4
- **Theory statements:** 2
- **Formulae:** 17
- **Concept markers:** 11
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. connected

- **Chinese term:** connected
- **Evidence:** PDF p.683-684; confidence `medium`

(If the vertices are represented by points and the edges by lines, then a path is a way of getting from x to y by traveling along the lines.) If x and y are joined by a path, then they are said to be connected.

### D2. connected

- **Chinese term:** connected
- **Evidence:** PDF p.683-684; confidence `medium`

Branches of Mathematics from 1, the value it takes when no edges are present and every cluster consists of a single vertex, to n, when there is just one connected cluster consisting of all the vertices.

### D3. neighbors

- **Chinese term:** neighbors
- **Evidence:** PDF p.683-684; confidence `medium`

This means the number of neighbors of x, that is, other vertices that are directly linked to x by a single edge.

### D4. subcritical phase

- **Chinese term:** subcritical 相
- **Evidence:** PDF p.683-684; confidence `high`

The small clusters present for p < p c correspond to what is called a subcritical phase, whereas in the so-called supercritical phase, where p > p c, there is a “giant cluster” whose size is of the same order of magnitude as the entire graph (see figure 4).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.683 · `medium`

$$
p(n -1).
$$

- **Source transcription:** `p(n -1).`
- **Context:** so the expected degree of any given vertex is p(n -1).
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.683 · `medium`

$$
/(n-1)
$$

- **Source transcription:** `/(n-1)`
- **Context:** When p is less than 1/(n-1), each vertex has, on aver-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.683 · `medium`

$$
1/(n -1)
$$

- **Source transcription:** `1/(n -1)`
- **Context:** 1/(n -1), it has, again on average, more than one. This
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.683 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 1/(n-1)
```

- **Source transcription:** `= 1/(n-1)`
- **Context:** suggests that pc = 1/(n-1) will be a critical value, with
- **Transcription note:** clean mathematical typography

### F5. mathematical-expression · PDF p.683 · `high`

$$
(1 + \varepsilon )
$$

- **Source transcription:** `(1 + ε)`
- **Context:** write p = pc(1 + ε), with ε a fixed number between
- **Transcription note:** clean mathematical typography

### F6. equation-or-identity · PDF p.683 · `high`

$$
-1 \text{and} +1, \text{then} \varepsilon = p(n -1) -1. \text{since} p(n -1)
$$

- **Source transcription:** `-1 and +1, then ε = p(n -1) -1. Since p(n -1)`
- **Context:** This is indeed the case. If we set pc = 1/(n -1) and write p = pc(1 + ε), with ε a fixed number between the average degree of each vertex, ε is a measure of how much the average degree differs from 1. Erd˝os and
- **Transcription note:** clean mathematical typography

### F7. inequality · PDF p.683 · `high`

$$
An2\varepsilon ^{- 2 2 / 3} \log n ififif \varepsilon \varepsilon < \varepsilon > = 0 0 0,.,
$$

- **Source transcription:** `An2ε-22/3log nififif ε ε < ε > = 0 0 0,.,`
- **Context:** to infinity, ⎧ The A in the above formula is not a constant but a certain random variable that is independent of n (the dis-
- **Transcription note:** clean mathematical typography

### F8. limit · PDF p.683 · `high`

$$
an^{2 / 3}
$$

- **Source transcription:** `an2/3`
- **Context:** an2/3and bn2/3. To put it another way, A is the limiting
- **Transcription note:** clean mathematical typography

### F9. limit · PDF p.683 · `high`

$$
bn^{2 / 3}
$$

- **Source transcription:** `bn2/3`
- **Context:** an2/3and bn2/3. To put it another way, A is the limiting
- **Transcription note:** clean mathematical typography

### F10. probability · PDF p.683 · `high`

$$
n^{- 2 / 3} N
$$

- **Source transcription:** `n-2/3N`
- **Context:** distribution of the quantity n-2/3N when ε = 0.
- **Transcription note:** clean mathematical typography

### F11. probability · PDF p.683 · `high`

$$
\varepsilon = 0.
$$

- **Source transcription:** `ε = 0.`
- **Context:** distribution of the quantity n-2/3N when ε = 0.
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.683 · `high`

$$
n, n^{2 / 3}
$$

- **Source transcription:** `n, n2/3`
- **Context:** the functions log n, n2/3, and n, for large n. The small
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.684 · `high`

$$
n^{1 / 3}
$$

- **Source transcription:** `n1/3`
- **Context:** is independent of n when ε < 0, grows like n1/3when
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.684 · `high`

$$
\varepsilon > 0.
$$

- **Source transcription:** `ε > 0.`
- **Context:** of magnitude n as the entire system—when ε > 0.
- **Transcription note:** clean mathematical typography

### F15. probability · PDF p.684 · `high`

$$
P_{k}(p)
$$

- **Source transcription:** `Pk(p)`
- **Context:** let Pk(p) denote the probability that the cluster con-
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.684 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, P_{k}(p)
```

- **Source transcription:** `, Pk(p)`
- **Context:** ever, at the critical point p = pc, Pk(p) decays like
- **Transcription note:** clean mathematical typography

### F17. equation-or-identity · PDF p.684 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= (1/n)
```

- **Source transcription:** `= (1/n)`
- **Context:** has a sharp threshold, at pconn = (1/n) log n, in the
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.683-684 · `medium`

The A in the above formula is not a constant but a certain random variable that is independent of n (the distribution of which we have not specified here).

### T2. Formula / identity · PDF p.683-684 · `medium`

When ε = 0 and n is large, the formula will tell us, for any a < b, the approximate probability that N lies between an 2 / 3 and bn 2 / 3.


## Mathematical concept inventory

- **path — path** · PDF p.683
- **connected — connected** · PDF p.683
- **component — component** · PDF p.683
- **cluster — cluster** · PDF p.683
- **degree — degree** · PDF p.683
- **neighbors — neighbors** · PDF p.683
- **limiting — limiting** · PDF p.683
- **distribution — 分布** · PDF p.683
- **subcritical phase — subcritical 相** · PDF p.683
- **supercriti- — supercriti** · PDF p.683
- **cal phase — cal 相** · PDF p.683

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
