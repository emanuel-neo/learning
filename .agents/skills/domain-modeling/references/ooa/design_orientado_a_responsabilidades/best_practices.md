# RDD — Best Practices

1. **Always start from a concrete scenario** — abstractions without a real flow produce generic, useless designs.
2. **Role-play in a group** — one person per object; conflicts surface when two want the same action.
3. **Write responsibilities as infinitive verbs** — *calculate total*, *validate availability*. Pure nouns indicate data, not behavior.
4. **Prefer many simple objects to few complex ones** — if a CRC card exceeds ~5–7 responsibilities, consider splitting.
5. **Update CRC after each scenario** — cards reflect the current design.
6. **Validate with domain experts** — if role-play sounds wrong to them ("Why would stock confirm the order?"), redesign.
