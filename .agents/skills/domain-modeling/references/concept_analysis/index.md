# Concept Analysis — Knowledge Base Index

Consult this file first during Concept Analysis gaps. For the full **Concept Analysis and OOA** process, follow [workflow.md](./workflow.md) (also loads `../ooa/`). Load only the topic files needed for the current analysis gap. User-provided context always wins over these references.

## Process helpers (this folder)

| File | Use when |
|---|---|
| [workflow.md](./workflow.md) | Running the Concept Analysis and OOA lifecycle |
| [chat_presentation.md](./chat_presentation.md) | Presenting the brief anatomy analysis in chat |
| [artifact_output.md](./artifact_output.md) | Writing the single CRC artifact file |

## Topics

| Topic | Path | Use when |
|---|---|---|
| Anatomy of a Concept | `anatomia_de_um_conceito/` | Decomposing a concept into name, responsibilities, behaviors, state, constraints |
| Core vs Peripheral Concepts | `conceitos_core_e_perifericos/` | Classifying concepts and prioritizing analysis depth; ordering Core before Peripheral |
| Discovering Responsibilities | `descobrindo_responsabilidades/` | Writing the purpose and responsibility lines of a CRC card |
| Discovering Behaviors | `descobrindo_comportamentos/` | Finding domain verbs (actions) that belong to a concept |
| Discovering States | `descobrindo_estados/` | Identifying what the concept holds and how situation changes |
| Discovering Invariants | `descobrindo_invariantes/` | Finding rules that must never be violated |
| Discovering Relationships | `descobrindo_relacionamentos/` | Finding collaborators and associations between concepts |
| When to Split a Concept | `quando_dividir_um_conceito/` | Suspecting overcrowded, mixed, or uncohesive concepts |
| When to Merge Concepts | `quando_unir_conceitos/` | Suspecting duplication or artificial fragmentation |
| Analysis Heuristics | `heuristicas_de_analise/` | Applying quick checks across an analysis pass |

## How to read a topic

Each topic folder may contain:

| File | Content |
|---|---|
| `index.md` | Definitions and main theory (start here inside the topic) |
| `examples.md` | Illustrative examples |
| `edge_cases.md` | Edge cases |
| `common_errors.md` | Common mistakes |
| `best_practices.md` | Practices that improve analysis quality |
| Other named files | Extra material (e.g. `comparison.md`) when present |

Prefer `index.md` of a topic first; open extras only if still blocked.

## Suggested loading by report task

| Report task | Typical topics |
|---|---|
| Classify Core vs Peripheral | `conceitos_core_e_perifericos` |
| Write Responsibilities | `descobrindo_responsabilidades`, optionally `anatomia_de_um_conceito` |
| Find Collaborators | `descobrindo_relacionamentos`, optionally `descobrindo_comportamentos` |
| Unsure if one concept or two | `quando_dividir_um_conceito`, `quando_unir_conceitos` |
| Full pass / consistency check | `heuristicas_de_analise` |

## Source

Extracted from course `cursos/modelagem-de-dominio-ddd`, Module 3 — Concept Analysis. Exercises and lesson instructions removed.
