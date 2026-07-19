---
id: concept-modular-arithmetic
lang: en
name: Modular Arithmetic
name_other: 模算术
name_cn: 模算术
name_en: Modular Arithmetic
kind: concept
kind_label: Mathematical concept
branch: number-theory
branch_name: Number Theory
summary: Modular Arithmetic is presented as a central concept associated with Number Theory. The knowledge card records its
  mathematical role, motivating questions, representative structure, and links to neighboring topics.
summary_cn: 只保留除以某个整数后的余数进行运算。
summary_en: Modular Arithmetic is presented as a central concept associated with Number Theory. The knowledge card records
  its mathematical role, motivating questions, representative structure, and links to neighboring topics.
intuition: ''
objects:
- Ben Green
- residue
- is
- cancelation law
- Fermat’s little theorem
- Euler’s theorem
- coprime to
- Euler’s
- totient function
key_ideas: []
questions:
- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?
section: III.58
book_page: 249
book_page_end: 250
pdf_page: 272
pdf_page_end: 273
author: Ben Green
status: null
status_cn: null
status_en: null
level: 2
value: 3.2
color: '#facc15'
keywords:
- 模算术
- Modular Arithmetic
- III.58
- 数论
- Number Theory
- Ben Green
- residue
- is
- cancelation law
- Fermat’s little theorem
- Euler’s theorem
- coprime to
- Euler’s
- totient function
source_synopsis_en: Modular Arithmetic is presented as a central concept associated with Number Theory. The knowledge card
  records its mathematical role, motivating questions, representative structure, and links to neighboring topics.
outline: []
parent: null
parent_article: null
content_status: deep-source-theory-card
translation_quality: curated
source_kind: null
source_sha256: abca8b83787e4f350c6592d2d182fe309bbe4e734d3884fe868bd8e1c3ba25b7
source_character_count: null
content_path: en/number-theory/concept-modular-arithmetic.md
relations:
- target: branch-number-theory
  type: belongs_to
  label: belongs to
  note: Modular Arithmetic belongs to Number Theory.
  directed: true
  weight: 0.55
  hidden: true
  layer: curated
- target: field-computational-number-theory
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Modular Arithmetic to Computational Number Theory (IV.3); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 273
  count: 1
  evidence_en:
  - ics and cryptography [VII.7], computational number theory [IV.3], and the weil conjectures [V.35]. The final question
    from above—whether n 7 - 77 is
- target: application-cryptography
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Modular Arithmetic to Mathematics and Cryptography (VII.7); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 273
  count: 1
  evidence_en:
  - cussion of the Fermat-Euler theorem, see mathematics and cryptography [VII.7], computational number theory [IV.3], and
    the weil conjectures [V.35].
- target: result-weil
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Modular Arithmetic to The Weil Conjectures (V.35); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 273
  count: 1
  evidence_en:
  - ics and cryptography [VII.7], computational number theory [IV.3], and the weil conjectures [V.35]. The final question
    from above—whether n 7 - 77 is
math_content_version: 0.5.0
source_catalog_id: concept-modular-arithmetic
definition_count: 7
theory_statement_count: 9
formula_count: 24
concept_marker_count: 11
expanded_reference_count: 3
formula_confidence:
  high: 10
  low: 4
  medium: 10
---

# Modular Arithmetic

> 中文：**模算术**

## Overview

Modular Arithmetic is presented as a central concept associated with Number Theory. The knowledge card records its mathematical role, motivating questions, representative structure, and links to neighboring topics.

## Knowledge-map coordinates

- Type: **Mathematical concept**
- Branch: **Number Theory**
- Source location: **III.58**
- Printed page: **249**
- PDF page: **272**
- Author: **Ben Green**

## Guiding questions

- Do integer solutions exist?
- How are primes distributed?
- Can local information determine a global solution?

## Direct connections

