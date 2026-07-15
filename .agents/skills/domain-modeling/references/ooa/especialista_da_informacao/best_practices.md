# Information Expert — Best Practices

1. **Start with Information Expert** as default; deviate only with a clear reason (reuse, cross-cutting, integration).
2. **Keep invariants next to the object they protect.**
3. **Prefer intention messages** — `pedido.aplicarDesconto(cupom)` over pulling data and calculating outside.
4. **Reassess after refinement** — introducing VOs like `Dinheiro`, `Imposto`, `Desconto` may move the expert.
