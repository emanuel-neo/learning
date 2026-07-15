# Indirection — Edge Cases

## Over-indirection

Interface for everything, even stable domain collaboration. Example: `Pedido.adicionarItem()` does not need an intermediary.

## Intermediary becomes God Object

Mediates but also owns business rules, persistence, notification. Violates High Cohesion — mediate, do not do everything.

## Contract defined by the wrong side

If infrastructure defines the contract (`JdbcRepositorio` shape), domain is hostage to tech details. **Consumer defines** the contract; infrastructure implements.

## Indirection without dependency inversion

Interface exists but domain does `new ReservaRepositorioJdbc()` — benefit canceled. Inject from outside.

## Tests ignore the indirection

Using the real concrete when the point was substitutability.
