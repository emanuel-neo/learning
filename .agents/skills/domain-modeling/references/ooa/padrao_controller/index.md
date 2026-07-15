# Controller (GRASP)

Heuristic for the entry point when a **system event** occurs (click, request, external trigger):

> **Assign handling of a system event to a class that represents the system, a use-case scenario, or a session — not to an individual domain object.**

The Controller **receives** the event and **delegates** real work to objects that have the information and behavior (Information Expert, Creator, etc.).

## Three forms

| Type | Represents | Example |
|---|---|---|
| **System Controller** | Whole system or subsystem | `SistemaDeBiblioteca` |
| **Use-case Controller** | Specific flow | `RegistrarEmprestimo`, `ProcessarPagamento` |
| **Session Controller** | User interaction state | `SessaoDeCompra`, `SessaoDeAtendimento` |

In domain modeling, **use-case Controllers** are most common — one class/module per relevant flow.

## What Controller does / does not do

**Does (coordination):**

- Receive external request
- Locate/load domain objects (repository, factory, …)
- Invoke behaviors on the right objects
- Orchestrate sequence: preconditions → execute → persist → return
- Handle flow failures (not found, invalid operation)

**Does not:**

- Calculate totals, apply discounts, check eligibility — **domain**
- Know DB/HTTP/email details — **infrastructure**
- Accumulate business rules "because it is easier here"

Mental model: Controller = **conductor**; domain = **musicians**; UI/API = **audience**.

## GRASP Controller ≠ MVC Controller

| GRASP Controller | Web MVC Controller |
|---|---|
| Orchestrates use case | Receives HTTP, renders views |
| Application layer | Presentation layer |
| No business rules | Often accumulates rules by convenience |
| Named after use case | Named after resource/route |

Conceptual equivalents: Application Service or Use-Case Handler.

## Relation to other patterns

- **Information Expert** — Controller asks experts; does not own calculations
- **Creator** — does not create domain objects if another is the natural Creator
- **Low Coupling** — UI knows only the Controller, not the whole domain graph
- **High Cohesion** — one Controller per flow, not a mega-system facade
