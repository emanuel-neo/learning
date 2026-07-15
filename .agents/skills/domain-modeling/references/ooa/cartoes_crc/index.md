# CRC Cards

CRC = **Class–Responsibility–Collaborator**. Lightweight cards (or digital equivalents) for exploring OO design before locking UML or code.

For the ASCII template used in generated artifacts, see `../crc_card_template.md`.

## Elements

| Element | Meaning | Guiding question |
|---|---|---|
| **C** — Class | Candidate class name | *Which domain object are we modeling?* |
| **R** — Responsibilities | What the class **knows** and **does** | *Why does it exist? What does it guarantee?* |
| **C** — Collaborators | Classes it **interacts with** to fulfill responsibilities | *Whom does it need for each responsibility?* |

## Format (no attributes)

```
┌─────────────────────────────┐
│         Consulta            │  ← Class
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

No attributes or return types. CRC models **intention and collaboration**, not implementation.

## CRC vs class diagram

| CRC Cards | Class diagram |
|---|---|
| Responsibilities and collaborations | Attributes, methods, multiplicities |
| Exploratory draft | More formal documentation |
| Early, often collaborative | Refined later |
| *Who should do this?* | *How is the structure organized?* |

CRC **precedes** the class diagram — it does not replace it.

## Writing responsibilities

1. Domain language (expert verbs)
2. Atomic — one idea per line
3. Knowing (**information**) or doing (**behavior**)

Examples: *know if overdue*, *know owning tutor*, *register return*, *calculate subtotal*, *validate CPF*.

Avoid vague *manage order*.

## Identifying collaborators

For each responsibility: *"Do I need information or action from another class?"*

```
"calculate order total" → needs items → Collaborator: ItemPedido
"schedule appointment" → Pet, Tutor, Veterinario
```

List collaborators **only** for listed responsibilities — not every related entity.

## Creation process

```
1. List core concepts (glossary / Module 3)
2. One card per candidate class
3. Write responsibilities (knowing + doing)
4. Identify collaborators per responsibility
5. Role-play a business flow with the cards
6. Adjust misplaced duties / missing collaborators
7. Repeat until the expert accepts the flow
```

## Role-playing

Simulate a concrete scenario. Each step must land on a card. If nobody knows what to do, or two classes fight for the same action, redistribute.

```
[Narrator]: Tutor wants to schedule with Dr. Silva
[Tutor]: schedule appointment → Collaborators: Pet, Veterinario, Consulta
[Consulta]: receives pet, tutor, vet — status Agendada
```
