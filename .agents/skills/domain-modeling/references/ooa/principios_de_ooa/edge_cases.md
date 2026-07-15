# Principles of OOA — Edge Cases

## When a concept does not become a class immediately

- **Descriptive concepts** (e.g. delivery address) may become Value Objects (Module 5).
- **Rules spanning many concepts** may become Domain Services or Policies — classes without own identity that coordinate others.
- **Processes** (e.g. return process) may become Controllers or Process Managers — coordinators, not entities.

## When a class is not a domain concept

Some OOA classes are technical fabrications (Pure Fabrication): `RepositorioDePedidos` is not business vocabulary but needed for persistence.

**Rule:** domain classes use ubiquitous language; technical classes stay clearly separated.

## Same name, different meanings

"Cliente" may mean buyer vs corporate account in different contexts. OOA may yield same names in different packages/contexts, or distinct names if contexts are modeled separately. Do not force one `Cliente` for everything.

## Same verb, different behavior

`Pedido.cancelar()` and `Assinatura.cancelar()` share a verb but different invariants and side effects. Keep each on its class — do not invent a `Cancelavel` hierarchy only because the verb matches.
