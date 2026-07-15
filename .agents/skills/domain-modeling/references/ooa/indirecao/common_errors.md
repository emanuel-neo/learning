# Indirection — Common Errors

1. **Interface "just in case"** — no variation or test need = noise.
2. **Pass-through intermediary** — only delegates, no decoupling value.
3. **Confuse with Controller** — Controller orchestrates; indirection intermediary decouples collaborators.
4. **Contract leaks tech** — `executarQuery(sql)` instead of `salvar(reserva)`.
5. **Forget Pure Fabrication on the concrete** — SQL inside `Pedido` while only the interface looks clean.
