# Pure Fabrication — Examples

## Loan repository

`Emprestimo` owns rules/state; must not know SQL/ORM → `EmprestimoRepositorio` (fabricated).

## Sales receipt generator

`Venda.total()` stays domain Expert; layout/fonts/PDF → `ReciboGerador`.

## Delivery routing calculator

Business policy *"express uses shortest; economy uses cheapest"* can be domain. Graph/map API execution → `RotaCalculadora` fabrication.

## Restaurant reservation classification

| Responsibility | Classification | Where |
|---|---|---|
| Table available at time? | Domain | `Mesa` |
| Save reservation | Fabrication | `ReservaRepositorio` |
| Click "Confirm" coordinates flow | Controller | `ConfirmarReserva` |
| Send HTML confirmation email | Fabrication | email sender |
| Birthday discount eligibility | Domain | `Cliente` / policy |
| Reserva → REST JSON | Fabrication | `ReservaMapper` |

## Domain Service using a repository

Domain Service may depend on a **repository contract** (interface), not JDBC/ORM. Application layer (Controller/use case or DI) instantiates and injects. Entities do not wire infrastructure graphs.
