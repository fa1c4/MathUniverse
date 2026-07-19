---
id: section-application-network-traffic-5-flow-control-in-the-internet-505ff85
lang: en
name: Flow Control in the Internet
name_other: 互联网中的流量控制
name_cn: 互联网中的流量控制
name_en: Flow Control in the Internet
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “The Mathematics of Traffic in Networks,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Flow Control in the Internet.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“互联网中的流量控制”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“网络流量数学”以及跨学科应用知识体系中的位置。
summary_en: Within “The Mathematics of Traffic in Networks,” this section develops the topic's definitions, questions, examples,
  and conceptual relationships for “Flow Control in the Internet.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- transmission control protocol
- sequence numbers
- sliding window
- congestion window
- round-trip time
- slack variables
- utility
- function
- concave
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.4 §5
book_page: 868
book_page_end: 870
pdf_page: 891
pdf_page_end: 893
author: Frank Kelly
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 互联网中的流量控制
- Flow Control in the Internet
- VII.4 §5
- 网络流量数学
- The Mathematics of Traffic in Networks
- transmission control protocol
- sequence numbers
- sliding window
- congestion window
- round-trip time
- slack variables
- utility
- function
- concave
source_synopsis_en: ''
outline: []
parent: application-network-traffic
parent_article: application-network-traffic
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: 81d159bbfba5573b7d858b3b3aca0866ae9a63df17fa55a9a3669bab4c41999c
source_character_count: 12058
content_path: en/applications/section-application-network-traffic-5-flow-control-in-the-internet-505ff85.md
relations:
- target: application-network-traffic
  type: belongs_to
  label: belongs to
  note: Flow Control in the Internet is a source-section node nested under Mathematics of Traffic in Networks.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
math_content_version: 0.5.0
source_catalog_id: section-application-network-traffic-5-flow-control-in-the-internet-505ff85
definition_count: 4
theory_statement_count: 1
formula_count: 31
concept_marker_count: 9
expanded_reference_count: 0
formula_confidence:
  high: 26
  medium: 2
  low: 3
---

# Flow Control in the Internet

> 中文：**互联网中的流量控制**

## Overview

Within “The Mathematics of Traffic in Networks,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Flow Control in the Internet.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.4 §5**
- Printed page: **868**
- PDF page: **891**
- Author: **Frank Kelly**
- Parent article: **Mathematics of Traffic in Networks** / 网络流量数学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematics of Traffic in Networks**: Flow Control in the Internet is a source-section node nested under Mathematics of Traffic in Networks.

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Flow Control in the Internet: complete mathematical theory card

> 中文: **Flow Control in the Internet**

## Source and coverage

- **Source location:** VII.4 §5
- **Branch:** applications
- **Definition statements:** 4
- **Theory statements:** 1
- **Formulae:** 31
- **Concept markers:** 9
- **Explicit references:** 0

## Rigorous definitions and definitional statements

### D1. sliding window

- **Chinese term:** sliding window
- **Evidence:** PDF p.891-893; confidence `high`

The source keeps a copy of each packet sent until it has been positively acknowledged; these copies form what is called a sliding window, and allow packets lost in transfer to be sent again by the source.

### D2. Definition 2

- **Chinese term:** Definition 2
- **Evidence:** PDF p.891-893; confidence `medium`

Suppose that a network consists of a set of nodes connected by directed links, like the network illustrated in figure 1.

### D3. sliding window

- **Chinese term:** sliding window
- **Evidence:** PDF p.891-893; confidence `medium`

Now at any given time the sliding window consists of those packets that have been sent but not acknowledged.

### D4. sliding window

- **Chinese term:** sliding window
- **Evidence:** PDF p.891-893; confidence `medium`

Therefore, if a packet has just been acknowledged and its round-trip has taken time T r, the sliding window consists of all packets sent out in the last T r time units.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. definition · PDF p.892 · `high`

$$
y = Ax
$$

- **Source transcription:** `y = Ax`
- **Context:** As we did then, let us define a vector y = Ax, so that
- **Transcription note:** clean mathematical typography

### F2. definition · PDF p.892 · `high`

$$
(^{- 1}1 -p) -^{1}
$$

