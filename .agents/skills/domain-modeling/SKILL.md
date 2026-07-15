---
name: domain-modeling
description: Orchestrates domain analysis and modeling processes with selectable analysis types (Concept Analysis and OOA, Domain Objects). Use when analyzing domain concepts, running OOA, modeling domain objects, refining a domain model through structured analysis, generating CRC cards from validated analysis, or when the user asks for domain modeling without a specific subprocess. Do NOT use for teaching DDD courses (professor), creating study plans (learning-planner), or updating study progress (progress-tracker).
alwaysApply: false
license: CC-BY-4.0
metadata:
  author: unknown
  version: 0.2.0
---

# Domain Modeling

Orchestrating skill for domain analysis and modeling. It does not teach courses. It routes work into a subprocess, each with its own lifecycle, and consults reference documents as the analysis content base.

## Communication and language

Follow repository-communication: chat in Brazilian Portuguese (pt-BR); skill artifacts and reference files remain in English unless a subprocess explicitly says otherwise. Ubiquitous-language **names** (classes, concepts) keep the domain's terms.

## Architecture

```
domain-modeling/
├── SKILL.md
└── references/
    ├── concept_analysis/     # Concept Analysis knowledge + workflow for type 1
    ├── ooa/                  # OOA / GRASP knowledge (used by type 1)
    └── domain_objects/       # Domain Objects (knowledge + workflow) — type 2
```

| File | Role |
|---|---|
| `references/<type>/workflow.md` | Process lifecycle (authoritative for that type) |
| `references/<type>/index.md` | Knowledge base index — what to load and when |
| Topic folders under a base | Deep reference loaded on demand |

Do not invent missing process steps. If a workflow is marked incomplete, stop at scaffolding and tell the user that subprocess details are still TBD.

## Entry: select analysis type

### When no analysis type is clear from chat context

Present exactly these options and wait:

1. **Concept Analysis and OOA** — concept anatomy analysis, OOA/GRASP responsibility assignment, chat validation, then CRC artifact
2. **Domain Objects** — modeling and refining domain objects

Do not start either process until the user selects one.

### When chat context already implies a type

| Signal in chat | Route to |
|---|---|
| Concept analysis, OOA, GRASP, CRC, responsibilities, invariants, core vs peripheral | Concept Analysis and OOA |
| Domain objects, entities, value objects, aggregates (tactical object modeling focus) | Domain Objects |

If ambiguous, ask with the same two options.

## Process handoff

After selection (or inference):

1. Read **only** that type's `workflow.md`.
2. Follow that workflow's lifecycle until the process ends or the user switches type.
3. Load indexes and topic files **only when the active workflow instructs** (or when a specific gap requires them). Never preload the full knowledge tree.
4. User-provided domain context always wins over reference material.

### Route map

| Selection | Workflow | Knowledge |
|---|---|---|
| Concept Analysis and OOA | `references/concept_analysis/workflow.md` | `references/concept_analysis/` **and** `references/ooa/` (both indexes; see that workflow) |
| Domain Objects | `references/domain_objects/workflow.md` | `references/domain_objects/index.md` |

## Switching or ending

- If the user asks to switch analysis type mid-session, confirm, then load the other `workflow.md` from its entry step.
- Do not merge two process lifecycles in one pass.
- When a subprocess completes, summarize outcomes briefly and ask whether to continue with another analysis type or stop.

## Out of scope

- Teaching lessons from a study plan
- Creating or approving curriculum
- Writing production implementation code (educational snippets only if a subprocess later allows them)
- Acting as a general DDD encyclopedia outside an active analysis process

## Status

Version `0.2.0`:

- Orchestration and type selection: **defined**
- Concept Analysis and OOA workflow + chat presentation + CRC artifact output: **defined**
- Concept Analysis knowledge: **present**
- OOA / GRASP knowledge: **present**
- Domain Objects knowledge and process: **stubs**
