# Creator — Best Practices

1. Prefer the **owner of the relationship** as Creator when consistency rules must be kept.
2. Keep creation **expressive** in domain language (`adicionarItem`, not scattered `new`).
3. Use Creator to **reduce coupling** — ideal Creator already needs the created for domain reasons.
4. **Reassess** when construction becomes complex/variable — pull Factory/Policy.
