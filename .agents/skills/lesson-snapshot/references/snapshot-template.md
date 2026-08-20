# Snapshot Template Reference

This file documents the expected structure and format of generated lesson snapshots.

## Snapshot File Anatomy

Each snapshot follows this structure:

```markdown
---
module_number: 2
lesson_in_module: 7
lesson_number: 2-7
lesson_name: Refining Concepts
captured_date: 2026-07-05
course: modelagem-de-dominio-ddd
---

# Lesson Content Starts Here

All extracted lesson material appears below the frontmatter, preserving:
- Original heading hierarchy
- Code blocks with language tags
- Mermaid diagrams
- Tables and lists
- Formatting and emphasis

```

## File Naming Convention

```
lessons/{module}-{lesson}-{Lesson_Name}.md
```

| Segment | Source | Example |
|---------|--------|---------|
| `{module}` | Module index in STUDY_PLAN.md | `2` |
| `{lesson}` | Lesson index within the module | `7` |
| `{Lesson_Name}` | Lesson title; spaces → underscores | `Refining_Concepts` |

**Examples:**
- `lessons/1-1-Domain_Fundamentals.md` — Module 1, Lesson 1
- `lessons/2-3-Asking_the_Right_Questions.md` — Module 2, Lesson 3
- `lessons/2-7-Refining_Concepts.md` — Module 2, Lesson 7

**Do NOT use:**
- Global sequential numbering: `13-Refining_Concepts.md` ❌
- Underscore after lesson number: `2-3_Asking_the_Right_Questions.md` ❌
- Module-only prefix: `2-Agregados_e_Entidades.md` ❌

Note: Replace spaces with underscores inside the lesson name. Use hyphens between module, lesson, and name segments.

## Frontmatter Fields

| Field | Format | Example |
|-------|--------|---------|
| module_number | integer | `2` |
| lesson_in_module | integer | `7` |
| lesson_number | string | `"2-7"` |
| lesson_name | string | `"Refining Concepts"` |
| captured_date | YYYY-MM-DD | `"2026-07-05"` |
| course | kebab-case | `"modelagem-de-dominio-ddd"` |

## Resolving Module and Lesson Numbers

Always read `STUDY_PLAN.md` for the course:

1. Find the module heading (e.g., `### Module 2 — Knowledge Crunching`)
2. Count the module index (Module 1 = 1, Module 2 = 2, etc.)
3. Find the lesson by name within that module
4. Count the lesson position within the module (first lesson = 1, second = 2, etc.)
5. Combine as `{module}-{lesson}` for the file name and `lesson_number` field

## Content Preservation Rules

### Headings
Keep all markdown heading levels (# ## ### etc.) as they were presented.

```markdown
# Main Title
## Section
### Subsection
```

### Code Blocks
Preserve language identifiers:

```markdown
```python
def example():
    pass
```
```

### Diagrams
Keep mermaid diagrams exactly as presented:

```markdown
```mermaid
graph TD
    A --> B
```
```

### Tables
Preserve markdown table formatting:

```markdown
| Header 1 | Header 2 |
|----------|----------|
| Cell 1   | Cell 2   |
```

### Lists
Maintain indentation and list markers:

```markdown
1. First item
2. Second item
   - Nested bullet
   - Another nested
3. Third item
```

## Example: Complete Snapshot

```markdown
---
module_number: 2
lesson_in_module: 7
lesson_number: 2-7
lesson_name: Refining Concepts
captured_date: 2026-07-05
course: modelagem-de-dominio-ddd
---

# Aula 2-7 — Refining Concepts
**Módulo 2 — Knowledge Crunching**

## What is concept refinement?

Concept refinement transforms provisional definitions into clear, testable concepts...

## Summary

Refinement is iterative: refine, test, adjust, repeat.
```

## Quality Metrics

Each snapshot should ideally contain:

- **Headings:** 5-15 (reasonable section structure)
- **Code blocks:** 0+ (as needed for examples)
- **Diagrams:** 0+ (as needed for visualization, including the lesson mental model when present)
- **Total words:** 500+ (substantive lesson content)
- **Lists:** 2+ (structured information)

When the delivered lesson included them, also preserve:

- **Ponto mais difícil**
- **Termos-chave**
- **Modelo mental** (only if it was shown)
- Active-recall questions (and answers if they were shown)
- The exercise (and its answer if it was shown)
- Review notes if they were shown
