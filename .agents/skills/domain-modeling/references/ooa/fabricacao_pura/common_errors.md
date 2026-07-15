# Pure Fabrication — Common Errors

1. **Force everything into domain** — `salvar()`, `toJson()`, `enviarEmail()` on entities because of Expert → domain coupled to infra.
2. **Fabricate too much** — artificial classes for real domain rules (`DescontoCalculadora` when `Pedido` should discount) → anemia.
3. **Domain vocabulary on technical classes** — call a persistence bag `Emprestimo` instead of `EmprestimoRepositorio`.
4. **Confuse with Controller** — Controller orchestrates flow; fabrication runs a specific technical task.
5. **Business ifs inside fabrication** — signal that logic migrated to the wrong place.