- **belongs to** → **Number Theory**: Modular Arithmetic belongs to Number Theory.
- **book cross-reference** → **Computational Number Theory**: The source explicitly points from Modular Arithmetic to Computational Number Theory (1 aggregated occurrence).
- **book cross-reference** → **Mathematics and Cryptography**: The source explicitly points from Modular Arithmetic to Mathematics and Cryptography (1 aggregated occurrence).
- **book cross-reference** → **Weil Conjectures**: The source explicitly points from Modular Arithmetic to Weil Conjectures (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Modular Arithmetic: complete mathematical theory card

> 中文: **模算术**

## Source and coverage

- **Source location:** III.58
- **Branch:** number-theory
- **Definition statements:** 7
- **Theory statements:** 9
- **Formulae:** 24
- **Concept markers:** 11
- **Explicit references:** 3

## Rigorous definitions and definitional statements

### D1. rem

- **Chinese term:** rem
- **Evidence:** PDF p.272-273; confidence `medium`

If two numbers (like n and r) leave the same remainder on division by 10, then we say that they are congruent modulo 10 and write n ≡ r mod 10.

### D2. rem

- **Chinese term:** rem
- **Evidence:** PDF p.272-273; confidence `medium`

Everything we have just said applies equally well if we replace 10 by an arbitrary modulus m : if n and r leave the same remainder on division by m, then we say that n and r are congruent modulo m and we write n ≡ r mod m.

### D3. is

- **Chinese term:** 是
- **Evidence:** PDF p.272-273; confidence `medium`

This means that N = a d 10 d + a d - 1 10 d - 1 + · · · + a 1 10 + a 0.

### D4. is

- **Chinese term:** 是
- **Evidence:** PDF p.272-273; confidence `medium`

That would mean that n 2 ≡ 5 mod 8, but this is never the case.

### D5. Definition 5

- **Chinese term:** Definition 5
- **Evidence:** PDF p.272-273; confidence `medium`

To say that ac ≡ bc mod m means that m divides ac - bc = (a - b) × c.

### D6. is

- **Chinese term:** 是
- **Evidence:** PDF p.272-273; confidence `medium`

But this clearly does not mean that m divides a - b, since m could divide c (or at least have a common factor with it).

### D7. coprime to

- **Chinese term:** coprime
- **Evidence:** PDF p.272-273; confidence `medium`

It states that if m is a positive integer and a is another positive integer that is coprime to m (this means that a and m have no common factor), then a φ(m) ≡ 1 mod m.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.272 · `high`

$$
n^{2} === ( 100 1010(q10q +^{2}q+ r)_{2} 20+^{2} 2qrqr) + + r^{2} r_{2}.
$$

- **Source transcription:** `n2=== (100 1010(q10q +2q+ r)2 20+2 2qrqr) + + r2 r2.`
- **Context:** is precisely one value of r between 0 and m -1 such 1, 4, 9, 6, 5, 6, 9, 4, 1, 0, 1, 4, 9, 6, 5, 6,..., N = ad10d+ ad-110d-1+ · · · + a110 + a0. N ≡ad + ad-1 + · · · + a1 + a0 mod 9.
- **Transcription note:** clean mathematical typography

### F2. equation-or-identity · PDF p.272 · `high`

$$
N = a_{d}10^{d} + a_{d - 1} 10^{d - 1} + \cdot \cdot \cdot + a_{1}10 + a_{0}.
$$

- **Source transcription:** `N = ad10d+ ad-110d-1+ · · · + a110 + a0.`
- **Context:** = 100q2+ 20qr + r2 = 10(10q2+ 2qr) + r2. N ≡ad + ad-1 + · · · + a1 + a0 mod 9.
- **Transcription note:** clean mathematical typography

### F3. mathematical-expression · PDF p.272 · `high`

$$
N \equiv a_{d} + a_{d - 1} + \cdot \cdot \cdot + a_{1} + a_{0} \operatorname{mod} 9.
$$

- **Source transcription:** `N ≡ad + ad-1 + · · · + a1 + a0 mod 9.`
- **Context:** = 10(10q2+ 2qr) + r2. N = ad10d+ ad-110d-1+ · · · + a110 + a0.
- **Transcription note:** clean mathematical typography

### F4. equation-or-identity · PDF p.272 · `low`

$$
N = 9 \times
$$

- **Source transcription:** `N = 9 ×`
- **Context:** by 9. So N is a multiple of 9 (in fact N = 9 × 48 705).
- **Transcription note:** expression appears truncated

### F5. mathematical-expression · PDF p.273 · `medium`

$$
n \equiv r
$$

- **Source transcription:** `n ≡r`
- **Context:** mod m. This number r is often called the least residue or simply the residue of n to the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.273 · `high`

$$
a^{p - 1} (p -1)! \equiv (p -1)! \operatorname{mod} p.
$$

- **Source transcription:** `ap-1(p -1)! ≡(p -1)! mod p.`
- **Context:** of the numbers in these two sets are the same, which implies that Since (p -1)! is not a multiple of p, we can apply the cancelation law again and divide both sides by (p -1)!.
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.273 · `medium`

$$
(p -1)
$$

- **Source transcription:** `(p -1)`
- **Context:** Since (p -1)! is not a multiple of p, we can apply the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F8. equation-or-identity · PDF p.273 · `high`

$$
-^{2}5 = 4
$$

- **Source transcription:** `2-5 = 4`
- **Context:** n2-5 is a power of two. When n = 3, 32-5 = 4 is
- **Transcription note:** clean mathematical typography

### F9. mathematical-expression · PDF p.273 · `high`

$$
a^{\phi (m)} \equiv
$$

- **Source transcription:** `aφ(m)≡`
- **Context:** mon factor), then aφ(m)≡1 mod m. Here φ is Euler’s
- **Transcription note:** clean mathematical typography

