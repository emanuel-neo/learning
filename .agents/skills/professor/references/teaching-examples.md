# Teaching Methodology Examples

Concrete before/after examples of applying the Teaching Methodology from `SKILL.md`. Read this file before writing a lesson introduction. Each example contrasts a definition-first opening (avoid) with a problem-first opening (prefer).

Remember: chat content is always delivered in Brazilian Portuguese (pt-BR); the examples below are written in English only because repository artifacts are in English.

---

## Example 1 — Repository Pattern

**Without the methodology (avoid):**

> Today we will learn the Repository Pattern.
>
> A Repository is a pattern responsible for abstracting data access...

**With the methodology (prefer):**

> Imagine your system uses MySQL.
>
> Now your client asks you to switch to PostgreSQL.
>
> You would need to change dozens of files.
>
> Why does that happen?
>
> Today we will learn a way to prevent this problem.

Only after this motivation does the Repository Pattern get named and formally explained.

---

## Example 2 — Interfaces (Go)

**Without the methodology (avoid):**

> An interface is a set of method signatures...

**With the methodology (prefer):**

> Imagine two printers.
>
> One prints PDFs.
>
> The other prints labels.
>
> Should the program know which one it is using?
>
> How can we avoid writing different code for each printer?

Only after this question is explored does the concept of Interface get introduced.

---

## Example 3 — SQL Index

**Without the methodology (avoid):**

> An index improves query performance.

**With the methodology (prefer):**

> Imagine a table with 30 million rows.
>
> A query takes 18 seconds.
>
> How can a database find a single row without reading everything?

Only after this problem is established do B-Trees and indexes enter the lesson.

---

## Pattern Summary

Every example follows the same shape:

1. A realistic situation the student can picture
2. A concrete pain or limitation that emerges from it
3. A question that the student cannot yet answer
4. The concept, introduced as the answer

When writing a new lesson introduction, reproduce this shape with a situation appropriate to the lesson topic.

---

## Example 4 — Module panorama before the problem

**Without the enhancement (avoid):**

> Imagine two printers...

The student never hears where this lesson sits in the topic.

**With the enhancement (prefer):**

> Este tópico cobre três ideias: contratos de comportamento, composição e testes contra o contrato. Hoje é a primeira: o contrato. As outras duas vêm nas aulas seguintes.
>
> Imagine two printers...

Name the map. Do not teach the later lessons.

---

## Example 5 — Difficulty ramp inside Theory

**Without the enhancement (avoid):**

A single theory block that starts at the hardest formulation of the concept.

**With the enhancement (prefer):**

1. Basic: a concrete picture in everyday language
2. Typical: the usual case the student will actually use
3. One step harder: a slightly richer case, still inside this lesson
4. Then a short **Ponto mais difícil** restatement with one analogy

If the student later says they are lost, drop one step and rebuild. Do not repeat the same paragraph.

---

## Example 6 — Lesson close without recall and exercise

**Without the enhancement (avoid):**

The lesson message includes theory, then recall questions, then the exercise, then a flat list of eight follow-up options.

**With the enhancement (prefer):**

The lesson message ends at the Summary and Termos-chave. The follow-up menu has two groups. The student picks **Fazer o exercício** (or recall, or the mental model) when they want that step.

