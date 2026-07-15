# Indirection — Best Practices

1. **Contracts in domain language** — `salvar(reserva)`, `notificar(cliente)`, not `executeUpdate` / `sendSmtp`.
2. **Consumer defines the contract** — domain declares need; infra implements.
3. **Combine with Pure Fabrication** — interface in domain (or application boundary), fabricated concrete outside.
4. **Apply where unstable** — external APIs, databases, third-party services.
5. **One contract per responsibility** — do not mix persistence and notification.
6. **Test with substitutes** — in-memory repos, recording notifiers.
7. **Document why** — "indirection — decouples domain from X" so it is not removed as "extra complexity."
