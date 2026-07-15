# Creator — Examples

## Strong composition

`Pedido` maintains items and must guarantee invariants (quantity > 0, active product). Natural: `Pedido` creates `ItemDoPedido` when adding an item.

## Data needed for initialization

`Reserva` receives start/end and must build a valid `Periodo` → `Reserva` is a good Creator of `Periodo`.

## When Creator starts to hurt

`Pagamento` needs many variants (method, antifraud, rounding, currency). Creating `Pagamento` inside `Pedido` can couple heavily. Emerge `FabricaDePagamento` / `PoliticaDePagamento`.

## Food delivery — criteria applied

| Creation | Creator | Criteria |
|---|---|---|
| `ItemDoPedido` | `Pedido` | Records collection; has product/qty/price; governs invariants |
| `TaxaDeEntrega` | `Pedido` | Part of confirmed state; has address/zone/subtotal |
| `Pagamento` | Prefer policy/factory | Many variants; antifraud; frequent change — not simple Creator |
