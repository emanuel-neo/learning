# Polymorphism — Examples

## Charge fee by payment type

Instead of *if card… if boleto… if pix…*, model `Cartao`, `Boleto`, `Pix` under contract **calculate fee**.

## Discount policies

Instead of `if vip … else if coupon…`, policies `DescontoVip`, `DescontoCupom`, `SemDesconto` share **calculate discount**. Decision of which policy: at the edge or an explicit domain catalog — not a switch mixing rules and orchestration.

## Shipping quotation (shape)

Common contract: *quote delivery* (deadline + cost + unavailability reason).

Variations: `EntregaExpressa`, `EntregaNormal`, `RetiradaNaLoja`.

Selection: customer choice at use-case/factory. Availability catalog per region can stay a separate service; calculation/validation stays inside each type.
