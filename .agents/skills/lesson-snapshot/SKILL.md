---
name: lesson-snapshot
description: Captures lesson content and saves as structured markdown snapshot. Use when saying "create snapshot", "save this lesson", "generate lesson snapshot", "snapshot da aula". Creates files in lessons/XXX_lesson_name.md. Do NOT use for general documentation or content outside of lessons.
license: CC-BY-4.0
metadata:
  author: Learning Agent Team
  version: 1.0.0
---

# Lesson Snapshot

Automatically extracts lesson content (excluding user responses) and saves as a structured markdown snapshot in the appropriate course directory.

## Instructions

### Step 1: Detect Course Context

Identify the active course by examining:
- The current workspace folder structure
- The file path context (e.g., `cursos/modelagem-de-dominio-ddd/`)
- The editor's active file location

If context is ambiguous, ask the user: "Which course are we saving this lesson to? (modelagem-de-dominio-ddd, unity, etc.)"

**Expected:** Confirmed course name (kebab-case, matching folder name)

### Step 2: Extract Lesson Metadata

From the lesson content in the chat, identify:
- **Lesson number:** Format like `1`, `2`, `3` or `1-1`, `1-2`, `1-3` (the aula itself states this)
- **Lesson name:** Human-readable title presented in the lesson
- **Complete content:** All generated text, diagrams (mermaid), code blocks, tables, examples

If metadata is not explicitly stated, ask: "What is the lesson number and name? (e.g., '1-Introducao a DDD')"

**Expected:** Lesson number and name clearly identified

### Step 3: Filter User Input

Scan the chat history for user-generated content:
- Remove user questions/requests
- Remove user responses or follow-up messages
- Remove acknowledgments or clarification requests
- KEEP: Everything the professor/lesson generated

Criterion: If it came from the agent/lesson delivery stream (not user input), it stays.

### Step 4: Structure Content

Organize extracted content maintaining original markdown structure:
- Preserve heading hierarchy (# ## ### etc.)
- Keep code blocks with language identifiers
- Maintain mermaid diagrams as-is
- Preserve tables and formatting
- Preserve lists and nested structures

**Expected:** Well-formed markdown document

### Step 5: Create Lesson File

Build the path: `cursos/[course_name]/lessons/XXX_lesson_name.md`

Create:
1. File: `cursos/[course_name]/lessons/XXX_lesson_name.md`

Add frontmatter to the lesson file:
```markdown
---
lesson_number: XXX
lesson_name: Lesson Name Here
captured_date: YYYY-MM-DD
course: course_name
---
```

Followed by the extracted content.

**Expected:** File created at correct path with metadata header

### Step 6: Confirm & Report

Display a summary:
```
✓ Snapshot created successfully!
- Location: cursos/modelagem-de-dominio-ddd/lessons/1-Introducao_a_DDD.md
- Lesson: 1 - Introducao a DDD
- Content size: XXX words
- Elements: X headings, Y code blocks, Z diagrams
```

## Examples

### Example 1: Creating a DDD Introduction Snapshot

**User says:** "Cria um snapshot dessa aula aqui"

**Detected context:**
- Course: modelagem-de-dominio-ddd
- Lesson: 1 - Introducao a DDD
- Content: ~2000 words with 3 diagrams, 5 code examples

**Actions:**
1. Extract all lesson content (filter out user clarifications)
2. Create: `cursos/modelagem-de-dominio-ddd/lessons/1-Introducao_a_DDD.md`
3. Add frontmatter with date and metadata
4. Insert formatted content

**Result:** Snapshot saved with confirmation message and file path

### Example 2: Lesson With Multiple Sections

**Input:** Lesson 2-1 with: introduction, diagrams, multiple code examples, summary

**Output:** Single lesson markdown file preserving all structure, ready to reference later

## Troubleshooting

### Error: Cannot determine course

**Cause:** No clear file context or unfamiliar directory structure

**Solution:** Ask user directly: "Which course is this lesson for?" Accept course name and confirm before proceeding.

### Error: Lesson metadata not found

**Cause:** Lesson didn't explicitly state its number/name in the content

**Solution:** Ask: "What is the lesson number and name for this snapshot?" User provides it, proceed with Step 5.

### Error: Unable to distinguish user input from lesson content

**Cause:** Chat has heavy back-and-forth interaction

**Solution:** Use heuristics: if message is from professor/skill (formatting, educational tone) vs. user (questions, requests). When in doubt, ask: "Should I include this exchange in the snapshot?"

## Important Notes

- Snapshots are READ-ONLY references — they preserve lesson as-taught
- File paths use underscores instead of spaces: `1-Introducao_a_DDD`
- The lesson number format (XXX) matches what was presented in the lesson
- Always preserve original formatting and structure — minimal changes
- Each lesson gets its own directory and snapshot file (supports multiple versions if needed)
- By default, lesson snapshots and related artifacts should be written in Portuguese (pt-BR) when the course context is Portuguese, unless the user explicitly requests another language

