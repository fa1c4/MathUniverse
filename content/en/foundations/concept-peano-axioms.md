---
id: concept-peano-axioms
lang: en
name: Peano Axioms
name_other: 皮亚诺公理
name_cn: 皮亚诺公理
name_en: Peano Axioms
kind: concept
kind_label: Mathematical concept
branch: foundations
branch_name: Foundations, Logic & Set Theory
summary: Peano Axioms is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 用零、后继和归纳原理公理化自然数。
summary_en: Peano Axioms is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- axioms
- successor function
- were
- parameters
- Peano axioms
- first-order Peano axioms
- permutation
- subsets
- elements
- identity
key_ideas: []
questions:
- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?
section: III.67
book_page: 258
book_page_end: 259
pdf_page: 281
pdf_page_end: 282
author: null
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#a78bfa'
keywords:
- 皮亚诺公理
- Peano Axioms
- III.67
- 基础、逻辑与集合
- Foundations, Logic & Set Theory
- axioms
- successor function
- were
- parameters
- Peano axioms
- first-order Peano axioms
- permutation
- subsets
- elements
- identity
source_synopsis_en: Peano Axioms is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge
  card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: 12e4d984762949fc7268c4271bb5c5d59747cae336d190c4b8e25b0d470294ef
source_character_count: null
content_path: en/foundations/concept-peano-axioms.md
relations:
- target: branch-foundations
  type: belongs_to
  label: belongs to
  note: Peano Axioms belongs to Foundations, Logic & Set Theory.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: section-field-logic-model-theory-1-languages-and-theories-60f0731
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Peano Axioms to Languages and Theories (IV.23 §1); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 282
  count: 1
  evidence_en:
  - to express the Peano axioms in the language of firstorder logic [IV.23 §1]. This means that we are allowed variables (that
    are interpreted as ranging over the nat-
- target: field-logic-model-theory
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Peano Axioms to Logic and Model Theory (IV.23); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 282
  count: 1
  evidence_en:
  - PA for short. See model theory [IV.23] for more on some of the topics discussed in this article.
math_content_version: 0.5.0
source_catalog_id: concept-peano-axioms
definition_count: 4
theory_statement_count: 4
formula_count: 30
concept_marker_count: 11
expanded_reference_count: 2
formula_confidence:
  medium: 13
  low: 2
  high: 15
---

# Peano Axioms

> 中文：**皮亚诺公理**

## Overview

Peano Axioms is presented as a central concept associated with Foundations, Logic & Set Theory. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Foundations, Logic & Set Theory**
- Source location: **III.67**
- Printed page: **258**
- PDF page: **281**

## Guiding questions

- Which statements are provable?
- Are axiom systems consistent or independent?
- How should infinite objects be organized?

## Direct connections

- **belongs to** → **Foundations, Logic & Set Theory**: Peano Axioms belongs to Foundations, Logic & Set Theory.
- **book cross-reference** → **Languages and Theories**: The source explicitly points from Peano Axioms to Languages and Theories (1 aggregated occurrence).
- **book cross-reference** → **Logic and Model Theory**: The source explicitly points from Peano Axioms to Logic and Model Theory (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# The Peano Axioms: complete mathematical theory card

> 中文: **皮亚诺公理**

## Source and coverage

- **Source location:** III.67
- **Branch:** foundations
- **Definition statements:** 4
- **Theory statements:** 4
- **Formulae:** 30
- **Concept markers:** 11
- **Explicit references:** 2

## Rigorous definitions and definitional statements

### D1. Definition 1

- **Chinese term:** Definition 1
- **Evidence:** PDF p.281-282; confidence `medium`

Now, how can we say that there are no other natural 3, 7 4,...} numbers?

### D2. Peano axioms

- **Chinese term:** 皮亚诺公理
- **Evidence:** PDF p.281-282; confidence `medium`

Rules (i), (ii), and (iii) are called the Peano axioms for the natural numbers.

### D3. sets

- **Chinese term:** 集合
- **Evidence:** PDF p.281-282; confidence `medium`

This means that we are allowed variables (that are interpreted as ranging over the natural numbers), as well as the symbols 0 and s, logical connectives, and the like, but nothing more: so there is no “member of” symbol, and no sets are allowed.

### D4. axioms

- **Chinese term:** 公理
- **Evidence:** PDF p.281-282; confidence `medium`

This whole collection of axioms is known as Peano arithmetic, or PA for short.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. mathematical-expression · PDF p.281 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, s(0), s(s(0)), . . .
```

- **Source transcription:** `, s(0), s(s(0)),...`
- **Context:** all the numbers 0, s(0), s(s(0)),... are distinct natural
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F2. mathematical-expression · PDF p.281 · `medium`

$$
x, s(x) \ne 0.
$$

- **Source transcription:** `x, s(x) ≠0.`
- **Context:** One simple way is to use the following two axioms. The first says that 0 is not a successor: The second says that distinct elements stay distinct when you take their successors:
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F3. mathematical-expression · PDF p.281 · `medium`

$$
x \text{and} y, \text{if} x \ne y, \text{then} s(x) \ne s(y).
$$

- **Source transcription:** `x and y, if x ≠y, then s(x) ≠s(y).`
- **Context:** The second says that distinct elements stay distinct when you take their successors: Note that this implies, for example, that s(s(s(0))) ≠ s(0), for if they were equal, then, from rule (ii), we could
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F4. mathematical-expression · PDF p.281 · `medium`

$$
s(s(s(0))) \ne
$$

- **Source transcription:** `s(s(s(0))) ≠`
- **Context:** Note that this implies, for example, that s(s(s(0))) ≠
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.281 · `medium`

$$
s(0)
$$

- **Source transcription:** `s(0)`
- **Context:** s(0), for if they were equal, then, from rule (ii), we could
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. equation-or-identity · PDF p.281 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
s(s(0)) =
```

- **Source transcription:** `s(s(0)) =`
- **Context:** deduce that s(s(0)) = 0, contradicting rule (i).
- **Transcription note:** expression appears truncated

### F7. equation-or-identity · PDF p.281 · `low`

$$
x = 0 \text{or} x = s(0) \text{or} x = s(s(0)) \text{or} \cdot \cdot \cdot
$$

- **Source transcription:** `x = 0 or x = s(0) or x = s(s(0)) or · · ·`
- **Context:** numbers? One would like to say that, for every x, either 2} infinitely long statement, and those are definitely not allowed. After the failure of that very natural attempt,
- **Transcription note:** expression appears truncated

