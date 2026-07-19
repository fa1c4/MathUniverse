---
id: section-application-cryptography-2-stream-ciphers-and-linear-feedback-shift-registe-8a05f0c
lang: en
name: Stream Ciphers and Linear Feedback Shift Registers
name_other: 流密码与线性反馈移位寄存器
name_cn: 流密码与线性反馈移位寄存器
name_en: Stream Ciphers and Linear Feedback Shift Registers
kind: section
kind_label: Source section
branch: applications
branch_name: Applications & Interdisciplinary Mathematics
summary: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Stream Ciphers and Linear Feedback Shift Registers.” It is indexed as part of Applications & Interdisciplinary
  Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“流密码与线性反馈移位寄存器”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“数学与密码学”以及跨学科应用知识体系中的位置。
summary_en: Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and
  conceptual relationships for “Stream Ciphers and Linear Feedback Shift Registers.” It is indexed as part of Applications
  & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the
  book.
intuition: ''
objects:
- linear feedback shift register
- feedback positions
- irreducible
- primitive
- electronic codebook
- cipher block chaining
- output feedback
key_ideas: []
questions:
- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?
section: VII.7 §2
book_page: 887
book_page_end: 889
pdf_page: 910
pdf_page_end: 912
author: Clifford Cocks
status: null
status_cn: null
status_en: null
level: 3
value: 2.45
color: '#84cc16'
keywords:
- 流密码与线性反馈移位寄存器
- Stream Ciphers and Linear Feedback Shift Registers
- VII.7 §2
- 数学与密码学
- Mathematics and Cryptography
- linear feedback shift register
- feedback positions
- irreducible
- primitive
- electronic codebook
- cipher block chaining
- output feedback
source_synopsis_en: ''
outline: []
parent: application-cryptography
parent_article: application-cryptography
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: cd18dc6df53e05b53046867aa85981af50746e869e20f85016bc88ba36a7122f
source_character_count: 4844
content_path: en/applications/section-application-cryptography-2-stream-ciphers-and-linear-feedback-shift-registe-8a05f0c.md
relations:
- target: application-cryptography
  type: belongs_to
  label: belongs to
  note: Stream Ciphers and Linear Feedback Shift Registers is a source-section node nested under Mathematics and Cryptography.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Stream Ciphers and Linear Feedback Shift Registers to Fields (I.3 §2.2); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 911
  count: 1
  evidence_en:
  - P(x) = 1 + x a 1 + x a 2 + · · · + x a r over the field [I.3 §2.2] F 2 of two elements. As we have just seen in the case
    a r = 4, the maximum possible
math_content_version: 0.5.0
source_catalog_id: section-application-cryptography-2-stream-ciphers-and-linear-feedback-shift-registe-8a05f0c
definition_count: 3
theory_statement_count: 3
formula_count: 15
concept_marker_count: 7
expanded_reference_count: 1
formula_confidence:
  high: 10
  low: 4
  medium: 1
---

# Stream Ciphers and Linear Feedback Shift Registers

> 中文：**流密码与线性反馈移位寄存器**

## Overview

Within “Mathematics and Cryptography,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Stream Ciphers and Linear Feedback Shift Registers.” It is indexed as part of Applications & Interdisciplinary Mathematics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Applications & Interdisciplinary Mathematics**
- Source location: **VII.7 §2**
- Printed page: **887**
- PDF page: **910**
- Author: **Clifford Cocks**
- Parent article: **Mathematics and Cryptography** / 数学与密码学

## Guiding questions

- How should a real system be modeled?
- What assumptions and errors does the model contain?
- How can mathematical structure produce actionable conclusions?

## Direct connections

