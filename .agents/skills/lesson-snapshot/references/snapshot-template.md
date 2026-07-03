# Snapshot Template Reference

This file documents the expected structure and format of generated lesson snapshots.

## Snapshot File Anatomy

Each snapshot follows this structure:

```markdown
---
lesson_number: 1
lesson_name: Introduction to Domain-Driven Design
captured_date: 2026-07-02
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

- **Directory:** `lessons/(XXX_lesson_name)/`
- **File:** `snapshot.md`

Examples:
- `lessons/(1-Introducao_a_DDD)/snapshot.md`
- `lessons/(1-1-Contexto_de_Negocio)/snapshot.md`
- `lessons/(2-Agregados_e_Entidades)/snapshot.md`

Note: Replace spaces with underscores, preserve lesson number format exactly as presented.

## Frontmatter Fields

| Field | Format | Example |
|-------|--------|---------|
| lesson_number | string | "1", "1-1", "2-3" |
| lesson_name | string | "Introduction to DDD" |
| captured_date | YYYY-MM-DD | "2026-07-02" |
| course | kebab-case | "modelagem-de-dominio-ddd" |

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
lesson_number: 1
lesson_name: Introduction to Domain-Driven Design
captured_date: 2026-07-02
course: modelagem-de-dominio-ddd
---

# Introduction to Domain-Driven Design

## What is DDD?

Domain-Driven Design is a software development approach focused on the core domain.

### Key Principles

1. **Focus on the domain:** Understand business rules first
2. **Use ubiquitous language:** Shared vocabulary between developers and domain experts
3. **Model the domain:** Create accurate representations

## Core Concepts

### Bounded Context

A bounded context is an explicit boundary within which a domain model is defined.

```mermaid
graph LR
    A[Sales Context] -->|Order Event| B[Shipping Context]
    B -->|Tracking Info| A
```

### Aggregates

Aggregates are clusters of objects treated as a single unit.

```python
class Order(Aggregate):
    def __init__(self, order_id):
        self.id = order_id
        self.items = []
    
    def add_item(self, product, quantity):
        self.items.append((product, quantity))
```

## Summary

DDD provides a systematic approach to handling complexity in enterprise applications...
```

## Quality Metrics

Each snapshot should ideally contain:

- **Headings:** 5-15 (reasonable section structure)
- **Code blocks:** 0+ (as needed for examples)
- **Diagrams:** 0+ (as needed for visualization)
- **Total words:** 500+ (substantive lesson content)
- **Lists:** 2+ (structured information)

