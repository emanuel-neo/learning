# Pure Fabrication — Best Practices

1. **Try Information Expert first** — fabrication is exception, not default.
2. **Name by technical duty** — Repository, Mapper, Generator, Adapter, Serializer.
3. **Keep fabrications small and cohesive** — one focused responsibility.
4. **Protect the domain** — infra fabrications on outer layers; domain depends on contracts.
5. **Document the decision** — "pure fabrication — technical duty, not domain concept."
6. **Combine with Indirection** — domain interface + fabricated concrete implementation.