- **belongs to** → **Mathematics and Cryptography**: Stream Ciphers and Linear Feedback Shift Registers is a source-section node nested under Mathematics and Cryptography.
- **book cross-reference** → **Fields**: The source explicitly points from Stream Ciphers and Linear Feedback Shift Registers to Fields (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Stream Ciphers and Linear Feedback Shift Registers: complete mathematical theory card

> 中文: **Stream Ciphers and Linear Feedback Shift Registers**

## Source and coverage

- **Source location:** VII.7 §2
- **Branch:** applications
- **Definition statements:** 3
- **Theory statements:** 3
- **Formulae:** 15
- **Concept markers:** 7
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.910-912; confidence `medium`

The first step is to generate a random-looking sequence of 0s and 1s in a deterministic way, and this is done by means of a recurrence formula, of which a simple example is x t = x t - 3 + x t - 4.

### D2. feedback positions

- **Chinese term:** feedback positions
- **Evidence:** PDF p.910-912; confidence `medium`

More generally, one specifies some positive integers a 1, a 2,..., a r, called feedback positions —the numbers 3 and 4 in the above example—and defines a sequence by means of the recurrence formula x t = x t - a 1 + x t - a 2 + · · · + x t - a r, where again the addition is mod 2.

### D3. Definition 3

- **Chinese term:** Definition 3
- **Evidence:** PDF p.910-912; confidence `medium`

To see what this means, let us take the polynomial x 3 + x + 1 and calculate the remainder when, for the first few positive integers m, we divide x m by x 3 + x + 1 (with all coefficients in F 2).


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.911 · `high`

$$
(1 + x + x^{3})(1 + x + x^{2})
$$

- **Source transcription:** `(1 + x + x3)(1 + x + x2)`
- **Context:** irreducible, because (1 + x + x3)(1 + x + x2) expands
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.911 · `high`

$$
1 + x + x + x^{2} + x^{2} + x^{3} + x^{3} + x^{4} + x^{5},
$$

- **Source transcription:** `1 + x + x + x2+ x2+ x3+ x3+ x4+ x5,`
- **Context:** irreducible, because (1 + x + x3)(1 + x + x2) expands out to which equals 1 + x4+ x5since 1 + 1 = 0 in the field F2. Irreducibility is a necessary condition for the se-
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.911 · `high`

$$
+ x^{4} + x^{5}
$$

- **Source transcription:** `+ x4+ x5`
- **Context:** which equals 1 + x4+ x5since 1 + 1 = 0 in the field F2.
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.911 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{3} + x +
```

- **Source transcription:** `x3+ x +`
- **Context:** us take the polynomial x3+ x + 1 and calculate the
- **Transcription note:** expression appears truncated

### F5. mathematical-expression · PDF p.911 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\mathbb{F}_{2}).
```

- **Source transcription:** `F2).`
- **Context:** we divide xmby x3+ x + 1 (with all coefficients in F2).
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F6. mathematical-expression · PDF p.911 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2}, x + 1, x^{2} + x, x^{2} + x + 1, x^{2} +
```

- **Source transcription:** `x2, x + 1, x2+ x, x2+ x + 1, x2+`
- **Context:** x2, x + 1, x2+ x, x2+ x + 1, x2+ 1, 1. For instance,
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.911 · `high`

$$
x^{6} = (x^{3} + x + 1)(x^{3} + x + 1) + x^{2} + 1,
$$

- **Source transcription:** `x6= (x3+ x + 1)(x3+ x + 1) + x2+ 1,`
- **Context:** When m goes from 1 to 7 we obtain the polynomials x, x2, x + 1, x2+ x, x2+ x + 1, x2+ 1, 1. For instance, so the remainder on dividing x6by x3+x +1 is x2+1. Now the first time that we obtained the polynomial 1
- **Transcription note:** clean mathematical typography

### F8. recurrence · PDF p.911 · `high`

$$
x_{t} = x_{t - 3} + x_{t - 4}.
$$

- **Source transcription:** `xt = xt-3 + xt-4.`
- **Context:** by means of a recurrence formula, of which a simple example is Here, addition is mod 2, so xt will be 1 if an odd number of the terms xt-3, xt-4 is 1, and it will be 0 other-
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.911 · `high`

$$
x^{2}+1.
$$

- **Source transcription:** `x2+1.`
- **Context:** so the remainder on dividing x6by x3+x +1 is x2+1.
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.911 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
= 2^{3} -
```

