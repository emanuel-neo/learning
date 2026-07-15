# Creator (GRASP)

Heuristic for deciding **who creates** instances of whom.

Class **A** is a good Creator of **B** when A:

- **Contains** or aggregates B (e.g. `Pedido` contains `ItemDoPedido`)
- **Records** B (maintains a collection of B)
- **Closely uses** B (knows how B is used in the flow)
- **Has the data** needed to initialize B (avoids excessive parameter passing)

Place creation where it makes **domain sense**, supporting Low Coupling and High Cohesion.

## Heuristic, not absolute

- If Creator causes heavy coupling to construction details → Factory, Policy, or named fabrication.
- Avoid God objects and distant strangers creating unrelated things.

## Goals

- Protect **invariants at creation time**
- Expressive API: `pedido.adicionarItem(...)` beats scattered `new ItemDoPedido(...)`
- Natural Creator already needs to know the created for domain reasons
