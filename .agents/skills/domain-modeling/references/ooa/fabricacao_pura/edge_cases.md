# Pure Fabrication — Edge Cases

## Fabrication disguised as domain

`GerenciadorDePedidos` with 15 methods mixing business rules and persistence is a God Object — not Pure Fabrication. Fabrications must be **focused**.

## Domain Service vs fabrication

`CalculadoraDeFrete` can be a Domain Service if experts talk about freight calculation as business. `FreteApiAdapter` (Correios API) is Pure Fabrication.

## Growing fabrication

If `PedidoRepositorio` starts applying business rules (*only save confirmed orders*), move rules back to domain; repository stays persistence-only.

## Placement

Repositories/mappers usually sit **outside** the domain core (application/infrastructure), with domain depending on interfaces only.
