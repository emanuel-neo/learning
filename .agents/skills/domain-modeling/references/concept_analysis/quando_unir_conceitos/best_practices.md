# Best Practices — When to Merge Concepts

1. **Prefer the name the expert uses** — if one concept survives, it must be recognizable in business conversation.

2. **Document why you merged** — *"We merged X into Y because they always change together and X has no name in ubiquitous language."*

3. **Reassess after interviews** — new information may reveal that a separation was artificial, or that a merge hides variation.

4. **Measure complexity before and after** — count navigation hops, names, and cross-cutting rules. The merge should reduce those.

5. **Use the removal test** — *"If I remove concept B, does what remains in A cover 100% of the meaning?"*

6. **Validate invariants after merging** — rules that were "split" between two concepts may become clearer or reveal hidden conflicts.

7. **Do not merge for database optimization** — persistence decisions come later. The domain model reflects the business, not the table.
