# Common Errors — When to Split a Concept

## Split by size, not by meaning

*"The class got big, let's break it."* Size is a symptom, not the cause. Split when **meaning** fragments, not when a file passes N lines.

## Concepts with no name in ubiquitous language

`OrderManager`, `OrderHelper`, `OrderInfo` — technical names experts do not recognize. If the expert does not use the term, the concept probably does not exist in the domain.

## Split without redistributing invariants

You create `Payment` but leave *"do not cancel a paid order"* inside `Order`. Result: logic scattered and duplicated.

## Over-splitting (nanoconcepts)

`Quantity`, `UnitPrice`, and `Subtotal` as three separate concepts, each with one property. That is over-modeling — `OrderItem` already encapsulates those attributes cohesively.

## Ignoring the cost of splitting

Each new concept adds relationships, design conversations, and integration points. Split when the benefit (clarity, independent evolution) outweighs the cost.
