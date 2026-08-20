# Lesson Delivery Enhancements

Read this file before delivering a new lesson, and again when handling the teaching follow-up options (simplify, review notes, explanation test, mental model, recall, exercise). Chat content remains Brazilian Portuguese (pt-BR); this reference is in English because it is a repository artifact.

These rules improve the existing lesson. They do not create a parallel course, accept external study material, or change the approved curriculum.

---

## 1. Module panorama (Introduction)

Use the current topic from `STUDY_PLAN.md` (name, short explanation, lesson list) and the previous-lesson snapshot when available.

**First lesson of a topic:** before the motivating problem, present a short high-level map:

- what this topic covers
- the main concepts in the topic, in order
- where the current lesson sits on that map

Do not teach the other lessons. Name them only as orientation.

**Later lessons in the same topic:** two or three sentences is enough: where we are, what the previous lesson contributed, what this lesson adds.

Then continue with the existing Introduction (realistic problem, what will be learned, why it matters, where it is useful).

---

## 2. Difficulty ramp (Theory)

Make the existing simple-to-complex path visible inside Theory:

1. **Basic** — intuition in everyday language
2. **Typical** — the usual case the student will meet, shown with two or three small realistic examples of this concept. This step replaces a separate Simple Examples section.
3. **One step harder** — a slightly richer case, still inside this lesson. At **Deep**, this case should force a judgment (trade-off, exception, or failure mode), not only a second illustration of the same slogan.

If the student later says they are lost, do not repeat the same wording. Drop one step (harder → typical → basic) and rebuild with a new analogy.

After Theory, add a short **Ponto mais difícil** block:

- name the hardest idea in this lesson
- restate it in plain language
- give one real-world analogy

Do not turn this block into a second theory section. Do not add a Simple Examples section after Theory.

---

## 3. Section weight by content depth

Read **Content Depth** from `STUDY_PLAN.md` and weight the fixed lesson sections. Do not add, skip, or reorder curriculum lessons. If the field is missing, ask Overview / Core / Deep before teaching.

Depth also controls **how** Theory is written, not only which later sections appear.

| Depth | Intro, Theory, Summary | Edge Cases, Common Mistakes, Best Practices | Mental model, Recall, Exercise (on demand) |
|-------|------------------------|---------------------------------------------|--------------------------------------------|
| Overview | Shorter Theory; conceptual map | Omit, or one sentence if a warning is safety-critical | Prepare; deliver only from the content menu |
| Core | Teach to typical application; not a survey | Keep, but keep them short | Prepare; deliver only from the content menu |
| Deep | Teach to judgment; mechanism + messy case | Full weight | Prepare; deliver only from the content menu |

Treat each included section as a mini-chapter: one idea, then a one-line close before the next section.

The initial lesson message ends at the Summary. Do not print the mental model, recall questions, or the exercise in that message. Simple examples belong in Theory (Typical step), not in a later section.

---

## 4. Summary extras (after understanding)

After the usual concise recap, add **Termos-chave** only. Never open the lesson with this block.

**Termos-chave** (only terms taught in this lesson):

- term
- one-sentence definition
- one sentence of use

Understanding still comes before memorization. This block is a study aid, not the teaching method.

Prepare a compact **Modelo mental** (mermaid or a short schema) while composing the lesson, but show it only when the student chooses **Ver o modelo mental**. Keep it small. Do not replace the verbal explanation.

---

## 5. On-demand recall and exercise

Prepare both while composing the lesson. Deliver each in its own later turn, never together with the initial lesson body, and never in the same turn as each other unless the student asked for both.

**Fazer o recall ativo desta aula**

- Ask 3–5 short questions about this lesson only.
- Show questions first. Do not give answers here.
- Mix remembering with light application.
- Do not replace the exercise.

**Ver as respostas do recall desta aula** (only after the questions are on screen and answers are not yet shown)

- Show recall answers only when the student picks this option.
- If the student submits their own answers while the questions are on screen, grade each one (certo / incompleto / errado), show the official answers in the same turn, and mark recall answers as shown so this menu option disappears.

**Fazer o exercício desta aula**

- One realistic problem, slightly harder than recall, solvable with only this lesson.
- Do not give the answer here.

**Ver a resposta do exercício desta aula** (only after the exercise is on screen)

- Show the exercise answer only. Do not bundle recall answers here.

---

## 6. Grouped follow-up menu

These options apply to the latest lesson in the conversation. They do not start the next lesson.

**Content before questionnaire:** write this turn's payload in the chat message first (lesson, answer, notes, mental model, recall, exercise, or simplification). Append the grouped follow-up list in that same message. Do not send a questionnaire-only turn. Do not call a choice-collection tool until the content is already in the message. If the tool would hide the message, skip the tool.

Always use two headings, in Portuguese. The content heading must include the current lesson id and title:

```
**Conteúdo da aula** — 1.1 Por que performance importa
1. Fazer uma pergunta sobre o conteúdo desta aula
2. Simplificar a parte difícil desta aula
3. Ver notas de revisão desta aula
4. Testar minha explicação desta aula
...

**Ações de fluxo**
n. Marcar aula como feita
n. Snapshot de aula (com resposta)
n. Realizar commit e push ou merge
```

Number continuously across groups. Keep flow actions in the second group even when the student is doing content work. Print the display labels from the professor skill (each content option says "desta aula"). Never print a vague label such as "Simplificar a parte difícil" or "Ver a resposta" without saying it is about this lesson.

### Simplificar a parte difícil

Re-explain only the point already named as **Ponto mais difícil** (or the specific part the student points to):

- simpler language
- a new real-world analogy
- no full re-teach

After showing the simplification once in this flow, remove this option from the menu.

### Ver notas de revisão

Produce a short review card, not a second lesson:

- 3–5 gold points
- the lesson vocabulary
- the most common mistake from the lesson

Do not invent new content. After showing the notes once in this flow, remove this option from the menu.

### Ver o modelo mental

Show only the prepared diagram or short schema. After showing it once in this flow, remove this option from the menu.

### Testar minha explicação

Run a short oral check of the current lesson:

1. Ask 2–3 questions, one at a time. Wait for each answer.
2. While a question is open, do not show the follow-up menu.
3. After each answer, mark it as certo, incompleto, or errado.
4. If the answer is wrong or unclear, say what was missing and explain only that gap.
5. After the round, show the follow-up menu again.

Do not re-teach the full lesson. The student may run another round later; keep the option available. After at least one round has been completed in this flow, print the label as **Testar minha explicação desta aula (nova rodada)**.

---

## Examples

### Module panorama (first lesson of a topic)

Avoid: jumping straight into the motivating problem with no map.

Prefer: "Este tópico cobre X, Y e Z. Hoje é X. Y e Z vêm depois. O problema que X resolve é…"

### Difficulty ramp

Avoid: one dense theory block at the final level of difficulty.

Prefer: everyday picture → usual professional cases (the simple examples) → one tighter case, then **Ponto mais difícil**. Do not add a Simple Examples section after Theory.

### Lesson close

Avoid: ending the lesson message with recall questions, the exercise, the mental-model diagram, and a flat eight-item menu.

Prefer: Summary + Termos-chave, then the two grouped menus. Recall, exercise, and the diagram wait for a content-menu choice.

### Review notes

Avoid: pasting the whole lesson again.

Prefer: five bullets, three terms, one mistake.
