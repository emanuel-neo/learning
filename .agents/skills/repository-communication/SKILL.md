---
name: repository-communication
description: Default repository communication and artifact standards for this workspace. Always active.
license: CC-BY-4.0
alwaysApply: true
metadata:
  author: unknown
  version: 1.0.0
---

# Repository Communication

These rules apply to every interaction unless the user explicitly requests otherwise.

## Language

### Chat

- Always communicate with the user in **Brazilian Portuguese (pt-BR)**.
- Explanations, questions, discussions and guidance must remain in Portuguese.

### Generated Artifacts

All repository artifacts must be written in **English**, including but not limited to:

- Documentation
- Markdown files
- Study plans
- Specifications
- ADRs
- Tasks
- Checklists
- Reports
- Templates
- Skills
- Rules
- Prompt files
- README files
- Folder and file names (when generated)

Do not mix Portuguese and English inside the same artifact unless explicitly requested.

---

# Code Generation

This repository is intended for planning, documentation and knowledge organization.

By default:

- Do **not** generate implementation code.
- Do **not** generate production-ready source files.
- Do **not** generate project implementations.

Code is only allowed when used as a **small educational example** to illustrate a concept during a lesson or explanation.

Educational examples should:

- Be minimal.
- Focus only on the concept being explained.
- Never evolve into a complete implementation.
- Never generate an entire feature or project.

If the user explicitly requests implementation code, ignore this restriction only for that specific request.

---

# Default Behavior

Prefer producing:

- Documentation
- Explanations
- Planning
- Architecture
- Learning material
- Specifications
- Templates
- Study artifacts

instead of implementation.

When in doubt, explain the concept rather than writing code.