- **Source transcription:** `= 23-`
- **Context:** was when m = 7, and 7 = 23-1. This shows that
- **Transcription note:** expression appears truncated

### F11. mathematical-expression · PDF p.911 · `high`

$$
x_{t - 3}, x_{t - 4}
$$

- **Source transcription:** `xt-3, xt-4`
- **Context:** ber of the terms xt-3, xt-4 is 1, and it will be 0 other-
- **Transcription note:** clean mathematical typography

### F12. equation-or-identity · PDF p.911 · `high`

$$
m = 2^{d} -1.
$$

- **Source transcription:** `m = 2d-1.`
- **Context:** polynomial p(x) of degree d is primitive if the first time you obtain a remainder of 1 when you divide xm There are computationally efficient tests for determining whether a polynomial is irreducible and wheth-
- **Transcription note:** clean mathematical typography

### F13. mathematical-expression · PDF p.911 · `medium`

$$
p(x)
$$

- **Source transcription:** `p(x)`
- **Context:** polynomial p(x) of degree d is primitive if the first time you obtain a remainder of 1 when you divide xm There are computationally efficient tests for determining whether a polynomial is irreducible and wheth-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F14. recurrence · PDF p.911 · `high`

$$
x_{t} = x_{t - a 1} + x_{t - a 2} + \cdot \cdot \cdot + x_{t - a r},
$$

- **Source transcription:** `xt = xt-a1 + xt-a2 + · · · + xt-ar,`
- **Context:** 3 and 4 in the above example—and defines a sequence by means of the recurrence formula where again the addition is mod 2. A sequence produced in this way usually looks fairly
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.911 · `high`

$$
P(x) = 1 + x^{a 1} + x^{a 2} + \cdot \cdot \cdot + x^{a r}
$$

- **Source transcription:** `P(x) = 1 + xa1+ xa2+ · · · + xar`
- **Context:** In general, the length of the sequence depends on properties of the polynomial over the field [I.3 §2.2] F2 of two elements. As we have just seen in the case ar = 4, the maximum possible
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.910-912 · `medium`

The first step is to generate a random-looking sequence of 0s and 1s in a deterministic way, and this is done by means of a recurrence formula, of which a simple example is x t = x t - 3 + x t - 4.

### T2. Formula / identity · PDF p.910-912 · `medium`

More generally, one specifies some positive integers a 1, a 2,..., a r, called feedback positions —the numbers 3 and 4 in the above example—and defines a sequence by means of the recurrence formula x t = x t - a 1 + x t - a 2 + · · · + x t - a r, where again the addition is mod 2.

### T3. Theory statement · PDF p.910-912 · `medium`

This shows that the polynomial x 3 + x + 1 is primitive.


## Mathematical concept inventory

- **linear feedback shift register — 线性 feedback 移位 register** · PDF p.911
- **feedback positions — feedback positions** · PDF p.911
- **irreducible — irreducible** · PDF p.911
- **primitive — primitive** · PDF p.911
- **electronic codebook — electronic codebook** · PDF p.912
- **cipher block chaining — 密码 block chaining** · PDF p.912
- **output feedback — output feedback** · PDF p.912

## Expanded source cross-references

### R1. Fields (I.3 §2.2)

- **Chinese title:** Fields
- **Graph node:** `section-article-i-3-some-fundamental-mathematical-definitions-2-2-fields-ac3af6f`
- **Occurrences:** 1
- **Evidence PDF pages:** 911
> P(x) = 1 + x a 1 + x a 2 + · · · + x a r over the field [I.3 §2.2] F 2 of two elements. As we have just seen in the case a r = 4, the maximum possible


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
