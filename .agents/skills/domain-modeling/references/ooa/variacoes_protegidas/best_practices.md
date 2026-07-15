# Protected Variations — Best Practices

1. **Ask "what can change?" before modeling** — interviews and knowledge crunching surface real instability.
2. **Name contracts with Ubiquitous Language** — `CalculadorFrete`, `PoliticaDesconto`, `NotificadorReserva`.
3. **Keep interfaces minimal** — one or two well-defined methods beat a kitchen sink.
4. **Separate domain variation from technical variation** — business polymorphism vs PV interfaces for mech.
5. **Combine with Pure Fabrication** when no domain concept should own the technical duty.
6. **Test against the contract** — mocks/stubs of the contract for domain tests.
7. **Document the protection reason** — on CRC/diagrams: *"predicted variation — payment gateway integration."*
