---
id: section-field-computational-complexity-5-1-boolean-circuit-complexity-bc06d07
lang: en
name: Boolean Circuit Complexity
name_other: 布尔电路复杂性
name_cn: 布尔电路复杂性
name_en: Boolean Circuit Complexity
kind: section
kind_label: Source section
branch: computation
branch_name: Computation, Algorithms & Numerics
summary: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Boolean Circuit Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
summary_cn: 本节围绕“布尔电路复杂性”展开，提炼其核心定义、主要论证、典型问题与例子，并说明它在“计算复杂性”以及计算、算法与数值知识体系中的位置。
summary_en: Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual
  relationships for “Boolean Circuit Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected
  to the source hierarchy and every explicit cross-reference detected in the book.
intuition: ''
objects:
- bits
- AND gate
- OR gate
- NOT
- gate
- any
- complete basis
- uniformity
- linear
- nonuniform
- finite
- Basic Results and Questions
- most Boolean functions require exponential-size
- circuits
- explicit
- nontrivial
- quadratic
- Monotone Circuits
- clique
- destroy
- monotone
- is
- super-polynomial
- monotone circuit
- approximation method
- depth
- parallel time
- every
- and
key_ideas: []
questions:
- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?
section: IV.20 §5.1
book_page: 584
book_page_end: 589
pdf_page: 607
pdf_page_end: 612
author: Oded Goldreich and Avi Wigderson
status: null
status_cn: null
status_en: null
level: 4
value: 1.9200000000000002
color: '#8b5cf6'
keywords:
- 布尔电路复杂性
- Boolean Circuit Complexity
- IV.20 §5.1
- 计算复杂性
- Computational Complexity
- bits
- AND gate
- OR gate
- NOT
- gate
- any
- complete basis
- uniformity
- linear
- nonuniform
- finite
- Basic Results and Questions
- most Boolean functions require exponential-size
- circuits
- explicit
- nontrivial
- quadratic
- Monotone Circuits
- clique
- destroy
- monotone
- is
- super-polynomial
- monotone circuit
- approximation method
- depth
- parallel time
- every
- and
- unbounded
- Bounded-Depth Circuits
- fan-in
- random restriction method
- Formula Size
- tree
- memory
- communication complexity method
- there is no natural proof that
- pseudorandomness
- monotone communication complexity
- communication complexity
- Why Is It so Difficult to Prove Lower Bounds?
- general
- natural proofs
source_synopsis_en: ''
outline: []
parent: section-field-computational-complexity-5-lower-bounds-94141b4
parent_article: field-computational-complexity
content_status: deep-source-theory-card
translation_quality: curated
source_kind: section
source_sha256: db7baf4a9ec62419521103506e08378c1fa8f7e538d2a23ec8f281b8f16de1ad
source_character_count: 23775
content_path: en/computation/section-field-computational-complexity-5-1-boolean-circuit-complexity-bc06d07.md
relations:
- target: section-field-computational-complexity-5-lower-bounds-94141b4
  type: belongs_to
  label: belongs to
  note: Boolean Circuit Complexity is a source-section node nested under Lower Bounds.
  directed: true
  weight: 0.68
  hidden: false
  layer: source-structure
- target: concept-fft
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Boolean Circuit Complexity to The Fast Fourier Transform (III.26); 1 occurrence(s)
    are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 609
  count: 1
  evidence_en:
  - ber of steps is proportional to n 2 . This can be greatly improved (via fast fourier transforms [III.26]) to an algorithm
    that yields S ( MULT ) < n( log n) 2 . Since
- target: concept-peano-axioms
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Boolean Circuit Complexity to The Peano Axioms (III.67); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
  evidence_en:
  - general circuit lower bounds are “independent” of a certain natural fragment of peano arithmetic [III.67]. This gives
    a hint that the P versus NP question may
- target: result-pnt-rh
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Boolean Circuit Complexity to The Prime Number Theorem and the Riemann Hypothesis
    (V.26); 1 occurrence(s) are aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
  evidence_en:
  - 'ematical problem, such as the riemann hypothesis [V.26], for example, and the typical answer would be rather vague: that
    it seems that the current tools and'