- **Source transcription:** `-1(1 -p) -1`
- **Context:** As we did then, let us define a vector y = Ax, so that yj is the total flow through link j, obtained by summing 2cwnd p. xr over each route r that passes through link j. Let pj
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.892 · `medium`

$$
2(1 -p)
$$

- **Source transcription:** `2(1 -p)`
- **Context:** capacity Cj of link j, then pj will be zero; there will be no dropped packets at link j if the link is not full. And.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. equation-or-identity · PDF p.892 · `high`

$$
y_{j} = C_{j}
$$

- **Source transcription:** `yj = Cj`
- **Context:** if pj > 0 then yj = Cj; if packets are dropped then the
- **Transcription note:** clean mathematical typography

### F5. equation-or-identity · PDF p.892 · `high`

$$
p_{r} =_{j \in J}
$$

- **Source transcription:** `pr =j∈J`
- **Context:** \sum pjAjr. j∈J(1-pj)Ajr,
- **Transcription note:** clean mathematical typography

### F6. matrix · PDF p.892 · `high`

$$
A = (A_{jr}, j \in J, r \in R)
$$

- **Source transcription:** `A = (Ajr, j ∈J, r ∈R)`
- **Context:** work illustrated in figure 1. As earlier, let J be the set of directed links, let R be the set of routes, and let (The exact formula would be (1-pr) = matrix. When a request reaches a computer in this net-
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.892 · `high`

$$
(_{j \in J}1-p_{j})^{A jr},
$$

- **Source transcription:** `j∈J(1-pj)Ajr,`
- **Context:** pr = j∈J 2(1 -pr)
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.892 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(1-p_{r} ) =
```

- **Source transcription:** `(1-pr) =`
- **Context:** (The exact formula would be (1-pr) =
- **Transcription note:** expression appears truncated

### F9. mathematical-expression · PDF p.892 · `high`

$$
/T_{r r}
$$

- **Source transcription:** `r /Tr`
- **Context:** Since xr = cwndr /Tr, our earlier calculation of cwnd
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.892 · `high`

$$
x_{r} = 1 2(1 -p_{r} )
$$

- **Source transcription:** `xr =12(1 -pr)`
- **Context:** j∈J(1-pj)Ajr,. Tr
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.892 · `high`

$$
x = (x_{r}, r \in R)
$$

- **Source transcription:** `x = (xr, r ∈R)`
- **Context:** Is it possible to choose the rates x = (xr, r ∈R) and
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.892 · `high`

$$
p = (p_{j}, j \in J)
$$

- **Source transcription:** `p = (pj, j ∈J)`
- **Context:** the drop probabilities p = (pj, j ∈J) in a consistent
- **Transcription note:** clean mathematical typography

### F13. definition · PDF p.892 · `high`

$$
/T_{r r}.
$$

- **Source transcription:** `r /Tr.`
- **Context:** it.4Finally, define a variable xr to be cwndr /Tr.
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.892 · `high`

$$
xAx^{r \in} \ge ^{R} \le 0,C.
$$

- **Source transcription:** `xAxr∈ ⩾R ⩽0,C.`
- **Context:** Maximize Tr subject to
- **Transcription note:** clean mathematical typography

### F15. inequality · PDF p.892 · `high`

$$
Ax \le C
$$

- **Source transcription:** `Ax ⩽C`
- **Context:** might expect: in particular, the inequality Ax ⩽C sim-
- **Transcription note:** clean mathematical typography

### F16. equation-or-identity · PDF p.893 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(x) =
```

- **Source transcription:** `(x) =`
- **Context:** x 1 + u2 du. From this form, we see that its derivative with respect to x is 1/(1 + x2).
- **Transcription note:** expression appears truncated

### F17. definition · PDF p.893 · `high`

$$
1 + u^{2} du.
$$

- **Source transcription:** `1 + u2 du.`
- **Context:** function tan, and can also be defined as x arctan(x) = From this form, we see that its derivative with respect
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.893 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x is 1/(1 + x^{2}).
```

- **Source transcription:** `x is 1/(1 + x2).`
- **Context:** arctan(x) = From this form, we see that its derivative with respect Let us sketch the relationship between the optimization problem and the equilibrium rates and drop
- **Transcription note:** clean mathematical typography

### F19. definition · PDF p.893 · `medium`

$$
L(x, z; \mu )
$$

- **Source transcription:** `L(x, z; μ)`
- **Context:** mization problem and the equilibrium rates and drop probabilities. Define the function √ xr Tr
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.893 · `high`

$$
+ \mu \cdot (C -Ax -z),
$$

- **Source transcription:** `+ μ · (C -Ax -z),`
- **Context:** \sum √ arctan =
- **Transcription note:** clean mathematical typography

### F21. mathematical-expression · PDF p.893 · `high`

$$
r\in R
$$

- **Source transcription:** `r∈R`
- **Context:** = Tr where μ = (μj, j ∈J) is a vector of Lagrange multipliers, and z = C -Ax is a vector of slack variables,
- **Transcription note:** clean mathematical typography

### F22. equation-or-identity · PDF p.893 · `high`

$$
\mu = (\mu _{j}, j \in J)
$$

- **Source transcription:** `μ = (μj, j ∈J)`
- **Context:** where μ = (μj, j ∈J) is a vector of Lagrange multi-
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.893 · `high`

$$
z = C -Ax
$$

- **Source transcription:** `z = C -Ax`
- **Context:** pliers, and z = C -Ax is a vector of slack variables,
- **Transcription note:** clean mathematical typography

### F24. equation-or-identity · PDF p.893 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= (1 +_{r}^{1} )^{- 1} -
```

- **Source transcription:** `= (1 +1r)-1 -`
- **Context:** ∂L 2x2 rT 2
- **Transcription note:** expression appears truncated

### F25. equation-or-identity · PDF p.893 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= -\mu _{j}.
```

- **Source transcription:** `= -μj.`
- **Context:** μjAjr and ∂xr ∂zj
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.893 · `high`

$$
\partial z_{j}
$$

- **Source transcription:** `∂zj`
- **Context:** = -μj. ∂xr j∈J We look for a maximum of L over x, z ⩾0; it turns out
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.893 · `high`

$$
\partial x_{r}
$$

- **Source transcription:** `∂xr`
- **Context:** and = -μj. ∂zj j∈J
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.893 · `high`

$$
j\in J
$$

- **Source transcription:** `j∈J`
- **Context:** ∂xr ∂zj We look for a maximum of L over x, z ⩾0; it turns out that this maximum is, under the identification μj = pj,
- **Transcription note:** clean mathematical typography

### F29. inequality · PDF p.893 · `high`

$$
x, z \ge
$$

- **Source transcription:** `x, z ⩾`
- **Context:** We look for a maximum of L over x, z ⩾0; it turns out
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.893 · `high`

$$
\mu _{j} = p_{j},
$$

- **Source transcription:** `μj = pj,`
- **Context:** that this maximum is, under the identification μj = pj,
- **Transcription note:** clean mathematical typography

### F31. mathematical-expression · PDF p.893 · `high`

$$
(x_{r}, r \in R), (p_{j}, j \in J)
$$

- **Source transcription:** `(xr, r ∈R), (pj, j ∈J)`
- **Context:** We look for a maximum of L over x, z ⩾0; it turns out that this maximum is, under the identification μj = pj, rates and drop probabilities that we were looking for. For example, setting to zero the partial derivative with
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.891-893 · `medium`

If we assume that the proportions of packets dropped at links are small, then the probability that a packet is lost on route r is approximately ∑ p j A jr. p r = j ∈ J j ∈ J (1 - p j) A jr, (The exact formula would be (1 - p r) = but when the p j are small we can ignore their products.) Since x r = cwnd r /T r, our earlier calculation of cwnd now gives us that 2 (1 - p r) x r = 1.


## Mathematical concept inventory

- **transmission control protocol — transmission 控制 protocol** · PDF p.891
- **sequence numbers — sequence 数** · PDF p.891
- **sliding window — sliding window** · PDF p.891
- **congestion window — congestion window** · PDF p.891
- **round-trip time — round-trip time** · PDF p.892
- **slack variables — slack 变量** · PDF p.893
- **utility — utility** · PDF p.893
- **function — 函数** · PDF p.893
- **concave — concave** · PDF p.893

## Expanded source cross-references

No explicit bracketed cross-reference was detected in this source interval.

## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
