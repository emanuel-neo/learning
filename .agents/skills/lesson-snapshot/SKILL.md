---
name: lesson-snapshot
description: Captures lesson content and saves as structured markdown snapshot. Use when saying "create snapshot", "save this lesson", "generate lesson snapshot", "snapshot da aula". Creates files in lessons/M-L-Lesson_Name.md (module-lesson-name). Do NOT use for general documentation or content outside of lessons.
license: CC-BY-4.0
metadata:
  author: Learning Agent Team
  version: 1.1.0
---

# Lesson Snapshot

Automatically extracts lesson content (excluding user responses) and saves as a structured markdown snapshot in the appropriate course directory.

## Communication and language

This skill must follow the guidance from the repository-communication skill. All content presented in chat must be written in Brazilian Portuguese (pt-BR), including confirmations, summaries, questions, and error messages. Avoid presenting English titles or headings in chat responses when the content is meant for the user. When creating repository artifacts, follow the repository convention for artifact language while keeping the conversational experience in Portuguese.

## Instructions

### Step 1: Detect Course Context

Identify the active course by examining:
- The current workspace folder structure
- The file path context (e.g., `cursos/modelagem-de-dominio-ddd/`)
- The editor's active file location

If context is ambiguous, ask the user: "Which course are we saving this lesson to? (modelagem-de-dominio-ddd, unity, etc.)"

**Expected:** Confirmed course name (kebab-case, matching folder name)

### Step 2: Resolve Module and Lesson Numbers

**Never use global sequential numbering** (e.g., `13-Refining_Concepts.md`). Always derive position from the study plan.

Read `cursos/[course_name]/STUDY_PLAN.md` and locate the lesson by name within its module.

Determine:
- **module_number** — the module index in the study plan (1, 2, 3…)
- **lesson_in_module** — the lesson index within that module (1, 2, 3…)
- **lesson_number** — combined identifier: `{module_number}-{lesson_in_module}` (e.g., `2-7`)

If the lesson name is ambiguous or cannot be found in the study plan, ask:
"What is the module and lesson number for this snapshot? (format: module-lesson, e.g., 2-7)"

**Expected:** `module_number`, `lesson_in_module`, and `lesson_number` clearly identified from the study plan

### Step 3: Extract Lesson Metadata

From the lesson content in the chat, identify:
- **Lesson name:** Human-readable title presented in the lesson
- **Complete content:** All generated text, diagrams (mermaid), code blocks, tables, examples

**Expected:** Lesson name and full content clearly identified

### Step 4: Filter User Input

Scan the chat history for user-generated content:
- Remove user questions/requests
- Remove user responses or follow-up messages
- Remove acknowledgments or clarification requests
- KEEP: Everything the professor/lesson generated

Criterion: If it came from the agent/lesson delivery stream (not user input), it stays.

### Step 5: Structure Content

Organize extracted content maintaining original markdown structure:
- Preserve heading hierarchy (# ## ### etc.)
- Keep code blocks with language identifiers
- Maintain mermaid diagrams as-is
- Preserve tables and formatting
- Preserve lists and nested structures

**Expected:** Well-formed markdown document

### Step 6: Create Lesson File

#### File naming convention

```
cursos/[course_name]/lessons/{module}-{lesson}-{Lesson_Name}.md
```

| Segment | Meaning | Example |
|---------|---------|---------|
| `{module}` | Module number from study plan | `2` |
| `{lesson}` | Lesson number within the module | `7` |
| `{Lesson_Name}` | Lesson title in English; spaces → underscores | `Refining_Concepts` |

**Rules:**
- Use hyphens (`-`) between module, lesson, and name segments
- Use underscores (`_`) inside the lesson name for word separation
- Never use a single global counter across the entire course
- Never mix formats (e.g., `13-Name` or `2-3_Name` — always `2-3-Name`)

**Examples:**
- Module 1, Lesson 1 → `1-1-Domain_Fundamentals.md`
- Module 2, Lesson 3 → `2-3-Asking_the_Right_Questions.md`
- Module 2, Lesson 7 → `2-7-Refining_Concepts.md`

#### Frontmatter

```markdown
---
module_number: 2
lesson_in_module: 7
lesson_number: 2-7
lesson_name: Refining Concepts
captured_date: YYYY-MM-DD
course: course_name
---
```

Followed by the extracted content.

**Expected:** File created at correct path with metadata header

### Step 7: Confirm & Report

Display a summary:
```
✓ Snapshot created successfully!
- Location: cursos/modelagem-de-dominio-ddd/lessons/2-7-Refining_Concepts.md
- Lesson: 2-7 — Refining Concepts (Module 2, Lesson 7)
- Content size: XXX words
- Elements: X headings, Y code blocks, Z diagrams
```

## Examples

### Example 1: Module 1, Lesson 1

**Detected context:**
- Course: modelagem-de-dominio-ddd
- Study plan: Module 1 — Modeling Mindset, Lesson 1 — Domain Fundamentals
- module_number: 1, lesson_in_module: 1, lesson_number: 1-1

**Actions:**
1. Extract all lesson content (filter out user clarifications)
2. Create: `cursos/modelagem-de-dominio-ddd/lessons/1-1-Domain_Fundamentals.md`
3. Add frontmatter with module/lesson fields and date
4. Insert formatted content

### Example 2: Module 2, Lesson 3

**Input:** Lesson "Asking the Right Questions" from Module 2 — Knowledge Crunching

**Output:**
- File: `cursos/modelagem-de-dominio-ddd/lessons/2-3-Asking_the_Right_Questions.md`
- lesson_number: `2-3`

## Troubleshooting

### Error: Cannot determine course

**Cause:** No clear file context or unfamiliar directory structure

**Solution:** Ask user directly: "Which course is this lesson for?" Accept course name and confirm before proceeding.

### Error: Lesson not found in study plan

**Cause:** Lesson name does not match any entry in STUDY_PLAN.md

**Solution:** Ask for module and lesson numbers explicitly. Verify against the study plan before creating the file.

### Error: Wrong numbering format detected

**Cause:** Agent used global sequential number instead of module-lesson position

**Solution:** Re-read STUDY_PLAN.md, find the module and lesson index, and rename to `{module}-{lesson}-{Name}.md`.

### Error: Unable to distinguish user input from lesson content

**Cause:** Chat has heavy back-and-forth interaction

**Solution:** Use heuristics: if message is from professor/skill (formatting, educational tone) vs. user (questions, requests). When in doubt, ask: "Should I include this exchange in the snapshot?"

## Important Notes

- Snapshots are READ-ONLY references — they preserve lesson as-taught
- File naming always follows `{module}-{lesson}-{Lesson_Name}` — never global sequential numbering
- The study plan (`STUDY_PLAN.md`) is the source of truth for module and lesson position
- Always preserve original formatting and structure — minimal changes
- By default, lesson snapshots and related artifacts should be written in Portuguese (pt-BR) when the course context is Portuguese, unless the user explicitly requests another language
