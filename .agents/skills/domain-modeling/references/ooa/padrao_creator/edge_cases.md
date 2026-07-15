# Creator — Edge Cases

## Strong invariants at creation

When creation must validate consistency, Creator tends to sit with who governs consistency (often the aggregate root).

## Dependency cycles

If applying Creator creates a circular dependency between concepts, revisit the cut.

## Too many parameters

May indicate a missing concept (Value Object) or need to encapsulate construction (Factory).

## Persistence leaking into creation

If Creator must know ORM/DB IDs, responsibilities are leaking — push infrastructure out.
