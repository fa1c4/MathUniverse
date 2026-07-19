---
id: result-liouville-roth
lang: en
name: Liouville's Theorem and Roth's Theorem
name_other: 刘维尔定理与 Roth 定理
name_cn: 刘维尔定理与 Roth 定理
name_en: Liouville's Theorem and Roth's Theorem
kind: theorem
kind_label: Theorem
branch: number-theory
branch_name: Number Theory
summary: This result entry situates Liouville's Theorem and Roth's Theorem in its mathematical setting. It records whether
  the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
summary_cn: 限制代数无理数被有理数逼近的精度，并由此构造或识别超越数。
summary_en: This result entry situates Liouville's Theorem and Roth's Theorem in its mathematical setting. It records whether
  the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
intuition: ''
objects:
- how close
- rigidity theorem
- Liouville’s
- flat metric
- theorem
- Roth’s theorem
- lattice
- every
- See
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: V.22
book_page: 710
book_page_end: 711
pdf_page: 733
pdf_page_end: 734
author: null
status: Proved
status_cn: 已证明
status_en: Proved
level: 3
value: 5.5
color: '#facc15'
keywords:
- 刘维尔定理与 Roth 定理
- Liouville's Theorem and Roth's Theorem
- V.22
- 数论
- Number Theory
- how close
- rigidity theorem
- Liouville’s
- flat metric
- theorem
- Roth’s theorem
- lattice
- every
- See
source_synopsis_en: This result entry situates Liouville's Theorem and Roth's Theorem in its mathematical setting. It records
  whether the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 809369a06d4dc81077b13f756ab2958af13129c0cd5d8ddea8b0102d18e2a958
source_character_count: null
content_path: en/number-theory/result-liouville-roth.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: belongs to
  note: Liouville's Theorem and Roth's Theorem belongs to Number Theory.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-algebraic-numbers
  type: theorem_about
  label: is the subject of a theorem or problem
  note: Liouville's Theorem and Roth's Theorem is the subject of a theorem or problem Algebraic Numbers.
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-irrational-transcendental
  type: theorem_about
  label: is the subject of a theorem or problem
  note: Liouville's Theorem and Roth's Theorem is the subject of a theorem or problem Irrational and Transcendental Numbers.
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: concept-number-fields
  type: theorem_about
  label: is the subject of a theorem or problem
  note: Liouville's Theorem and Roth's Theorem is the subject of a theorem or problem Number Fields.
  directed: true
  weight: 1.25
  hidden: false
  layer: curated
- target: result-mordell
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Liouville's Theorem and Roth's Theorem to Rational Points on Curves and the Mordell
    Conjecture (V.29); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 734
  count: 1
  evidence_en:
  - See rational points on curves and the mordell conjecture [V.29] V.23
math_content_version: 0.5.0
source_catalog_id: result-liouville-roth
definition_count: 2
theory_statement_count: 12
formula_count: 32
concept_marker_count: 9
expanded_reference_count: 1
formula_confidence:
  high: 20
  low: 8
  medium: 4
---

# Liouville's Theorem and Roth's Theorem

> 中文：**刘维尔定理与 Roth 定理**

## Overview

This result entry situates Liouville's Theorem and Roth's Theorem in its mathematical setting. It records whether the item is a theorem, conjecture, paradox, or problem, why it matters, and which concepts and fields it connects.

## Knowledge-map coordinates

