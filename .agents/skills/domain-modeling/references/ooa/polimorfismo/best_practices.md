# Polymorphism — Best Practices

1. **Name with domain language** — if "Boleto" is real vocabulary, good; if not, rethink.
2. **Small clear contracts** — what varies? (*calculate fee*, *validate*, *authorize*).
3. **Decision at the edge, behavior in the center** — choose variation in use case/factory; rules live in polymorphic objects.
4. **Compose when multiple dimensions** — entity *has* a policy rather than *is* a subclass of every combination.