### F8. mathematical-expression · PDF p.281 · `high`

$$
s(x) \in A
$$

- **Source transcription:** `s(x) ∈A`
- **Context:** the following properties: 0 ∈A, and s(x) ∈A
- **Transcription note:** clean mathematical typography

### F9. equation-or-identity · PDF p.282 · `high`

$$
x = y+z
$$

- **Source transcription:** `x = y+z`
- **Context:** “there exists z with x = y+z,” which would correspond
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.282 · `high`

$$
S = {1, 2, 3}
$$

- **Source transcription:** `S = {1, 2, 3}`
- **Context:** For example, if S = {1, 2, 3}, then the function a : S →S
- **Transcription note:** clean mathematical typography

### F11. mathematical-expression · PDF p.282 · `high`

$$
a : S \to S
$$

- **Source transcription:** `a : S →S`
- **Context:** For example, if S = {1, 2, 3}, then the function a : S →S
- **Transcription note:** clean mathematical typography

### F12. mathematical-expression · PDF p.282 · `medium`

$$
x \mapsto 8 -2x.
$$

- **Source transcription:** `x ↦8 -2x.`
- **Context:** permutation of the set of real numbers R is the function logic, as follows: From the point of view of finite group theory, the (∀m)(∃n)(∃x)
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.282 · `high`

$$
xx = m + n.
$$

- **Source transcription:** `xx = m + n.`
- **Context:** From the point of view of finite group theory, the (∀m)(∃n)(∃x) most important permutations to study are those of the In words, this says that for every m you can find a per-
- **Transcription note:** clean mathematical typography

### F14. mathematical-expression · PDF p.282 · `medium`

$$
(\forall m)(\exists n)(\exists x)
$$

- **Source transcription:** `(∀m)(∃n)(∃x)`
- **Context:** x ↦8 -2x. From the point of view of finite group theory, the xx = m + n. most important permutations to study are those of the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F15. equation-or-identity · PDF p.282 · `high`

$$
I_{n} = {1, 2,..., n}
$$

- **Source transcription:** `In = {1, 2,..., n}`
- **Context:** set In = {1, 2,..., n}, where n is a positive integer.
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.282 · `medium`

$$
(\forall A)
$$

- **Source transcription:** `(∀A)`
- **Context:** ing to write (∀A), where A ranges over all possible sub-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.282 · `high`

$$
f : I_{n} \to I_{n}
$$

- **Source transcription:** `f : In →In`
- **Context:** mutation f : In →In, there are n choices for f(1), then
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.282 · `medium`

$$
f(1)
$$

- **Source transcription:** `f(1)`
- **Context:** mutation f : In →In, there are n choices for f(1), then
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F19. mathematical-expression · PDF p.282 · `medium`

$$
f(2)
$$