- Type: **Theorem**
- Branch: **Number Theory**
- Source location: **V.22**
- Printed page: **710**
- PDF page: **733**

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Number Theory**: Liouville's Theorem and Roth's Theorem belongs to Number Theory.
- **is the subject of a theorem or problem** → **Algebraic Numbers**: Liouville's Theorem and Roth's Theorem is the subject of a theorem or problem Algebraic Numbers.
- **is the subject of a theorem or problem** → **Irrational and Transcendental Numbers**: Liouville's Theorem and Roth's Theorem is the subject of a theorem or problem Irrational and Transcendental Numbers.
- **is the subject of a theorem or problem** → **Number Fields**: Liouville's Theorem and Roth's Theorem is the subject of a theorem or problem Number Fields.
- **book cross-reference** → **Rational Points on Curves and the Mordell Conjecture**: The source explicitly points from Liouville's Theorem and Roth's Theorem to Rational Points on Curves and the Mordell Conjecture (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Liouville’s Theorem and Roth’s Theorem: complete mathematical theory card

> 中文: **刘维尔定理与 Roth 定理**

## Source and coverage

- **Source location:** V.22
- **Branch:** number-theory
- **Definition statements:** 2
- **Theory statements:** 12
- **Formulae:** 32
- **Concept markers:** 9
- **Explicit references:** 1

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.733-734; confidence `medium`

This means that there √ is no pair of integers p and q such that 2 = p/q, or equivalently that the equation p 2 = 2 q 2 has no integer solutions apart from the trivial solution p = q = 0.

### D2. every

- **Chinese term:** every
- **Evidence:** PDF p.733-734; confidence `medium`

It is not immediately obvious what this question means, since every irrational number can be approximated as closely as you like by rational numbers. √ 2 begins For example, the decimal expansion of √ 2 is within 1 / 100 000 1.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.733 · `high`

$$
2 = p/q
$$

- **Source transcription:** `2 = p/q`
- **Context:** √ is no pair of integers p and q such that equivalently that the equation p2= 2q2has no integer solutions apart from the trivial solution p = q = 0. The
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.733 · `high`

$$
p^{2} = 2q^{2}
$$

- **Source transcription:** `p2= 2q2`
- **Context:** equivalently that the equation p2= 2q2has no integer
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.733 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p = q =
```

- **Source transcription:** `p = q =`
- **Context:** solutions apart from the trivial solution p = q = 0. The
- **Transcription note:** expression appears truncated

### F4. mathematical-expression · PDF p.733 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{3} + x -
```

- **Source transcription:** `x3+ x -`
- **Context:** since x3+ x -1 is negative when x = 0 and positive
- **Transcription note:** expression appears truncated

### F5. inequality · PDF p.733 · `high`

$$
p/q <
$$

- **Source transcription:** `p/q <`
- **Context:** integer such that p/q <
- **Transcription note:** clean mathematical typography

### F6. mathematical-expression · PDF p.733 · `medium`

$$
1/q
$$

- **Source transcription:** `1/q`
- **Context:** integer such that p/q < √ 2. In other words, if we want an approximation
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F7. inequality · PDF p.733 · `high`

$$
2 = m+\beta, \text{then} |2\alpha =- n\beta | \le -m1/N+\gamma.
$$

- **Source transcription:** `2 = m+β, then |2α =- nβ| ⩽-m1/N+γ.`
- **Context:** √ 2 = n+α and s Thus, if we set γ = α-β, we have (s-r) and |γ| ⩽1/N. If we now let q = s -r and p = n -m,
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.733 · `high`

$$
2 = n+\alpha \text{and} s
$$

- **Source transcription:** `2 = n+α and s`
- **Context:** √ 2 = m+β, then |α-β| ⩽1/N. write r
- **Transcription note:** clean mathematical typography

### F9. inequality · PDF p.733 · `high`

$$
\text{and} |\gamma | \le 1/N (s-r)
$$

- **Source transcription:** `and |γ| ⩽1/N (s-r)`
- **Context:** √ 2 = n-m+γ 2 -p/q| ⩽1/qN. Since then
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.733 · `high`

$$
\gamma = \alpha -\beta
$$

- **Source transcription:** `γ = α-β`
- **Context:** √ 2 = n-m+γ 2 -p/q| ⩽1/qN. Since then
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.733 · `high`

$$
2 = p/q + \gamma /q, so | q = s -r \text{and} p = n -m,
$$

- **Source transcription:** `2 = p/q + γ/q, so | q = s -r and p = n -m,`
- **Context:** √ 2 = n-m+γ 2 -p/q| ⩽1/qN. Since then
- **Transcription note:** clean mathematical typography

### F12. inequality · PDF p.733 · `high`

$$
2 -p/q| \le 1/qN
$$

- **Source transcription:** `2 -p/q| ⩽1/qN`
- **Context:** √ 2 = p/q + γ/q, so | then N ⩾q, 1/qN ⩽1/q2, so for at least some positive
- **Transcription note:** clean mathematical typography

### F13. inequality · PDF p.733 · `high`

$$
/qN \le 1/q^{2}
$$

- **Source transcription:** `/qN ⩽1/q2`
- **Context:** N ⩾q, 1/qN ⩽1/q2, so for at least some positive
- **Transcription note:** clean mathematical typography

### F14. inequality · PDF p.734 · `high`

$$
|p^{2} -2q^{2}| \ge
$$

- **Source transcription:** `|p2-2q2| ⩾`
- **Context:** tinct positive integers, which implies that |p2-2q2| ⩾
- **Transcription note:** clean mathematical typography

### F15. inequality · PDF p.734 · `high`

$$
2|(p+q 2) \ge
$$

- **Source transcription:** `2|(p+q2) ⩾`
- **Context:** √ 1. On factorizing, we deduce that |p-q 1. We can now divide through by q2and obtain the A typical rigidity theorem is a statement that some class
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.734 · `medium`

$$
|p-q
$$

- **Source transcription:** `|p-q`
- **Context:** 1. On factorizing, we deduce that |p-q
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. inequality · PDF p.734 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
2) \ge 1/q^{2}
```

- **Source transcription:** `2) ⩾1/q2`
- **Context:** √ of objects is much smaller than one might expect. To inequality |p/q - make this notion clear, let us look at some examples of
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F18. inequality · PDF p.734 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
2|(p/q +
```

