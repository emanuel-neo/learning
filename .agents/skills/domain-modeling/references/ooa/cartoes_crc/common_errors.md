# CRC Cards — Common Errors

## Attributes instead of responsibilities

```
❌ id: UUID, status: String, dataCriacao: Date
✅ control lifecycle, know if cancelable, calculate total
```

## Collaborators not tied to responsibilities

Listing "related" ER entities without a duty that needs them.

## `PedidoService` / `ConsultaManager` cards

Concentrate duties that belong on domain objects. If the card is not ubiquitous language, challenge its existence.

## Skipping role-play

Static cards hide broken flows. Simulate at least one complete business scenario.

## Treating CRC as final documentation

CRC is an exploratory draft. Class diagrams and code come later and will refine it.
