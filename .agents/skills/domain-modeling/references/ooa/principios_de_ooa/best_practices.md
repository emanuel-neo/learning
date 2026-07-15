# Principles of OOA — Best Practices

1. **Start with core concepts** — map what differentiates the business first; peripherals can wait.
2. **Use CRC cards early** — force Responsibilities and Collaborators before locking attributes.
3. **Validate with experts** — show the structure and ask whether cancel/confirm flows land in the right place.
4. **Prefer intention-revealing methods** — `confirmar()` over `setStatus("CONFIRMADO")`.
5. **Protect invariants inside the owning class** — no other object should violate them directly.
6. **Document collaborations, not only classes** — a class diagram without collaboration flow is incomplete.
7. **Iterate** — the first OOA mapping is a draft; refine as behaviors and invariants emerge.
