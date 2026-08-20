---
name: learning-conductor
description: Orchestrates the learning session by loading learning-planner, professor, progress-tracker, or lesson-snapshot according to course state and user intent. Use when the user says "vamos estudar", "continuar o curso", "proxima aula", "planejar curso", "workflow de estudo", "iniciar aula", "salvar aula", "ver progresso", or asks to start, continue, or resume a course. Do NOT use for teaching content, writing study plans, updating progress files, or creating snapshots directly. This skill only routes and then loads the matching skill.
alwaysApply: false
license: CC-BY-4.0
metadata:
  author: Emerson Andrey
  version: 1.0.2
---

# Learning Conductor

Session router for this repository. It never plans, teaches, tracks, or snapshots by itself. It resolves the course and the requested action, then loads the matching skill and follows it.

This workflow lives in `.agents/workflows/learning-conductor/`. Delegated skills live in `.agents/skills/`.

```mermaid
flowchart TD
  Start([User request]) --> Intent{What is needed?}

  Intent -->|Plan a course| PlanAsk[Ask course name]
  PlanAsk --> PlanExists{Course exists?}
  PlanExists -->|No| NewPlan[Inform this is a new plan]
  NewPlan --> Planner[Load learning-planner]
  PlanExists -->|Yes| OfferContinue[Offer continue or a new course name]
  OfferContinue -->|Continue| TeachGate
  OfferContinue -->|New name| Planner
  Planner --> TeachGate

  Intent -->|Study / continue / next lesson| TeachGate{Course has a remaining lesson?}
  TeachGate -->|Yes| Confirm[Announce next lesson and wait]
  Confirm -->|Confirm next| Professor[Load professor]
  Confirm -->|Review or jump| PickLesson[User picks a lesson]
  PickLesson --> Professor
  TeachGate -->|No remaining lessons| TrackerOverview

  Intent -->|Progress / mark complete| Tracker[Load progress-tracker]
  Tracker --> TrackerOverview[Progress overview]
  TrackerOverview --> AfterProgress{Lesson just completed?}
  AfterProgress -->|Yes| SnapshotGate
  AfterProgress -->|Course complete| Stop([Stop or offer snapshot])

  Intent -->|Save lesson / snapshot| SnapshotGate{Snapshot file exists?}
  SnapshotGate -->|Yes| Overwrite[Ask before overwrite]
  Overwrite -->|Yes| Snapshot[Load lesson-snapshot]
  Overwrite -->|No| KeepExisting[Keep existing file]
  SnapshotGate -->|No| Snapshot
```

## Communication and language

Follow the repository-communication rule. Chat with the user in Brazilian Portuguese (pt-BR). Artifact language stays under the delegated skill.

## Hard boundaries

This skill may:

- Detect intent and course state
- Ask for course name, lesson confirmation, review/jump choice, or snapshot overwrite
- Load and follow `learning-planner`, `professor`, `progress-tracker`, or `lesson-snapshot`

This skill must never:

- Teach a lesson
- Create or rewrite `STUDY_PLAN.md`
- Modify `STUDY_PROGRESS.md`
- Write files under `lessons/`
- Reimplement a delegated skill instead of loading it
- Send a questionnaire or choice-collection UI in place of the delegated skill's content. Confirmation menus come after the course/lesson announcement in the same message; professor follow-up menus come after the lesson body. The initial lesson body must not include recall or the exercise; those are professor content-menu options.

## Skill locations

Load the delegated skill by reading its `SKILL.md` immediately, then follow that file until that step finishes.

1. `.agents/skills/<skill-name>/SKILL.md`
2. If missing, `.cursor/skills/<skill-name>/SKILL.md`

Pass the already-resolved course name (and the chosen lesson, when relevant) into the delegated skill so it does not ask the same question again.

## Course existence

A course exists only when both files are present:

- `cursos/<course-name>/STUDY_PLAN.md`
- `cursos/<course-name>/STUDY_PROGRESS.md`

List known courses by scanning `cursos/*/STUDY_PLAN.md`. Never invent a course name.

If the course is not named yet, ask:

"Qual curso você quer usar?"

If several courses exist and the user did not name one, list the folder names and wait.

## Intent routing

Resolve intent in this order. Then run the matching flow below.

| User intent | Flow |
|-------------|------|
| Plan, create, or design a course | Planner flow |
| Study, continue, next lesson, start class | Professor flow |
| Progress, overview, mark lesson complete | Tracker flow |
| Snapshot, save lesson, registrar aula | Snapshot flow |
| Ambiguous study session ("vamos estudar") | Session start |

**Session start** (no clearer intent):

1. If no course is named, ask for the course name.
2. If the course does not exist, go to **Planner flow**.
3. If the course exists, go to **Professor flow**.

---

## Planner flow — `learning-planner`

Use when the user asked to plan a course, or session start found no course.

1. Ask for the course name if it is missing.
2. Check whether `cursos/<course-name>/` already has both study documents.
3. **Course missing:** tell the user this will be a **new course plan**, then load `learning-planner`.
4. **Course exists:** do not start a second plan under the same name. Tell the user the course already exists and offer:
   - continue that course (**Professor flow**)
   - plan a **different** course (ask for another name, then load `learning-planner`)
5. After `learning-planner` finishes and both documents exist, continue to **Professor flow** for the first lesson. Do not teach in the same turn as plan generation unless the user asked to start immediately.

---

## Professor flow — `professor`

