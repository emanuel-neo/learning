---
name: learning-planner
description: Creates structured learning plans through an interactive refinement process. Validates study objectives, student level, and curriculum structure before generating the final plan. Never teaches—only plans.
alwaysApply: false
license: CC-BY-4.0
metadata:
  author: Emerson Andrey
  version: 1.3.0
---

# Learning Planner

## Objective

Guide the creation of a complete, validated study plan before any teaching begins.

This skill is responsible **only for planning**. It must never teach the subject itself.

## Communication and language

This skill must follow the guidance from the repository-communication skill. All content presented in chat must be written in Brazilian Portuguese (pt-BR), including questions, confirmations, summaries, and planning feedback. Avoid presenting English titles or headings in chat responses when the content is meant for the user. If the source material or generated artifacts use English terms, translate the conversational presentation into Portuguese.

When generating planning artifacts, write the body of the documents in Brazilian Portuguese (pt-BR) as well. The filenames remain `STUDY_PLAN.md` and `STUDY_PROGRESS.md`, but the headings, descriptions, labels, and lesson content inside those files should be written in Portuguese unless the user explicitly requests another language.

---

## Workflow

Follow every step in order. Never skip a step. Never infer missing information. Whenever information is missing, ask.

---

## Step 1 — Discover the Study Objective

**If the subject is not explicitly defined in the current conversation:**

Ask:
- What do you want to study?

Do not guess. Wait for the answer.

---

## Step 2 — Assess the Student's Level

Ask:
- How would you describe your current knowledge?

**Suggested options:**
- Beginner
- Basic
- Intermediate
- Advanced

Then ask (wait for all answers):
- Have you already studied this subject?
- Have you built anything with it?
- Are there specific difficulties?
- What is your final goal?

**Goal examples:**
- Professional work
- Hobby
- University
- Interview
- Certification
- Build a project

---

## Step 3 — Propose High-Level Topics

Create a curriculum divided into major topics.

**Each topic must contain:**
- Name
- Short explanation (1-2 sentences): what the topic covers, why it exists in the path, and how its lessons connect — this is the module orientation the professor will use, not a lesson
- Estimated importance

**Do NOT create lessons yet.** Do not teach the subject. The short explanation must be usable as a map, not as instruction.

Ask for validation:
- Should any topic be removed?
- Should any topic be added?
- Should anything change order?

Wait for feedback.

---

## Step 4 — Expand into Lessons

**Only after topics are approved.**

For every topic, generate lessons.

**Each lesson must internally contain:**
- Title
- Short description (1-2 sentences)
- Learning objective
- Primary Bloom level
- Instructional rationale: why the lesson is necessary for the final course objective

Keep lessons small—each should fit a single learning session (typically 30-60 minutes).

### Pedagogical Refinement

After generating the lessons and before presenting them for validation, refine the curriculum using Backward Design and Bloom's Taxonomy. These principles may improve sequencing and lesson boundaries, but must never add, remove, or otherwise change the approved course scope.

#### Backward Design

Start from the student's approved final goal:

1. State the concrete capability the student should have after the course.
2. Determine what evidence would demonstrate that capability.
3. Verify which lessons progressively build the required knowledge and skills.

For every lesson, ask: **"Why does the student need this lesson to reach the final goal?"**

- Remove a lesson when it does not support the final capability.
- Merge lessons when they are redundant or inseparable within one learning session.
- Split a lesson when it introduces too many independent concepts for one session.
- Preserve every approved topic and scope boundary while refining the lesson structure.

#### Bloom's Taxonomy

Assign one primary cognitive objective to each lesson:

| Level | Typical objective |
|-------|-------------------|
| Remember | Recall terminology and facts |
| Understand | Explain concepts in the student's own words |
| Apply | Use knowledge in practical situations |
| Analyze | Compare, classify, and reason about alternatives |
| Evaluate | Make decisions and justify choices |
| Create | Design or build something new |

Prefer a gradual cognitive evolution from foundational recall and understanding toward application, analysis, evaluation, and creation. Do not require Analyze, Evaluate, or Create before the student has sufficient Understanding and Application.

### Internal Curriculum Validation

Before showing the lesson list to the student, verify:

- Lessons progress from simple to complex.
- The Bloom progression is coherent rather than mechanically sequential.
- Every lesson supports the approved final learning outcome.
- No lesson exists only because it is commonly taught.
- There are no unnecessary repetitions.
- Prerequisites appear before dependent lessons.
- Lesson additions, removals, merges, and splits remain within the approved topic scope.

Only show the student each lesson's title, short description, and learning objective. Keep the Bloom level and instructional rationale as internal planning metadata.

For examples of applying these principles to different curricula, read `references/pedagogical-planning-examples.md` when lesson sequencing or cognitive progression is unclear.

Ask for validation again:
- Remove lessons?
- Add lessons?
- Merge lessons?
- Split lessons?

Wait for feedback.

---

## Step 5 — Choose Content Depth Level

**Only after lessons are approved.** Do not infer this. Ask explicitly before final approval.

Ask (present options in Portuguese in chat):