### F10. equation-or-identity · PDF p.273 · `high`

$$
m = 9,
$$

- **Source transcription:** `m = 9,`
- **Context:** than m that are coprime to m. For instance, if m = 9,
- **Transcription note:** clean mathematical typography

### F11. equation-or-identity · PDF p.273 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\phi (9) =
```

- **Source transcription:** `φ(9) =`
- **Context:** 1, 2, 4, 5, 7, and 8, so φ(9) = 6 and we can deduce
- **Transcription note:** expression appears truncated

### F12. mathematical-expression · PDF p.273 · `medium`

$$
ac \equiv bc
$$

- **Source transcription:** `ac ≡bc`
- **Context:** if we are given that ac ≡bc mod m, it is not, in
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F13. equation-or-identity · PDF p.273 · `high`

$$
a = 2,
$$

- **Source transcription:** `a = 2,`
- **Context:** a ≡b mod m: consider, for instance, the case a = 2,
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.273 · `high`

$$
b = 4, c = 3, m = 6.
$$

- **Source transcription:** `b = 4, c = 3, m = 6.`
- **Context:** general, permissible to divide by c and conclude that a ≡b mod m: consider, for instance, the case a = 2, Let us examine what has just gone wrong. To say that ac ≡bc mod m means that m divides ac -bc =
- **Transcription note:** clean mathematical typography

### F15. equation-or-identity · PDF p.273 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
m divides ac -bc =
```