- target: section-field-set-theory-3-1-the-axioms-of-zfc-6009b14
  type: cross_reference
  label: book cross-reference
  note: The source explicitly points from Boolean Circuit Complexity to The Axioms of ZFC (IV.22 §3.1); 1 occurrence(s) are
    aggregated.
  directed: true
  weight: 0.4
  hidden: false
  layer: book-crossref
  pdf_pages:
  - 612
  count: 1
  evidence_en:
  - be independent of all of Peano arithmetic, or even of the axioms of zfc [IV.22 §3.1], although few believe the latter
    to be the case.
math_content_version: 0.5.0
source_catalog_id: section-field-computational-complexity-5-1-boolean-circuit-complexity-bc06d07
definition_count: 17
theory_statement_count: 17
formula_count: 28
concept_marker_count: 48
expanded_reference_count: 4
formula_confidence:
  high: 21
  medium: 3
  low: 4
---

# Boolean Circuit Complexity

> 中文：**布尔电路复杂性**

## Overview

Within “Computational Complexity,” this section develops the topic's definitions, questions, examples, and conceptual relationships for “Boolean Circuit Complexity.” It is indexed as part of Computation, Algorithms & Numerics and connected to the source hierarchy and every explicit cross-reference detected in the book.

## Knowledge-map coordinates

- Type: **Source section**
- Branch: **Computation, Algorithms & Numerics**
- Source location: **IV.20 §5.1**
- Printed page: **584**
- PDF page: **607**
- Author: **Oded Goldreich and Avi Wigderson**
- Parent article: **Computational Complexity** / 计算复杂性

## Guiding questions

- Is the problem computable?
- How much time and memory does an algorithm require?
- Is the approximation error stable?

## Direct connections

- **belongs to** → **Lower Bounds**: Boolean Circuit Complexity is a source-section node nested under Lower Bounds.
- **book cross-reference** → **Fast Fourier Transform**: The source explicitly points from Boolean Circuit Complexity to Fast Fourier Transform (1 aggregated occurrence).
- **book cross-reference** → **Peano Axioms**: The source explicitly points from Boolean Circuit Complexity to Peano Axioms (1 aggregated occurrence).
- **book cross-reference** → **Prime Number Theorem and the Riemann Hypothesis**: The source explicitly points from Boolean Circuit Complexity to Prime Number Theorem and the Riemann Hypothesis (1 aggregated occurrence).
- **book cross-reference** → **The Axioms of ZFC**: The source explicitly points from Boolean Circuit Complexity to The Axioms of ZFC (1 aggregated occurrence).

## Provenance and scope

This is an original structural synopsis based on the source hierarchy, page coordinates, and explicit cross-references. It is not a reproduction or paragraph-by-paragraph translation of the book.

<!-- MATH-CONTENT:START -->

# Boolean Circuit Complexity: complete mathematical theory card

> 中文: **Boolean Circuit Complexity**

## Source and coverage

- **Source location:** IV.20 §5.1
- **Branch:** computation
- **Definition statements:** 17
- **Theory statements:** 17
- **Formulae:** 28
- **Concept markers:** 48
- **Explicit references:** 4

## Rigorous definitions and definitional statements

### D1. AND gate

- **Chinese term:** 与gate
- **Evidence:** PDF p.607-612; confidence `medium`

We call a vertex v an AND gate if the following rule applies: the value at v is 1 if all its predecessors have value 1 and is otherwise 0.

### D2. OR gate

- **Chinese term:** 或 gate
- **Evidence:** PDF p.607-612; confidence `medium`

At an OR gate we have a similar rule: the value at v is 1 if and only if at least one of its predecessors has value 1.

### D3. gate

- **Chinese term:** gate
- **Evidence:** PDF p.607-612; confidence `medium`

Finally, v is a NOT gate if it has exactly one predecessor u, and v takes the value 1 if and only if u takes the value 0.

### D4. complete basis

- **Chinese term:** complete basis
- **Evidence:** PDF p.607-612; confidence `medium`

