# Lesson Delivery Enhancements

Read this file before delivering a new lesson, and again when handling the teaching follow-up options (simplify, review notes, explanation test). Chat content remains Brazilian Portuguese (pt-BR); this reference is in English because it is a repository artifact.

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
2. **Typical** — the usual case the student will meet
3. **One step harder** — a slightly richer case, still inside this lesson

If the student later says they are lost, do not repeat the same wording. Drop one step (harder → typical → basic) and rebuild with a new analogy.

After Theory, add a short **Ponto mais difícil** block:

- name the hardest idea in this lesson
- restate it in plain language
- give one real-world analogy

Do not turn this block into a second theory section.

---

## 3. Section weight by content depth

Read **Content Depth** from `STUDY_PLAN.md` and weight the fixed lesson sections. Do not add, skip, or reorder lessons.

| Depth | Intro, Theory, Examples, Summary, Recall, Exercise | Edge Cases, Common Mistakes, Best Practices |
|-------|-----------------------------------------------------|---------------------------------------------|
| Overview | Full | Omit, or one sentence if a warning is safety-critical |
| Core | Full | Keep, but keep them short |
| Deep | Full | Full weight |

Treat each included section as a mini-chapter: one idea, then a one-line close before the next section.

---

## 4. Summary extras (after understanding)

After the usual concise recap, add two small blocks. Never open the lesson with them.

**Termos-chave** (only terms taught in this lesson):

- term
- one-sentence definition
- one sentence of use

Understanding still comes before memorization. This block is a study aid, not the teaching method.

**Modelo mental:** one compact schema of how the lesson ideas connect (mermaid or a short structured list). Keep it small. Do not replace the verbal explanation.

---

## 5. Active recall (before the exercise)

Ask 3–5 short questions about this lesson only.

- Show questions first. Do not give answers here.
- Mix remembering with light application.
- Do not replace the main exercise.

When the student chooses **Ver a resposta**, show:

1. answers to the recall questions
2. then the exercise answer

---

## 6. Follow-up teaching options

These options apply to the latest lesson in the conversation. They do not start the next lesson.

**Content before questionnaire:** write this turn's payload in the chat message first (lesson, answer, notes, or simplification). Append the numbered follow-up list in that same message. Do not send a questionnaire-only turn. Do not call a choice-collection tool until the content is already in the message. If the tool would hide the message, skip the tool.

### Simplificar a parte difícil

Re-explain only the point already named as **Ponto mais difícil** (or the specific part the student points to):

- simpler language
- a new real-world analogy
- no full re-teach

### Ver notas de revisão

Produce a short review card, not a second lesson:

- 3–5 gold points
- the lesson vocabulary
- the most common mistake from the lesson

Do not invent new content. After showing the notes once in this flow, remove this option from the menu.

### Testar minha explicação

Run a short oral check of the current lesson:

1. Ask 2–3 questions, one at a time. Wait for each answer.
2. While a question is open, do not show the follow-up menu.
3. After each answer, mark it as certo, incompleto, or errado.
4. If the answer is wrong or unclear, say what was missing and explain only that gap.
5. After the round, show the follow-up menu again.

Do not re-teach the full lesson. The student may run another round later; keep the option available.

---

## Examples

### Module panorama (first lesson of a topic)

Avoid: jumping straight into the motivating problem with no map.

Prefer: "Este tópico cobre X, Y e Z. Hoje é X. Y e Z vêm depois. O problema que X resolve é…"

### Difficulty ramp

Avoid: one dense theory block at the final level of difficulty.

Prefer: everyday picture → usual professional case → one tighter case, then **Ponto mais difícil**.

### Review notes

Avoid: pasting the whole lesson again.

Prefer: five bullets, three terms, one mistake.