- **Source transcription:** `m divides ac -bc =`
- **Context:** b = 4, c = 3, m = 6. Let us examine what has just gone wrong. To say (a-b)×c. But this clearly does not mean that m divides a -b, since m could divide c (or at least have a com-
- **Transcription note:** expression appears truncated

### F16. mathematical-expression · PDF p.273 · `medium`

$$
ac \equiv bc \operatorname{mod} m
$$

- **Source transcription:** `ac ≡bc mod m`
- **Context:** b = 4, c = 3, m = 6. Let us examine what has just gone wrong. To say (a-b)×c. But this clearly does not mean that m divides a -b, since m could divide c (or at least have a com-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F17. mathematical-expression · PDF p.273 · `medium`

$$
(a-b)\times c
$$

- **Source transcription:** `(a-b)×c`
- **Context:** (a-b)×c. But this clearly does not mean that m divides
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F18. mathematical-expression · PDF p.273 · `medium`

$$
a \equiv b \operatorname{mod} p.
$$

- **Source transcription:** `a ≡b mod p.`
- **Context:** any prime number p we have the very useful cancelation law: if ac ≡bc mod p and c ̸≡0 mod p, then The examples so far may have suggested that the principal uses of modular arithmetic are to do with spe-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F19. mathematical-expression · PDF p.273 · `high`

$$
a^{p - 1} \equiv
$$

- **Source transcription:** `ap-1≡`
- **Context:** then ap-1≡1 mod p. Let us quickly prove this. Con-
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.273 · `medium`

$$
a, 2a, 3a,..., (p -1)a \operatorname{mod} p
$$

- **Source transcription:** `a, 2a, 3a,..., (p -1)a mod p`
- **Context:** rem, which states that if p is a prime and a ̸≡0 mod p, then ap-1≡1 mod p. Let us quickly prove this. Conra ≡sa mod p, then from the cancelation law we can deduce that r ≡s mod p, from which it follows that
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F21. mathematical-expression · PDF p.273 · `medium`

$$
ra \equiv sa
$$

- **Source transcription:** `ra ≡sa`
- **Context:** ra ≡sa mod p, then from the cancelation law we can
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F22. mathematical-expression · PDF p.273 · `medium`

$$
a, 2a,..., (p -1)a
$$

- **Source transcription:** `a, 2a,..., (p -1)a`
- **Context:** a, 2a,..., (p -1)a are all different modulo p. Further-
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F23. mathematical-expression · PDF p.273 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
a, 2a, 3a, . . . , (p -
```

- **Source transcription:** `a, 2a, 3a,..., (p -`
- **Context:** forced to conclude that the numbers a, 2a, 3a,..., (p -
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F24. mathematical-expression · PDF p.273 · `medium`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
, 2, 3, . . . , p -
```

- **Source transcription:** `, 2, 3,..., p -`
- **Context:** bers 1, 2, 3,..., p -1 mod p. In particular, the products
- **Transcription note:** fragment, residual prose, or long multi-line expression


## Theorems, propositions, and theory statements

### T1. Theory statement · PDF p.272-273 · `high`

In particular, for any prime number p we have the very useful cancelation law : if ac ≡ bc mod p and c ̸≡ 0 mod p, then a ≡ b mod p.

### T2. Theorem · PDF p.272-273 · `high`

For example, one of the basic results in number theory is Fermat’s little theorem, which states that if p is a prime and a ̸≡ 0 mod p, then a p - 1 ≡ 1 mod p.

### T3. Theory statement · PDF p.272-273 · `high`

If ra ≡ sa mod p, then from the cancelation law we can deduce that r ≡ s mod p, from which it follows that a, 2 a,..., (p - 1)a are all different modulo p.

### T4. Theory statement · PDF p.272-273 · `medium`

Mathematical Concepts of the numbers in these two sets are the same, which implies that a p - 1 (p - 1)! ≡ (p - 1)! mod p.

### T5. Theory statement · PDF p.272-273 · `high`

Since (p - 1)! is not a multiple of p, we can apply the cancelation law again and divide both sides by (p - 1)!.

### T6. Theorem · PDF p.272-273 · `high`

Euler’s theorem is a generalization of Fermat’s little theorem to composite moduli.

### T7. Theory statement · PDF p.272-273 · `medium`

It states that if m is a positive integer and a is another positive integer that is coprime to m (this means that a and m have no common factor), then a φ(m) ≡ 1 mod m.

### T8. Theorem · PDF p.272-273 · `high`

For instance, if m = 9, then the integers less than m and coprime to m are 1, 2, 4, 5, 7, and 8, so φ(9) = 6 and we can deduce from Euler’s theorem that 5 6 ≡ 1 mod 9.

### T9. Conjecture · PDF p.272-273 · `high`

For further discussion of the Fermat-Euler theorem, see mathematics and cryptography [VII.7], computational number theory [IV.3], and the weil conjectures [V.35].


## Mathematical concept inventory

- **Ben Green — Ben Green** · PDF p.272
- **residue — residue** · PDF p.273
- **is — 是** · PDF p.273
- **cance- — cance** · PDF p.273
- **lation law — lation law** · PDF p.273
- **Fermat’s little theo- — Fermat’s little theo** · PDF p.273
- **rem — rem** · PDF p.273
- **Euler’s theorem — Euler’s 定理** · PDF p.273
- **coprime to — coprime** · PDF p.273
- **Euler’s — Euler’s** · PDF p.273
- **totient function — totient 函数** · PDF p.273

## Expanded source cross-references

### R1. Computational Number Theory (IV.3)

- **Chinese title:** 计算数论
- **Graph node:** `field-computational-number-theory`
- **Occurrences:** 1
- **Evidence PDF pages:** 273
> ics and cryptography [VII.7], computational number theory [IV.3], and the weil conjectures [V.35]. The final question from above—whether n 7 - 77 is

### R2. The Weil Conjectures (V.35)

- **Chinese title:** Weil 猜想
- **Graph node:** `result-weil`
- **Occurrences:** 1
- **Evidence PDF pages:** 273
> ics and cryptography [VII.7], computational number theory [IV.3], and the weil conjectures [V.35]. The final question from above—whether n 7 - 77 is

### R3. Mathematics and Cryptography (VII.7)

- **Chinese title:** 数学与密码学
- **Graph node:** `application-cryptography`
- **Occurrences:** 1
- **Evidence PDF pages:** 273
> cussion of the Fermat-Euler theorem, see mathematics and cryptography [VII.7], computational number theory [IV.3], and the weil conjectures [V.35].


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
