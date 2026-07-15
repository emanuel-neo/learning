# Protected Variations — Common Errors

## Confusing PV with Indirection

- **Indirection:** how to connect without depending directly?
- **Protected Variations:** where will change happen and how to shield the rest?

You can have indirection that still couples to one concrete impl — not protection.

## Overly generic interface

`ServicoGenerico.executar(dados)` loses domain meaning. Prefer `NotificadorReserva.notificar(reserva)`.

## Domain logic inside variable implementation

Business rules belong in the domain. Variable impls handle mechanism (send email, call API). *"Notify only after payment confirmed"* must not live only in `EmailNotificador`.

## `new ConcreteImpl()` everywhere "for now"

Scattering construction cancels protection. Composition root / DI / factory resolves the impl; consumers never new it.

## Ignoring the domain expert

Variation points come from **business**, not only tech. Ask: *Can this change? How often? Who decides?*
