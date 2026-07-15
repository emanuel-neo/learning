# CRC Card Template

Use this format for generated CRC artifacts. One card per candidate class. No attributes, return types, or implementation details.

## Blank template

```
┌─────────────────────────────┐
│         ClassName           │  ← Class
├─────────────────────────────┤
│ Responsibilities:           │
│  • …                        │
│  • …                        │
├─────────────────────────────┤
│ Collaborators:              │
│  • …                        │
│  • …                        │
└─────────────────────────────┘
```

## Field guide

| Element | Meaning | Guiding question |
|---|---|---|
| **Class** | Candidate class name (ubiquitous language) | *Which domain object are we modeling?* |
| **Responsibilities** | What the class **knows** and **does** | *Why does it exist? What does it guarantee?* |
| **Collaborators** | Other classes it **interacts with** to fulfill responsibilities | *Whom does it need for each responsibility?* |

## Responsibility rules

- Express in domain language (verbs experts use).
- One idea per line (atomic).
- Two kinds: **knowing** (*know whether overdue*) and **doing** (*register lease*, *calculate subtotal*).
- Avoid vague lines such as *manage order* — split into distinct duties.
- Mark uncertain duties with `?` until validated.

## Collaborator rules

- List a collaborator **only** if required by a listed responsibility.
- Do not list every related ER entity — only active participants in collaboration.
- If none are needed for the listed duties, write `(none)`.

## Text-only alternate (same content)

When ASCII boxes are inconvenient, use:

```
Class: ClassName
Responsibilities:
  • …
  • …
Collaborators:
  • …
  • …
```

## Worked shape (veterinary clinic)

```
┌─────────────────────────────┐
│         Consulta            │
├─────────────────────────────┤
│ Responsibilities:           │
│  • control lifecycle        │
│  • validate if can finish   │
│  • link diagnosis           │
├─────────────────────────────┤
│ Collaborators:              │
│  • Pet                      │
│  • Tutor                    │
│  • Veterinario              │
│  • Diagnostico              │
└─────────────────────────────┘
```

## Role-play checklist (after cards exist)

1. Pick a concrete business scenario.
2. Narrate step by step; each step must land on a card.
3. If nobody owns an action, or two cards claim it, redistribute.
4. Update cards after each scenario.
