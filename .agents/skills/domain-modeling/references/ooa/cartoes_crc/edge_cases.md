# CRC Cards — Edge Cases

## Concepts that do not deserve their own card

- **Value Objects** (`CPF`, `Dinheiro`, `Endereco`) — rarely get cards; appear as implied collaborators or internal knowing of another class.
- **State enums** (`StatusConsulta`) — internal knowledge of the owning class.
- **Cross-cutting business ops** — may indicate a Domain Service (separate card, little/no state).

## Same responsibility on two cards

Warning signal, not always an error:

- Misplaced duty → move to one card
- Legitimate collaboration → one card **delegates** (e.g. `Veterinario` starts, `Consulta` changes status)

If two cards "speak at once" in role-play, redistribute.

## Too many vs too few cards

- **Too many:** one card per interview noun → anemic scatter
- **Too few:** everything in `Sistema` / `Manager` / `Service` → lost domain granularity

Calibrate with Module 3 heuristics (core vs peripheral, split/merge).

## Circular collaborators

```
Pedido ↔ Cliente ↔ Pedido …
```

Cycles can exist, but heavy bidirectional collaboration often means misplaced responsibilities. Ask: *who initiates the action in the domain?*
