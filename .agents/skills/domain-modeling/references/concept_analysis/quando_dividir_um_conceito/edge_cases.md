# Edge Cases — When to Split a Concept

## Large but indivisible concept

Some concepts are naturally complex. A legal `Contract` may have dozens of clauses and still be **one** contract in the domain — splitting into `Clause1`, `Clause2`... can destroy the business unit. Complexity is in the **content**, not in the concept's **identity**.

## Premature split

Splitting too early, before understanding the domain, creates artificial fragmentation. If you cannot explain **why** the two concepts exist separately to an expert, wait — knowledge may still be missing.

## Split concept with cross-cutting invariant

After splitting `Order` and `Payment`, the rule appears: *"order is only confirmed when payment is approved"*. That invariant **crosses** concepts — and that is correct. Splitting does not eliminate cross-concept rules; it makes them **explicit** instead of buried inside a blob.

## Same name, different concepts

Sometimes the split does not change the name: `Customer` in Sales and `Customer` in Support may be distinct concepts in the same system. The split is by **context**, not by renaming.

## Split for technical convenience

Separating `Order` into `OrderEntity` and `OrderDTO` because of the database is **not** a domain split — it is a layer separation. Do not confuse the two.
