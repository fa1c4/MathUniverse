---
id: section-application-algorithm-design-6-web-search-and-eigenvectors-c730121
lang: en
name: Web Search and Eigenvectors
name_other: Web 搜索与特征向量
name_cn: Web 搜索与特征向量
name_en: Web Search and Eigenvectors
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “The Mathematics of Algorithm Design,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Web Search and Eigenvectors.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“Web 搜索与特征向量”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“算法设计的数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Algorithm Design,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Web Search and Eigenvectors.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- search engines
- ranking
- definition
- link analysis
- The New York Times
- The Financial Times
- authority weight
- hub weight
- PageRank
- weight
- view
- a matrix M with one row and one column for each page under consideration
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.5 §6
book_page: 875
book_page_end: 877
pdf_page: 898
pdf_page_end: 900
author: Jon Kleinberg
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- Web 搜索与特征向量
- Web Search and Eigenvectors
- VII.5 §6
- 算法设计的数学
- The Mathematics of Algorithm Design
- search engines
- ranking
- definition
- link analysis
- The New York Times
- The Financial Times
- authority weight
- hub weight
- PageRank
- weight
- view
- a matrix M with one row and one column for each page under consideration
source_synopsis_en: ''
outline: []
parent: application-algorithm-design
parent_article: application-algorithm-design
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: ee8be4f3febee1ac0ebe583c691776715841f3dc7ec4262b3d25e9870e273872
source_character_count: 7291
content_path: en/applications/section-application-algorithm-design-6-web-search-and-eigenvectors-c730121.md
relations:
- target: application-algorithm-design
  type: belongs_to
  label: belongs to
  note: Web Search and Eigenvectors is a source-section node nested under Mathematics of Algorithm Design.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Web Search and Eigenvectors to Eigenvalues and Eigenvectors (I.3 §4.3); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 899
  count: 1
  evidence_en:
  - as an algorithm for computing the principal eigenvector [I.3 §4.3] of a particular matrix; this both establishes the convergence
    of the process and characterizes
math_content_version: 0.5.0
source_catalog_id: section-application-algorithm-design-6-web-search-and-eigenvectors-c730121
definition_count: 3
theory_statement_count: 1
formula_count: 2
concept_marker_count: 12
expanded_reference_count: 1
formula_confidence:
  low: 2
---

# Web Search and Eigenvectors

> 中文：**Web 搜索与特征向量**

## Overview

Within “The Mathematics of Algorithm Design,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Web Search and Eigenvectors.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.5 §6**
- Printed page: **875**
- PDF page: **898**
- Author: **Jon Kleinberg**
- Parent article: **Mathematics of Algorithm Design** / 算法设计的数学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematics of Algorithm Design**: Web Search and Eigenvectors is a source-section node nested under Mathematics of Algorithm Design.
- **book cross-reference** → **Eigenvalues and Eigenvectors**: The source explicitly points from Web Search and Eigenvectors to Eigenvalues and Eigenvectors (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Web Search and Eigenvectors: complete mathematical theory card

> 中文: **Web Search and Eigenvectors**

## Source and coverage

- **Source location:** VII.5 §6
- **Branch:** applications
- **Definition statements:** 3
- **Theory statements:** 1
- **Formulae:** 2
- **Concept markers:** 12
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. ranking

- **Chinese term:** ranking
- **Evidence:** PDF p.898-900; confidence `medium`

For the search engine ranking problem, on the other hand, formalizing the goal is a large part of the challenge—what do we mean by the “best” page on a topic?

### D2. definition

- **Chinese term:** 定义
- **Evidence:** PDF p.898-900; confidence `medium`

In other words, an algorithm to rank Web pages is really providing a definition of the quality of a Web page as well as the means to evaluate this definition.

### D3. a matrix M with one row and one column for each page under consideration

- **Chinese term:** each page under consideration的matrix M 一 row与一 column
- **Evidence:** PDF p.898-900; confidence `medium`

Suppose we define a matrix M with one row and one column for each page under consideration; the (i, j) entry equals 1 if page i links to page j, and it equals 0 otherwise.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. matrix · PDF p.899 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a = (M^{T}(M(M^{T}(M \cdot \cdot \cdot (M^{T}(Ma_{0})) \cdot \cdot \cdot )))) =
```

- **Source transcription:** `a = (MT(M(MT(M · · · (MT(Ma0)) · · ·)))) =`
- **Context:** the transpose of the matrix M.) Running these updates n times each from starting vectors a0 and h0, we (MTM)na0. This is the power-iteration method for computing the principal eigenvector of MTM, in which
- **Transcription note:** expression appears truncated

### F2. mathematical-expression · PDF p.899 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
M)^{n}a_{0}
```

- **Source transcription:** `M)na0`
- **Context:** (MTM)na0. This is the power-iteration method for
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.898-900 · `medium`

The Influence of Mathematics “principle of repeated improvement” uses the information contained in a set of page-quality estimates to produce a more refined set of estimates.


## Mathematical concept inventory

- **search engines — 搜索 engines** · PDF p.899
- **ranking — ranking** · PDF p.899
- **definition — 定义** · PDF p.899
- **link analysis — link 分析** · PDF p.899
- **The New York Times — 新 York Times** · PDF p.899
- **The Financial Times — Financial Times** · PDF p.899
- **authority weight — authority weight** · PDF p.899
- **hub weight — hub weight** · PDF p.899
- **PageRank — PageRank** · PDF p.900
- **weight — weight** · PDF p.900
- **view — view** · PDF p.900
- **a matrix M with one row and one column for each page under consideration — each page under consideration的matrix M 一 row与一 column** · PDF p.898

## Expanded source cross-references

### R1. Eigenvalues and Eigenvectors (I.3 §4.3)

- **Chinese title:** Eigenvalues and Eigenvectors
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-4-3-eigenvalues-and-eigenvectors-49008f3`
- **Occurrences:** 1
- **Evidence PDF pages:** 899
> as an algorithm for computing the principal eigenvector [I.3 §4.3] of a particular matrix; this both establishes the convergence of the process and characterizes


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
