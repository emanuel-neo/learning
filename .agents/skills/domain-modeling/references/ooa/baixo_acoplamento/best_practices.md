# Low Coupling — Best Practices

1. **Depend on responsibilities, not details** — ask for operations instead of reading structure.
2. **Concentrate rules where the concept lives** — avoid orphan rules.
3. **Use stable contracts/roles** when implementations vary — depend on *what* it does, not *how*.
4. **Protect boundaries** — clear module/context limits prevent representation leaks.
5. **Balance with High Cohesion** — never "decouple" by destroying natural responsibility clusters.