- **Source transcription:** `f(2)`
- **Context:** n -1 choices for f(2) (we can choose anything differ-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F20. mathematical-expression · PDF p.282 · `medium`

$$
f(3)
$$

- **Source transcription:** `f(3)`
- **Context:** ent from f(1)), then n -2 for f(3), and so on, until we
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F21. equation-or-identity · PDF p.282 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
S_{n} is n(n -1)(n -2) \cdot \cdot \cdot 1 = n
```

- **Source transcription:** `Sn is n(n -1)(n -2) · · · 1 = n`
- **Context:** have just 1 choice for f (n). Therefore the total number (iii) is not. Instead, we have to use an “axiom scheme,” which is an infinite set of axioms, one for each first- If f and g are permutations of a set S, their composi-
- **Transcription note:** clean mathematical typography

### F22. mathematical-expression · PDF p.282 · `high`

$$
s \in S,
$$

- **Source transcription:** `s ∈S,`
- **Context:** If f and g are permutations of a set S, their composiorder statement p(x). So our version of rule (iii) is this: for each statement p(x), we have an axiom saying that and it is quite easy to see that f ◦g is also a permuta-
- **Transcription note:** clean mathematical typography

### F23. equation-or-identity · PDF p.282 · `high`

$$
f ◦g(s) = f(g(s))
$$

- **Source transcription:** `f ◦g(s) = f(g(s))`
- **Context:** If f and g are permutations of a set S, their composiorder statement p(x). So our version of rule (iii) is this: for each statement p(x), we have an axiom saying that and it is quite easy to see that f ◦g is also a permuta-
- **Transcription note:** clean mathematical typography

### F24. mathematical-expression · PDF p.282 · `medium`

$$
p(0)
$$

- **Source transcription:** `p(0)`
- **Context:** for each statement p(x), we have an axiom saying that and it is quite easy to see that f ◦g is also a permutation of S. It is usual to drop the “◦” symbol and write true for all x.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F25. mathematical-expression · PDF p.282 · `medium`

$$
p(x) implies p(s(x)), \text{then} p(x)
$$

- **Source transcription:** `p(x) implies p(s(x)), then p(x)`
- **Context:** for each statement p(x), we have an axiom saying that and it is quite easy to see that f ◦g is also a permutation of S. It is usual to drop the “◦” symbol and write true for all x.
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F26. mathematical-expression · PDF p.282 · `high`

$$
a, b \in S_{3}
$$

- **Source transcription:** `a, b ∈S3`
- **Context:** just fg instead of f ◦g. For example, if a, b ∈S3 are
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.282 · `high`

$$
ab \in S_{3}
$$

- **Source transcription:** `ab ∈S3`
- **Context:** as in the first paragraph, then ab ∈S3 sends 1 to 2, 2
- **Transcription note:** clean mathematical typography

### F28. equation-or-identity · PDF p.282 · `high`

$$
ab \ne ba.
$$

- **Source transcription:** `ab ̸= ba.`
- **Context:** to 1, and 3 to 3, while ba sends 1 to 1, 2 to 3, and 3 to of the usual Peano axioms. For instance, there are only countably many possible formulas p(x), whereas there are uncountably many sets A. It turns out that in fact
- **Transcription note:** clean mathematical typography

### F29. definition · PDF p.282 · `high`

$$
\iota : S \to S
$$

- **Source transcription:** `ι : S →S`
- **Context:** For any set S, the identity function ι : S →S, defined
- **Transcription note:** clean mathematical typography

### F30. equation-or-identity · PDF p.282 · `high`

$$
\iota (s) = s
$$

- **Source transcription:** `ι(s) = s`
- **Context:** by ι(s) = s for all s ∈S, is a permutation of S; and if f
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Axiom · PDF p.281-282 · `high`

Here is an axiom that expresses the principle of induction.

### T2. Theory statement · PDF p.281-282 · `medium`

By this criterion, rules (i) and (ii) are fine, but rule (iii) is not.

### T3. Axiom · PDF p.281-282 · `high`

Instead, we have to use an “axiom scheme,” which is an infinite set of axioms, one for each firstorder statement p(x).

### T4. Axiom · PDF p.281-282 · `high`

So our version of rule (iii) is this: for each statement p(x), we have an axiom saying that if p(0) is true, and p(x) implies p(s(x)), then p(x) is true for all x.


## Mathematical concept inventory

- **axioms — 公理** · PDF p.281
- **successor function — successor 函数** · PDF p.281
- **were — were** · PDF p.281
- **parameters — parameters** · PDF p.282
- **Peano axioms — 皮亚诺公理** · PDF p.282
- **first-order Peano axioms — first-order 皮亚诺公理** · PDF p.282
- **permutation — permutation** · PDF p.282
- **sub- — sub** · PDF p.282
- **sets — 集合** · PDF p.282
- **elements — elements** · PDF p.282
- **identity — identity** · PDF p.282

## Expanded source cross-references

### R1. Logic and Model Theory (IV.23)

- **Chinese title:** 逻辑与模型论
- **Graph node:** `field-logic-model-theory`
- **Occurrences:** 1
- **Evidence PDF pages:** 282
> PA for short. See model theory [IV.23] for more on some of the topics discussed in this article.

### R2. Languages and Theories (IV.23 §1)

- **Chinese title:** Languages and Theories
- **Graph node:** `section-field-logic-model-theory-1-languages-and-theories-60f0731`
- **Occurrences:** 1
- **Evidence PDF pages:** 282
> to express the Peano axioms in the language of firstorder logic [IV.23 §1]. This means that we are allowed variables (that are interpreted as ranging over the nat-


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
