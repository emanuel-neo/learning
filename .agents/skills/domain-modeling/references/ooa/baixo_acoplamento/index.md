# Low Coupling (GRASP)

**Coupling** is the degree of dependency between parts (classes, modules, components). The more one part must "know too much" about another to work, the higher the coupling.

| Level | Meaning |
|---|---|
| **Low coupling** | Change one part with little impact on others |
| **High coupling** | Changes propagate; detailed knowledge of many parts; higher regression risk |

Central heuristic: **every dependency has a cost**. Goal is not zero dependencies — it is **stable, small, well-defined** dependencies.

## Common sources of high coupling

- **Internal detail knowledge** — reading fields/formats/rules of another instead of asking for an operation
- **Cascade dependencies** — A→B→C; change in C ripples to A
- **Concrete-type dependency** — calling a specific implementation instead of a role/contract
- **Scattered coordination** — many classes synchronize for one rule (no owner)
- **Leaking representations** — storage/serialization format becomes part of the contract

## Mental model

Prefer **ask for a capability** (`podeEnviar()`) over **inspect internals** of `Pedido` or `Pagamento`. Concentrate the rule; let internals change without breaking consumers.