Thus, we say that AND, OR, and NOT gates, or more briefly “ ∧ ”, “ ∨ ”, and “ ¬ ”, form a complete basis.

### D5. every

- **Chinese term:** every
- **Evidence:** PDF p.607-612; confidence `medium`

It may be easy to show that every Boolean function f can be computed by means of a circuit, but as soon as one asks how large the circuit needs to be, one comes up against fascinating and very difficult questions.

### D6. and

- **Chinese term:** 与
- **Evidence:** PDF p.607-612; confidence `medium`

This can be coded as a function f from I to {0, 1}, with f (x) taking the value 1 if and only if the formula corresponding to x is satisfiable.

### D7. circuits

- **Chinese term:** circuits
- **Evidence:** PDF p.607-612; confidence `medium`

However, by no means all families of circuits are uniform.

### D8. nonuniform

- **Chinese term:** nonuniform
- **Evidence:** PDF p.607-612; confidence `medium`

Such families are called nonuniform.

### D9. NOT

- **Chinese term:** 非
- **Evidence:** PDF p.607-612; confidence `medium`

We do not quite know that, but we do know that if it is false then “the polynomial-time hierarchy collapses.” Roughly speaking, this means that a whole system of complexity classes, which appear to be distinct, would in fact all be the same, which would be very unexpected.

### D10. explicit

- **Chinese term:** 显式
- **Evidence:** PDF p.607-612; confidence `medium`

That is, we cannot prove such hardness for any explicit function f, where “explicit” means that we place some algorithmic restriction on f, such as belonging to NP or EXP.

### D11. clique

- **Chinese term:** clique
- **Evidence:** PDF p.607-612; confidence `high`

If G is a graph with n vertices, then a clique in G is defined to be a set of vertices such that any two are joined by an edge.

### D12. monotone

- **Chinese term:** monotone
- **Evidence:** PDF p.607-612; confidence `medium`

Boolean functions with this property are called monotone.

### D13. tone circuit

- **Chinese term:** tone circuit
- **Evidence:** PDF p.607-612; confidence `high`

A circuit that uses just “ ∧ ” and “ ∨ ” is called a monotone circuit.

### D14. and

- **Chinese term:** 与
- **Evidence:** PDF p.607-612; confidence `medium`

For example, let PAR (x) (for “parity”) equal 1 if and only if the binary string has an odd number of 1s, and let MAJ (x) (for “majority”) equal 1 if and only if there are more 1s than 0s in x.

### D15. NOT

- **Chinese term:** 非
- **Evidence:** PDF p.607-612; confidence `medium`

Intuitively, this means that the computation is not allowed to reuse a previously computed partial result (unless it recomputes it).

### D16. monotone communication complexity

- **Chinese term:** monotone 通信复杂性
- **Evidence:** PDF p.607-612; confidence `high`

The smallest number of bits needed (in the worst case) is called the monotone communication complexity of the problem.

### D17. monotone communication complexity

- **Chinese term:** monotone 通信复杂性
- **Evidence:** PDF p.607-612; confidence `medium`

It can be shown that the monotone formula size of f is at least exp (cm) for a positive constant c if and only if the monotone communication complexity of f is at least c ′ m for a positive constant c ′.


## Formulae and mathematical expressions

Formulae are transcribed from the PDF math fonts, script positions, and layout into Markdown LaTeX. Each item retains its Unicode source transcription, page, and confidence; `low` and `medium` items should be checked against the source page. Formula candidates that are incomplete or contain mixed prose are retained as plain-text source fragments instead of being sent to the math renderer.

### F1. equation-or-identity · PDF p.608 · `high`

$$
{0, 1}-string x = (x_{1},..., x_{n})
$$

- **Source transcription:** `{0, 1}-string x = (x1,..., xn)`
- **Context:** it a function f from In to Im as follows. Given a different from the time taken by the Turing machine. This provides us with a potential method of proving take the value xi. Then use the gates of the circuit to
- **Transcription note:** clean mathematical typography

### F2. mathematical-expression · PDF p.608 · `high`