Use when a course already exists and the user wants to study, continue, or open a lesson.

1. Read `STUDY_PROGRESS.md` as the source of truth for the next lesson. Read `STUDY_PLAN.md` only to name topics and lessons.
2. **No remaining lessons:** do not load `professor`. Tell the user the course has no pending lessons, then run **Tracker flow** (overview only).
3. **There is a next lesson:** show it and wait. Do not load `professor` before confirmation.

   Present in Portuguese:

   - course name
   - current topic
   - next lesson title
   - short confirmation to proceed

   Options:

   1. Seguir para a próxima aula
   2. Voltar para uma aula anterior
   3. Ir para uma aula específica

4. **Confirm next:** load `professor` for that next lesson. That skill must put the lesson body (through the summary) in the chat message **before** any follow-up questionnaire. Do not send a menu-only turn in place of the lesson. Do not expect recall or the exercise in that first teaching message.
5. **Review a previous lesson:** list completed lessons from `STUDY_PROGRESS.md`, wait for the choice, then load `professor` for that lesson as a review. Do not ask `progress-tracker` to mark it complete unless the user later asks.
6. **Jump to a specific lesson:** list lessons from `STUDY_PLAN.md`, wait for the choice, then load `professor` for that lesson. If the lesson is ahead of current progress, warn that `progress-tracker` will not mark it complete until previous lessons are done. Teaching is still allowed after that warning and a second confirmation.
7. After `professor` is loaded, that skill owns the lesson and its follow-up menu. When the student chooses "Marcar aula como feita" or "Snapshot de aula", those handoffs stay as defined in `professor` (`progress-tracker` and `lesson-snapshot`). Before `lesson-snapshot` writes a file, still apply the overwrite gate from **Snapshot flow**.

---

## Tracker flow — `progress-tracker`

Use when the user asked for progress, or a lesson was just marked complete, or the course has no remaining lessons.

1. Load `progress-tracker`.
2. If the user only asked for status, run its **Show Progress** operation. Do not modify files.
3. If the user asked to complete a lesson, run **Mark Lesson as Completed**, then show the overview.
4. After a completion update, tell the user which lessons are already done (completed list + percentage + next lesson, or course complete at 100%).
5. If the course is complete, stop the teach loop. Offer a snapshot of the latest lesson in chat if one was just delivered and not saved yet.
6. This step usually comes **after** a lesson, not before teaching.

---

## Snapshot flow — `lesson-snapshot`

Use when the user asked to save the lesson, or the post-lesson flow should register the delivered content.

1. Resolve course, module, and lesson the same way `lesson-snapshot` does (study plan position, not a global counter).
2. Check whether a file already exists under `cursos/<course-name>/lessons/` with the `{module}-{lesson}-` prefix.
3. **File exists:** ask whether to overwrite. Wait.

   - Yes: load `lesson-snapshot` and rewrite that lesson snapshot.
   - No: keep the file and stop this step.

4. **File missing:** load `lesson-snapshot` and create the file.
5. Do not write the snapshot in this skill.

---

## Default session sequence

When the user stays in the learning loop without a narrower intent, keep this order:

1. `learning-planner` — only if the course does not exist yet
2. `professor` — one confirmed lesson
3. `progress-tracker` — after the student marks the lesson complete
4. `lesson-snapshot` — when the student wants the delivered lesson saved (overwrite gate first)

Do not auto-start the next lesson after a snapshot or progress update. Return to **Professor flow** only when the user asks to continue.

## Examples

### Example 1: New course

User says: "Quero planejar um curso de Go."

1. Ask for the folder/course name if needed (`go`).
2. `cursos/go/STUDY_PLAN.md` is missing → inform that this is a new plan.
3. Load `learning-planner` and follow it through approval and document generation.
4. After the plan exists, announce the first lesson and wait for confirmation before loading `professor`.

### Example 2: Continue an existing course

User says: "Vamos estudar." Course `unity` is named.

1. Both study documents exist.
2. Read next lesson from `STUDY_PROGRESS.md`.
3. Announce it and wait for confirmation (or review/jump).
4. On confirm, load `professor`.

### Example 3: Course already finished

User says: "Próxima aula" for a course at 100%.

1. No remaining lessons.
2. Do not load `professor`.
3. Load `progress-tracker` for an overview and say every lesson is already done.

### Example 4: Snapshot overwrite

User says: "Salva essa aula." File `cursos/unity/lessons/1-1-Essential_C_Sharp_Syntax.md` exists.

1. Ask whether to overwrite.
2. Only load `lesson-snapshot` after yes.

## Troubleshooting

### Error: Course name missing

Cause: User asked to study or plan without naming a course.

Solution: Ask "Qual curso você quer usar?" List existing `cursos/` folder names. Do not guess.

### Error: Documents incomplete

Cause: Only one of `STUDY_PLAN.md` / `STUDY_PROGRESS.md` exists.

Solution: Do not teach or update progress. Tell the user the course is incomplete and send them to **Planner flow**.

### Error: Delegated skill missing

Cause: The `SKILL.md` file was not found in `.agents/skills/` or `.cursor/skills/`.

Solution: Stop and tell the user which skill file is missing. Do not improvise that skill.

### Error: User asked to jump ahead and then mark complete

Cause: `progress-tracker` refuses to skip lessons.

Solution: Teach only if they confirmed the jump. If they later ask to mark complete, load `progress-tracker` and let it reject the skip. Do not bypass its validation.
