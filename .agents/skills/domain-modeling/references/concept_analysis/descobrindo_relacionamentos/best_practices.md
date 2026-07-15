# Best Practices for Relationships

1. **Use ubiquitous language in verbs** — *"contains"*, *"belongs to"*, *"is issued by"*, *"blocks"*.
2. **Discover relations from behaviors** — every action involving two concepts is a candidate relation.
3. **Always document cardinality** — one of the cheapest and most valuable analysis decisions.
4. **Ask about cascade** — *"If A is removed, what happens to B?"* — reveals composition vs. association.
5. **Draw simple diagrams** — boxes and arrows with verbs are enough; full UML is not required at this stage.
6. **Review cross-cutting invariants** — for every new relation, check whether it creates or breaks an existing rule.
7. **Look for link concepts** — relations with their own state and behavior deserve explicit concepts.
