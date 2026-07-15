# Invariant Edge Cases

## Policy vs. Invariant

Not every rule is an invariant. Some are flexible policies.

| Likely policy | Likely invariant |
|---|---|
| "Good customers get a discount" (varies by campaign, segment, strategy) | "A closed account cannot receive new entries" (protects Account integrity) |

## Domain-Dependent Invariants

Invariants can change by context. One system may require payment before shipping; another may allow cash on delivery. The correct invariant depends on the **real domain**, not a generic rule invented by the developer.

## Premature Invariants

Avoid locking invariants too early. If the concept lifecycle is not understood yet, assumptions may become rigid false rules.
