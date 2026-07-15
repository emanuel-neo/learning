# Protected Variations vs Indirection vs Polymorphism

| Heuristic | Primary question | Level |
|---|---|---|
| **Protected Variations** | Where is change predicted, and how do we shield the rest? | Strategy |
| **Indirection** | How do collaborators connect without direct dependency? | Mechanism |
| **Polymorphism** | How do we vary behavior by type under one contract? | Mechanism |
| **Low Coupling** | How do we reduce costly dependencies? | Goal / result |
| **Pure Fabrication** | Who owns a technical duty with no domain concept? | Tool for technical points |

**Typical stack:** identify variation (PV) → stable contract (PV + Indirection) → polymorphic or fabricated implementations → Low Coupling as outcome.
