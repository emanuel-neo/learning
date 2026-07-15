# Protected Variations (GRASP)

Strategic heuristic for **designing for change**:

> **Identify points of predicted instability and wrap them in a stable interface so variations do not ripple through the rest of the system.**

Keyword: **protect** — the rest of the model is shielded from change at unstable points.

## Variation point vs stability point

| Concept | Meaning | Example |
|---|---|---|
| **Variation point** | Where change is expected | Notification channel, payment gateway, freight calculator |
| **Stability point** | Must not change when variation changes | Confirm-reservation business rule, order invariants |
| **Stable interface** | Contract separating the two | `NotificadorReserva`, `ProcessadorPagamento`, `CalculadorFrete` |

Goal is not to make *everything* flexible — isolate instability where it really exists.

## Connection to other Module 4 patterns

```
Protected Variations (strategy)
    ├── Indirection (mechanism: intermediary)
    ├── Polymorphism (mechanism: type variation)
    ├── Low Coupling (result)
    ├── High Cohesion (result per implementation)
    └── Pure Fabrication (tool for technical variations)
```

Protected Variations is the **highest-level** Module 4 heuristic; others are mechanisms to apply it.

## Four-step process

1. **Identify** what will likely change (ask experts; watch integrations, regional rules, regulations).
2. **Define** a stable contract for *what* must be done, not *how*.
3. **Encapsulate** each concrete variation behind the contract (implementations, adapters).
4. **Depend on the contract** — never on concrete implementations — for the rest of the system.

## What belongs in a stable interface

- Domain intention or needed capability (*notify confirmation*, *process payment*)
- **Minimal** — only what consumer needs
- **No leak** of DB types, HTTP protocols, libraries
- Remains stable when implementations are added or swapped
