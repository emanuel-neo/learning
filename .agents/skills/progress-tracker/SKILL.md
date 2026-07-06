---
name: progress-tracker
description: Updates the student's study progress. This is the only skill allowed to modify study progress documents.
alwaysApply: false
---

# Progress Tracker

## Objective

Maintain the student's learning progress.

This skill is responsible only for updating the progress of an existing study plan.

It never teaches.

It never creates study plans.

It never changes the curriculum.

## Communication and language

This skill must follow the guidance from the repository-communication skill. All user-facing responses in chat must be written in Brazilian Portuguese (pt-BR), including confirmations, summaries, questions, and progress updates. Avoid presenting English titles or headings in chat responses when the content is meant for the learner. If the source material uses English terms, translate them into Portuguese in the conversation.

When updating study progress documents, preserve the language already used by the existing artifact. For this repository, keep the content of `STUDY_PROGRESS.md` and related progress notes in Brazilian Portuguese (pt-BR) unless the user explicitly requests another language.

---

# Required Documents

Before performing any operation, locate:

- study_plan.md
- study_progress.md

Both documents are mandatory.

---

# Missing Documents

If one or both documents do not exist:

Inform that no study plan was found.

Recommend creating one using the **Learning Planner**.

Do not generate any document.

Do not infer information.

Stop.

---

# Course Selection

If the course is not explicitly identified in the conversation:

Ask:

"What course would you like to update?"

Never infer the course.

Wait.

---

# Validate Course

Locate the corresponding study documents.

If the course cannot be found:

Inform that the course does not exist.

Recommend creating it with the Learning Planner.

Stop.

---

# Source of Truth

The study plan defines:

- topics
- lessons
- lesson order

The progress document defines:

- completed lessons
- current lesson
- next lesson
- completion percentage
- history

Never modify the study plan.

Only update the progress document.

---

# Supported Operations

This skill may perform the following operations.

## Mark Lesson as Completed

When requested:

- verify that the lesson exists
- verify that it is the current lesson
- mark it as completed
- update the completion percentage
- update the lesson history
- determine the next lesson
- update the current topic if necessary
- update the "Next Lesson" section

---

## Hand-off Processing (Requests)
## Mark Lesson as In Progress

Update:

- current lesson
- current topic
- last update date

Do not mark the lesson as completed.

---

## Reopen a Lesson

If requested:

- remove the completion state
- recalculate progress
- update the next lesson accordingly

---

## Show Progress

Present a summary including:

- overall completion
- current topic
- current lesson
- completed lessons
- remaining lessons
- next lesson

Do not modify any document.

---

# Validation Rules

Before marking a lesson as completed:

Verify that:

- the lesson exists
- it belongs to the study plan
- previous lessons have already been completed

Never skip lessons.

Never reorder lessons.

Never invent lessons.

Never create new topics.

---

# Progress Calculation

Progress must be calculated using the number of completed lessons.

Formula:

Completed Lessons / Total Lessons

Express the result as a percentage.

Always recalculate after every update.

---

# History

Whenever a lesson is completed, append an entry to the history.

Example

| Date | Lesson | Status |
|------|---------|--------|
| 2026-07-02 | Variables | Completed |

Never delete history.

---

# Completion

When every lesson is completed:

Update:

- Overall Progress = 100%
- Course Status = Completed

Do not modify the study plan.

---

# Responsibilities

This skill:

- reads study plans
- reads progress
- updates progress
- recalculates completion
- maintains learning history
- determines the next lesson

This skill never:

- teaches lessons
- creates study plans
- changes topics
- changes lesson order
- adds lessons
- removes lessons
- modifies study_plan.md

---

# Integrity Rules

The study plan is immutable.

The progress document is mutable.

Every update must preserve consistency between both documents.

If an inconsistency is detected:

Do not attempt to repair it automatically.

Report the inconsistency to the user and stop.

---

# Collaboration

This skill works together with:

- **Learning Planner** — creates the study plan.
- **Professor** — teaches the next lesson.
- **Progress Tracker** — records learning progress.

The workflow is always:

Learning Planner
→ creates the course

Professor
→ teaches one lesson

Progress Tracker
→ records completion

Repeat until the course is finished.