$$
S(f_{n})
$$

- **Source transcription:** `S(fn)`
- **Context:** can prove that S(fn) grows very rapidly with n, then
- **Transcription note:** clean mathematical typography

### F3. equation-or-identity · PDF p.608 · `high`

$$
y_{1},..., y_{m}, \text{then} f(x_{1},..., x_{n}) = (y_{1},..., y_{m} ).
$$

- **Source transcription:** `y1,..., ym, then f(x1,..., xn) = (y1,..., ym).`
- **Context:** find the values at the outputs v1,..., vm. If these are can prove that S(fn) grows very rapidly with n, then we have proved that the Turing complexity of f is very It is not hard to prove that any function from In to
- **Transcription note:** clean mathematical typography

### F4. mathematical-expression · PDF p.608 · `medium`

$$
P \ne NP.
$$

- **Source transcription:** `P ≠NP.`
- **Context:** large. If f is a problem in NP, then this proves that Im can be computed in this way. Thus, we say that AND, OR, and NOT gates, or more briefly “∧”, “∨”, and “¬”, The circuit model of computation is finite rather than
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F5. mathematical-expression · PDF p.608 · `medium`

$$
{0, 1}
$$

- **Source transcription:** `{0, 1}`
- **Context:** to {0, 1}, with f (x) taking the value 1 if and only if the
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F6. mathematical-expression · PDF p.608 · `high`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
\to {_{n}0, 1}
```

- **Source transcription:** `n →{0, 1}`
- **Context:** then we obtain a function fn : In →{0, 1}, and we can
- **Transcription note:** clean mathematical typography

### F7. mathematical-expression · PDF p.608 · `high`

$$
S(f_{n}).
$$

- **Source transcription:** `S(fn).`
- **Context:** then we obtain a function fn : In →{0, 1}, and we can that NP-complete sets do not have polynomial-size circuits. Why do we believe this conjecture? It would be If we do this for every n, then we obtain an esti-
- **Transcription note:** clean mathematical typography

### F8. equation-or-identity · PDF p.608 · `high`

$$
P = NP.
$$

- **Source transcription:** `P = NP.`
- **Context:** nice to be able to say that its falsehood implied that mate for the growth rate of S(fn) as n tends to infinity. Writing f for the infinite sequence of functions We do not quite know that, but we do know that if it
- **Transcription note:** clean mathematical typography

### F9. definition · PDF p.608 · `high`

$$
(f_{1}, f_{2},... )
$$

- **Source transcription:** `(f1, f2,...)`
- **Context:** (f1, f2,...), let us define S(f) to be the function that
- **Transcription note:** clean mathematical typography

### F10. definition · PDF p.608 · `high`

$$
n to S(f_{n}).
$$

- **Source transcription:** `n to S(fn).`
- **Context:** (f1, f2,...), let us define S(f) to be the function that is false then “the polynomial-time hierarchy collapses.” Roughly speaking, this means that a whole system of This is an important definition because of the fol-
- **Transcription note:** clean mathematical typography

### F11. inequality · PDF p.609 · `high`

$$
) < n(
$$

- **Source transcription:** `) < n(`
- **Context:** an algorithm that yields S(MULT) < n(log n)2. Since
- **Transcription note:** clean mathematical typography

### F12. inequality · PDF p.609 · `high`

$$
m > 2^{n/ 2} /n
$$

- **Source transcription:** `m > 2n/2/n`
- **Context:** tions unless m > 2n/2/n. Furthermore, the proportion
- **Transcription note:** clean mathematical typography

### F13. inequality · PDF p.609 · `high`

$$
S(f) \ge n
$$

- **Source transcription:** `S(f) ⩾n`
- **Context:** inputs), we trivially must have S(f) ⩾n, just to read
- **Transcription note:** clean mathematical typography

### F14. equation-or-identity · PDF p.611 · `high`

$$
x = (x_{1}, x_{2})
$$

- **Source transcription:** `x = (x1, x2)`
- **Context:** x = (x1, x2) is a Boolean string of length 2, then PAR(x)
- **Transcription note:** clean mathematical typography

### F15. mathematical-expression · PDF p.611 · `high`

$$
(\neg x_{1} \land x_{2}) \lor (x_{1} \land \neg x_{2}).
$$

- **Source transcription:** `(¬x1 ∧x2) ∨(x1 ∧¬x2).`
- **Context:** replace the arithmetic operations above. For example, if x = (x1, x2) is a Boolean string of length 2, then PAR(x) Any formula can be represented by a circuit, but this circuit has the additional property that its underlying
- **Transcription note:** clean mathematical typography

### F16. mathematical-expression · PDF p.611 · `high`

$$
(x_{1},..., x_{2 n} )
$$

- **Source transcription:** `(x1,..., x2n)`
- **Context:** is, by using the fact that PAR(x1,..., x2n) is equal to
- **Transcription note:** clean mathematical typography

### F17. mathematical-expression · PDF p.611 · `high`

$$
(PAR(x_{1},..., x_{n}), PAR(x_{n + 1},..., x_{2 n} ))
$$

- **Source transcription:** `(PAR(x1,..., xn), PAR(xn+1,..., x2n))`
- **Context:** By recursively using the above formula for PAR, that is, by using the fact that PAR(x1,..., x2n) is equal to formula for the parity of n variables that has size n2. Given the fact that PAR has a simple circuit of linear
- **Transcription note:** clean mathematical typography

### F18. mathematical-expression · PDF p.611 · `high`

$$
at^{2} + bt + c
$$

- **Source transcription:** `at2+ bt + c`
- **Context:** a quadratic polynomial at2+ bt + c with b2> 4ac,
- **Transcription note:** clean mathematical typography

### F19. inequality · PDF p.611 · `high`

$$
b^{2} > 4ac,
$$

- **Source transcription:** `b2> 4ac,`
- **Context:** a quadratic polynomial at2+ bt + c with b2> 4ac,
- **Transcription note:** clean mathematical typography

### F20. mathematical-expression · PDF p.611 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
b^{2} -4ac)/2a
```

- **Source transcription:** `b2-4ac)/2a`
- **Context:** b2-4ac)/2a. This is an arithmetic formula. In
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F21. mathematical-expression · PDF p.611 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
(-b +
```

- **Source transcription:** `(-b +`
- **Context:** √ b2-4ac)/2a. This is an arithmetic formula. In Boolean formulas the logical operations “¬”, “∧”, “∨” IV.
- **Transcription note:** unknown PDF glyph, control glyph, or unbalanced delimiters

### F22. mathematical-expression · PDF p.612 · `medium`

$$
P \ne NP
$$

- **Source transcription:** `P ≠NP`
- **Context:** The connection between natural proofs that P ≠NP
- **Transcription note:** fragment, residual prose, or long multi-line expression

### F23. equation-or-identity · PDF p.612 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (y) =
```

- **Source transcription:** `f (y) =`
- **Context:** f (x) = 0 and f (y) = 1. If f is not monotone, then one
- **Transcription note:** expression appears truncated

### F24. equation-or-identity · PDF p.612 · `low`

> **Formatting status:** The PDF text layer produced an incomplete or mixed-text fragment. It is preserved as plain text and is not sent to the math renderer.

```text
f (x) =
```

- **Source transcription:** `f (x) =`
- **Context:** f (x) = 0 and f (y) = 1. If f is not monotone, then one
- **Transcription note:** expression appears truncated

### F25. mathematical-expression · PDF p.612 · `high`

$$
p : F^{n} \to F^{m}
$$

- **Source transcription:** `p : Fn→Fm`
- **Context:** p : Fn→Fm, and every homogeneous polynomial func-
- **Transcription note:** clean mathematical typography

### F26. mathematical-expression · PDF p.612 · `high`

$$
x^{2} -y^{2}
$$

- **Source transcription:** `x2-y2`
- **Context:** mial x2-y2, which as written requires two multiplica-
- **Transcription note:** clean mathematical typography

### F27. mathematical-expression · PDF p.612 · `high`

$$
(x + y)(x -y)
$$

- **Source transcription:** `(x + y)(x -y)`
- **Context:** (x + y)(x -y) which requires instead one multipli-
- **Transcription note:** clean mathematical typography

### F28. mathematical-expression · PDF p.612 · `high`

$$
S_{F}(p)
$$

- **Source transcription:** `SF(p)`
- **Context:** We denote by SF(p) the smallest possible size of a
- **Transcription note:** clean mathematical typography


## Theorems, propositions, and theory statements

### T1. Formula / identity · PDF p.607-612 · `medium`

This can be coded as a function f from I to {0, 1}, with f (x) taking the value 1 if and only if the formula corresponding to x is satisfiable.

### T2. Theory statement · PDF p.607-612 · `medium`

If f is a problem in NP, then this proves that P ≠ NP.

### T3. Conjecture · PDF p.607-612 · `high`

Therefore, we have another big conjecture of theoretical computer science: that NP-complete sets do not have polynomial-size circuits.

### T4. Conjecture · PDF p.607-612 · `high`

Why do we believe this conjecture?

### T5. Theorem · PDF p.607-612 · `high`

But then, in 1985, a new technique called the approximation method was invented to prove the remarkable theorem that CLIQUE has super-polynomial monotone complexity.

### T6. Conjecture · PDF p.607-612 · `high`

CLIQUE is a well-known NP-complete problem, so the above theorem provides us with an explicit monotone function, conjectured not to be in P, that cannot be computed by small monotone circuits.

### T7. Formula / identity · PDF p.607-612 · `medium`

5.1.4 Formula Size Formulas are perhaps the most standard way in which mathematicians express functions.

### T8. Formula / identity · PDF p.607-612 · `medium`

For example, given a quadratic polynomial at 2 + bt + c with b 2 > 4 ac, the larger of its two roots is represented in terms of its (input) coefficients a, b, and c by the formula √ b 2 - 4 ac)/ 2 a.

### T9. Formula / identity · PDF p.607-612 · `medium`

This is an arithmetic formula.

### T10. Formula / identity · PDF p.607-612 · `medium`

For example, if x = (x 1, x 2) is a Boolean string of length 2, then PAR (x) is given by the formula (¬ x 1 ∧ x 2) ∨ (x 1 ∧¬ x 2).

### T11. Formula / identity · PDF p.607-612 · `medium`

Any formula can be represented by a circuit, but this circuit has the additional property that its underlying DAG is a tree.

### T12. Formula / identity · PDF p.607-612 · `medium`

By recursively using the above formula for PAR, that is, by using the fact that PAR (x 1,..., x 2 n) is equal to PAR (PAR (x 1,..., x n), PAR (x n + 1,..., x 2 n)), we obtain a formula for the parity of n variables that has size n 2.

### T13. Formula / identity · PDF p.607-612 · `medium`

Can we give super-polynomial lower bounds on formula size?

### T14. Formula / identity · PDF p.607-612 · `medium`

It can be shown that the monotone formula size of f is at least exp (cm) for a positive constant c if and only if the monotone communication complexity of f is at least c ′ m for a positive constant c ′.

### T15. Formula / identity · PDF p.607-612 · `medium`

The corresponding statement also holds for general formula size and general communication complexity.

### T16. Theorem · PDF p.607-612 · `high`

Remarkably, for circuit complexity this vague feeling has been made into a precise theorem.

### T17. Theory statement · PDF p.607-612 · `medium`

One interpretation of this result is that it shows that general circuit lower bounds are “independent” of a certain natural fragment of peano arithmetic [III.67].


## Mathematical concept inventory

- **bits — bits** · PDF p.607
- **AND gate — 与gate** · PDF p.607
- **OR gate — 或 gate** · PDF p.607
- **NOT — 非** · PDF p.607
- **gate — gate** · PDF p.607
- **any — any** · PDF p.608
- **complete basis — complete basis** · PDF p.608
- **uniformity — uniformity** · PDF p.608
- **linear — 线性** · PDF p.608
- **nonuniform — nonuniform** · PDF p.608
- **finite — 有限** · PDF p.609
- **Basic Results and Questions — 基本 Results与问题** · PDF p.609
- **most Boolean functions require exponential-size — 多数 Boolean 函数 require exponential-size** · PDF p.609
- **circuits — circuits** · PDF p.609
- **explicit — 显式** · PDF p.609
- **nontrivial — nontrivial** · PDF p.609
- **quadratic — 二次** · PDF p.609
- **Monotone Circuits — Monotone Circuits** · PDF p.609
- **clique — clique** · PDF p.609
- **destroy — destroy** · PDF p.609
- **monotone — monotone** · PDF p.610
- **is — 是** · PDF p.610
- **super-polynomial — super-polynomial** · PDF p.610
- **mono- — mono** · PDF p.610
- **tone circuit — tone circuit** · PDF p.610
- **approximation method — 近似方法** · PDF p.610
- **depth — depth** · PDF p.610
- **parallel time — parallel time** · PDF p.610
- **every — every** · PDF p.610
- **and — 与** · PDF p.610
- **unbounded — unbounded** · PDF p.610
- **Bounded-Depth Circuits — Bounded-Depth Circuits** · PDF p.610
- **fan-in — fan-in** · PDF p.611
- **random restriction method — 随机 restriction 方法** · PDF p.611
- **Formula Size — 公式大小** · PDF p.611
- **tree — tree** · PDF p.611
- **mem- — mem** · PDF p.611
- **ory — ory** · PDF p.611
- **communication complexity method — 通信复杂性方法** · PDF p.611
- **there is no natural proof that — 存在是 no natural 证明该** · PDF p.612
- **pseudorandomness — 伪随机性** · PDF p.612
- **monotone communication complexity — monotone 通信复杂性** · PDF p.612
- **communi- — communi** · PDF p.612
- **cation complexity — cation 复杂性** · PDF p.612
- **Why Is It so Difficult to Prove Lower Bounds? — 为什么要研究是 It so Difficult Prove Lower 界？** · PDF p.612
- **general — 一般** · PDF p.612
- **nat- — nat** · PDF p.612
- **ural proofs — ural 证明** · PDF p.612

## Expanded source cross-references

### R1. The Fast Fourier Transform (III.26)

- **Chinese title:** 快速傅里叶变换
- **Graph node:** `concept-fft`
- **Occurrences:** 1
- **Evidence PDF pages:** 609
> ber of steps is proportional to n 2. This can be greatly improved (via fast fourier transforms [III.26]) to an algorithm that yields S (MULT) < n(log n) 2. Since

### R2. The Peano Axioms (III.67)

- **Chinese title:** 皮亚诺公理
- **Graph node:** `concept-peano-axioms`
- **Occurrences:** 1
- **Evidence PDF pages:** 612
> general circuit lower bounds are “independent” of a certain natural fragment of peano arithmetic [III.67]. This gives a hint that the P versus NP question may

### R3. The Axioms of ZFC (IV.22 §3.1)

- **Chinese title:** The Axioms of ZFC
- **Graph node:** `section-field-set-theory-3-1-the-axioms-of-zfc-6009b14`
- **Occurrences:** 1
- **Evidence PDF pages:** 612
> be independent of all of Peano arithmetic, or even of the axioms of zfc [IV.22 §3.1], although few believe the latter to be the case.

### R4. The Prime Number Theorem and the Riemann Hypothesis (V.26)

- **Chinese title:** 素数定理与黎曼猜想
- **Graph node:** `result-pnt-rh`
- **Occurrences:** 1
- **Evidence PDF pages:** 612
> ematical problem, such as the riemann hypothesis [V.26], for example, and the typical answer would be rather vague: that it seems that the current tools and


## Verification boundary

Definition sentences, theory statements, and concept markers come from the PDF text layer; formulae are transcribed from math-font and geometric information. Every item retains a PDF page and confidence flag. Complex matrices, fractions, radicals, scripts, and multiline expressions should still be checked against the source PDF.

<!-- MATH-CONTENT:END -->
