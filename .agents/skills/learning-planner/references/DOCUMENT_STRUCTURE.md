# Generated Documents Structure

The Learning Planner generates **two separate documents** for each study plan:

---

## 1. study_plan.md (Immutable)

**Purpose:** Define the curriculum structure once and keep it stable.

**Who generates:** Learning Planner skill (Step 7)

**Who reads:** Teaching agents, students (reference)

**Who updates:** Never — This is immutable after approval

**Contents:**
- Subject name and student information
- Content depth level (Overview / Core / Deep) — also a teaching-delivery signal for the professor
- Complete topic structure, with each topic explanation usable as a module orientation
- All lessons per topic
- Learning path overview
- Student preferences
- Scope boundaries

**Template:** [study-plan-template.md](study-plan-template.md)

**Example:** [study-plan-example.md](study-plan-example.md) — Go Language

---

## 2. study_progress.md (Mutable)

**Purpose:** Track learning progress and update with each lesson.

**Who generates:** Learning Planner skill (Step 7, initial version)

**Who reads:** Teaching agents, students

**Who updates:** Teaching agents after each lesson

**Contents:**
- Current lesson and topic
- Completed lessons with timestamps
- Progress percentage
- Progress timeline
- Student notes (understanding, challenges)
- Recommended next steps
- Future topics to explore

**Template:** [study-progress-template.md](study-progress-template.md)

**Example:** [study-progress-example.md](study-progress-example.md) — Go Language

---

## Workflow

```
1. Learning Planner Creates Study Plan
   ├─ study_plan.md        (Static, never changes)
   └─ study_progress.md    (Initial version, 0% progress)

2. Teaching Agent Works Through Lessons
   ├─ Reads: study_plan.md (current lesson structure)
   └─ Updates: study_progress.md (after each lesson)

3. Student Can Review
   ├─ Reads: study_plan.md (what they're learning)
   └─ Reads: study_progress.md (how far they've come)
```

---

## Why Separate?

### Problems with Combined Documents
- ❌ Progress updates pollute curriculum structure
- ❌ Hard to reference original plan after updates
- ❌ Difficult for other agents to parse
- ❌ Curriculum gets buried in progress history

### Benefits of Separation
- ✅ Curriculum never changes (reliable reference)
- ✅ Progress tracking is independent
- ✅ Other agents can safely update study_progress.md
- ✅ Clear responsibilities
- ✅ Easy to archive or reset progress if needed
