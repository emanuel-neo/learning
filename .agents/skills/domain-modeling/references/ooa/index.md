# OOA / GRASP — Knowledge Base Index

Consult this file first. Load only the topic files needed for the current analysis gap. User-provided context always wins over these references.

## Topics

| Topic | Path | Use when |
|---|---|---|
| Principles of OOA | `principios_de_ooa/` | Mapping refined concepts to classes, attributes, methods, and collaborations |
| CRC Cards | `cartoes_crc/` | Exploring Class–Responsibility–Collaborator cards; generating CRC artifacts |
| Responsibility-Driven Design | `design_orientado_a_responsabilidades/` | Designing around knowing/doing responsibilities and scenario role-play |
| Information Expert | `especialista_da_informacao/` | Deciding which object should own a responsibility (who has the info) |
| Low Coupling | `baixo_acoplamento/` | Spotting and reducing expensive dependencies between collaborators |
| High Cohesion | `alta_coesao/` | Checking whether responsibilities belong together under one purpose |
| Creator | `padrao_creator/` | Deciding who should create instances of whom |
| Controller | `padrao_controller/` | Assigning who receives a system event and orchestrates a use case |
| Polymorphism | `polimorfismo/` | Replacing type/state conditionals with polymorphic variations |
| Pure Fabrication | `fabricacao_pura/` | Introducing artificial classes when no domain concept should own a duty |
| Indirection | `indirecao/` | Inserting intermediaries/contracts so collaborators do not depend directly |
| Protected Variations | `variacoes_protegidas/` | Isolating predicted change points behind stable interfaces |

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

Also at this level:

| File | Content |
|---|---|
| `crc_card_template.md` | Clean CRC card ASCII template for generated artifacts |

## Suggested loading by analysis task

| Analysis task | Typical topics |
|---|---|
| Map concepts → OO structure | `principios_de_ooa`, optionally `cartoes_crc` |
| Write / refine CRC cards | `cartoes_crc`, `crc_card_template.md`, optionally `design_orientado_a_responsabilidades` |
| Assign a responsibility | `especialista_da_informacao`, optionally `alta_coesao`, `baixo_acoplamento` |
| Decide who creates an object | `padrao_creator`, optionally `especialista_da_informacao` |
| Design use-case entry / orchestration | `padrao_controller`, optionally `indirecao` |
| Reduce coupling or protect boundaries | `baixo_acoplamento`, `indirecao`, `variacoes_protegidas` |
| Replace growing conditionals | `polimorfismo`, optionally `variacoes_protegidas` |
| Place technical duties (persist, notify, map) | `fabricacao_pura`, optionally `indirecao` |
| Full GRASP consistency pass | Start from `principios_de_ooa`, then relevant patterns above |

## Source

Extracted from course `cursos/modelagem-de-dominio-ddd`, Module 4 — Object-Oriented Analysis (OOA) and GRASP. Exercises and lesson instructions removed.
