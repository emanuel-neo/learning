# Controller — Best Practices

1. **Name by use case**, not technology: `RegistrarEmprestimo`, not generic `EmprestimoController`.
2. **Keep Controllers thin** — if writing business `if/else`, ask which domain concept should know.
3. **One flow, one Controller** — application-level High Cohesion.
4. **Validate with CRC** — if *knowing* responsibilities grow on the Controller, something is misplaced.
5. **Test domain without Controller** — rules isolated; Controller tested with mocked collaborators.
6. **Define input/output contracts** — command/DTO in, result/error out; avoid exposing unnecessary internal domain graphs.