- **Source transcription:** `2|(p/q +`
- **Context:** √ of objects is much smaller than one might expect. To inequality |p/q - make this notion clear, let us look at some examples of
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F19. mathematical-expression · PDF p.734 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|p/q -
```

- **Source transcription:** `|p/q -`
- **Context:** 2) ⩾1/q2. We may 2|(p/q + make this notion clear, let us look at some examples of as well assume that p/q is less than 2, since other-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F20. inequality · PDF p.734 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
p/q|p/q + -
```

- **Source transcription:** `p/q|p/q + -`
- **Context:** spaces of a certain type would in general be large. 2 is less than 4, so the inequality implies that cannot achieve an accuracy better than 1/4q2. A generalization of this argument proves Liouville’s
- **Transcription note:** expression appears truncated

### F21. inequality · PDF p.734 · `high`

$$
2| \ge 1/4q^{2}
$$

- **Source transcription:** `2| ⩾1/4q2`
- **Context:** 2| ⩾1/4q2. Thus, with a denominator of q we
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.734 · `high`

$$
/4q^{2}.
$$

- **Source transcription:** `/4q2.`
- **Context:** cannot achieve an accuracy better than 1/4q2.
- **Transcription note:** clean mathematical typography

### F23. mathematical-expression · PDF p.734 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
|p/q -x|
```

- **Source transcription:** `|p/q -x|`
- **Context:** degree d and p and q are integers, then |p/q -x| can-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F24. equation-or-identity · PDF p.734 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
x^{2} -2 =
```

- **Source transcription:** `x2-2 =`
- **Context:** x2-2 = 0 and we can set d = 2. However, from
- **Transcription note:** expression appears truncated

### F25. mathematical-expression · PDF p.734 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
than 1/q |_{3}p/q. -
```

- **Source transcription:** `than 1/q |3p/q. -`
- **Context:** shall consider flat metrics on a torus. We shall consider 2| cannot be substantially smaller shall discuss occur in higher dimensions as well. Roth’s theorem, proved in 1955, is the astonishing
- **Transcription note:** expression appears truncated

### F26. definition · PDF p.734 · `high`

$$
\mathbb{R}^{2}/A(\mathbb{Z}^{2})
$$

- **Source transcription:** `R2/A(Z2)`
- **Context:** it to Z2, and then define the torus as R2/A(Z2), which
- **Transcription note:** clean mathematical typography

### F27. definition · PDF p.734 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
r and x.)
```

- **Source transcription:** `r and x.)`
- **Context:** open problem to understand something about how c it to Z2, and then define the torus as R2/A(Z2), which gives rise to another metric. A natural question to ask To see why this is a much deeper result than Liou-
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F28. mathematical-expression · PDF p.734 · `high`

$$
1/q^{3}
$$

- **Source transcription:** `1/q3`
- **Context:** 1/q3is the simple fact that p3and 2q3are distinct inte-
- **Transcription note:** clean mathematical typography