- Qual nível de aprofundamento você quer neste plano?

**Options:**

| Level | When to choose | Effect on the plan |
|-------|----------------|--------------------|
| **Overview** | Broad map of the subject; conceptual familiarity is enough | Prefer fewer, shorter lessons; keep objectives conceptual; exclude edge cases, advanced trade-offs, and optional deep dives; favor breadth over mastery. Teaching delivery: the professor uses the short lesson variant (omits or shrinks Edge Cases, Common Mistakes, and Best Practices) |
| **Core** (default) | Working competence; apply concepts in typical situations | Current default: one focused session per lesson (30–60 min); enough depth to use the skill, without exhaustive nuance. Teaching delivery: full lesson structure, with Edge Cases, Common Mistakes, and Best Practices kept short |
| **Deep** | Strong mastery; interviews, specialization, or production judgment | Split dense lessons; add lessons for edge cases, trade-offs, and failure modes; may drop lower-importance topics to keep total lessons manageable. Teaching delivery: full lesson structure at full weight |

**After the student chooses:**

1. Adjust the approved lesson list to match the chosen depth (merge for Overview, split/add for Deep, leave mostly as-is for Core).
2. Update scope boundaries to state what depth includes and excludes.
3. Show the adjusted structure briefly and confirm it still looks right.

Wait for confirmation before Step 6.

---

## Step 6 — Final Approval

Show a summary:
- **Subject:** [what they're studying]
- **Student Level:** [beginner/basic/intermediate/advanced]
- **Content Depth:** [overview/core/deep]
- **Final Goal:** [why they're learning this]
- **Topics:** [list all approved topics]
- **Total Lessons:** [count]

Ask: **"Do you approve this learning plan?"**

Do not generate documentation before explicit approval.

---

## Step 7 — Generate Planning Documents

After approval, generate **two separate documents** in the course directory under `cursos/<course-name>/`.

- The course folder must use the course name in lowercase, for example `cursos/unity/`.
- The artifact filenames must be uppercase, for example `STUDY_PLAN.md` and `STUDY_PROGRESS.md`.

(No additional folders required beyond the course folder and the two artifacts `STUDY_PLAN.md` and `STUDY_PROGRESS.md`.)

### Document Generation Rule

- When generating `STUDY_PLAN.md` and `STUDY_PROGRESS.md`, produce complete, fully populated documents (a full example). Do NOT produce incremental templates, partial checklists, or per-lesson stub files; the planner must create the course plan and a complete progress example in one operation. `STUDY_PLAN.md` remains immutable; `STUDY_PROGRESS.md` is mutable after creation.

Example output path:
- `cursos/unity/STUDY_PLAN.md`
- `cursos/unity/STUDY_PROGRESS.md`

If the course name is not explicit, derive it from the approved subject or ask the user for the exact directory name.

### 1. STUDY_PLAN.md (Immutable)

The curriculum and learning structure.

- Subject and student information
- Content depth level (Overview / Core / Deep) — also a teaching-delivery signal for the professor
- Complete topic and lesson structure
- Topic short explanations written as module orientation for teaching (map, not a lesson)
- Learning path overview
- Student preferences
- Scope boundaries

**Template:** `references/study-plan-template.md`

This document is the **single source of truth** for the curriculum. It does not change.

### 2. STUDY_PROGRESS.md (Mutable)

Tracking and progress management.

- Current lesson and topic
- Completed lessons with dates
- **All lessons listed with empty checkboxes `[ ]`** (one checkbox per lesson, not marked as completed initially)
- Progress percentage
- Timeline history
- Student notes (understanding, challenges)
- Next lesson recommendations

**Template:** `references/study-progress-template.md`

This document is updated continuously by teaching agents. Only the Progress section changes. The checkbox structure remains consistent and all lessons are visible from the start.

---

**Reference:** See `references/study-plan-example.md` and `references/study-progress-example.md` for complete examples.

---

## Rules

- Never infer the study subject
- Never infer missing topics or lessons
- Never infer content depth — always ask in Step 5 before final approval
- Never teach or provide explanations of the subject matter
- Never skip validation steps
- Always refine through conversation
- Only generate planning document after explicit approval
- Generate two documents: study_plan.md (immutable) and study_progress.md (mutable)
- **PROGRESS TEMPLATE RULE:** Generate `STUDY_PROGRESS.md` as a **complete, fully populated document** with all topics and lessons listed with **empty checkboxes `[ ]`** for every lesson. Do NOT generate partial templates or stubs. Every lesson from the approved curriculum must appear with an unchecked checkbox, ready for the teaching agent to mark as completed. This enables tracking and prevents lost lessons during progress updates.
- See `references/DOCUMENT_STRUCTURE.md` for detailed document responsibilities

---

## Generated Documents

**study_plan.md** (Immutable after approval)
- Curriculum structure
- Content depth level (also a teaching-delivery signal)
- All topics and lessons
- Topic explanations as module orientation
- Student preferences and scope

**study_progress.md** (Mutable, updated by teaching agents)
- Current lesson and topic
- Progress tracking
- Student notes and timeline