### F29. definition · PDF p.734 · `high`

$$
(_{2}\mathbb{R}).
$$

- **Source transcription:** `2(R).`
- **Context:** linear maps is called SL2(R).
- **Transcription note:** clean mathematical typography

### F30. mathematical-expression · PDF p.734 · `high`

$$
A(\mathbb{Z}^{2})
$$

- **Source transcription:** `A(Z2)`
- **Context:** and therefore A(Z2) gives rise to the same metric as
- **Transcription note:** clean mathematical typography

### F31. definition · PDF p.734 · `high`

$$
(_{2}\mathbb{Z}),
$$

- **Source transcription:** `2(Z),`
- **Context:** of all these maps is called SL2(Z). If A belongs to SL2(Z),
- **Transcription note:** clean mathematical typography

### F32. definition · PDF p.734 · `high`

$$
(_{2}\mathbb{Z})
$$

- **Source transcription:** `2(Z)`
- **Context:** of all these maps is called SL2(Z). If A belongs to SL2(Z),
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Theorem · PDF p.733-734 · `high`

Roth’s Theorem One of the most famous theorems in mathematics is the √ statement that 2 is irrational.

### T2. Theorem · PDF p.733-734 · `high`

Mostow’s Strong Rigidity Theorem integers q we can achieve an accuracy of 1 /q 2 using a denominator of q.

### T3. Theory statement · PDF p.733-734 · `medium`

A different argument shows that we cannot do substantially better than this.

### T4. Theory statement · PDF p.733-734 · `medium`

Since tinct positive integers, which implies that | p 2 - 2 q 2 | ⩾ √ √ 1.

### T5. Theory statement · PDF p.733-734 · `medium`

But then wise it is not a good approximation to √ 2 is less than 4, so the inequality implies that p/q + √ 2 | ⩾ 1 / 4 q 2.

### T6. Theorem · PDF p.733-734 · `high`

A generalization of this argument proves Liouville’s theorem : if x is an irrational root of a polynomial of degree d and p and q are integers, then | p/q - x | can- √ not be substantially smaller than 1 /q d.

### T7. Theorem · PDF p.733-734 · `high`

However, from Liouville’s theorem we know many similar facts, such √ 3 2 | cannot be substantially smaller as that | p/q - than 1 /q 3.

### T8. Theorem · PDF p.733-734 · `high`

Roth’s theorem, proved in 1955, is the astonishing assertion that the power d that appears in Liouville’s theorem can be improved—almost as far as 2.

### T9. Theorem · PDF p.733-734 · `high`

It is a major open problem to understand something about how c depends on r and x.) To see why this is a much deeper result than Liou- √ 3 ville’s theorem, consider the example of 2.

### T10. Theorem · PDF p.733-734 · `high`

In order to prove a substantially better result such as Roth’s theorem, one must show much more: that p 3 and 2 q 3 differ by an amount that grows as p and q grow.

### T11. Theorem · PDF p.733-734 · `high`

For example, if one wishes to prove Roth’s theorem when r = 5 2, it is necessary to show that p 3 and 2 q 3 must always differ by an amount comparable to or greater than √ p, and it is far from obvious why this should be so.

### T12. Conjecture · PDF p.733-734 · `high`

The Mordell Conjecture See rational points on curves and the mordell conjecture [V.29] V.23 Mostow’s Strong Rigidity


## Mathematical concept inventory

- **how close — 如何 close** · PDF p.733
- **rigidity theorem — rigidity 定理** · PDF p.734
- **Liouville’s — Liouville’s** · PDF p.734
- **flat metric — flat metric** · PDF p.734
- **theorem — 定理** · PDF p.734
- **Roth’s theorem — Roth’s 定理** · PDF p.734
- **lattice — 格** · PDF p.734
- **every — every** · PDF p.734
- **See — See** · PDF p.734

## Expanded source cross-references

### R1. Rational Points on Curves and the Mordell Conjecture (V.29)

- **Chinese title:** 曲线上的有理点与 Mordell 猜想
- **Graph node:** `result-mordell`
- **Occurrences:** 1
- **Evidence PDF pages:** 734
> See rational points on curves and the mordell conjecture [V.29] V.23


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
