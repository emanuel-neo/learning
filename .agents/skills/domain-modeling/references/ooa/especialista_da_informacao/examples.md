# Information Expert — Examples

## Order total

- Responsibility: calculate order total
- Needed info: item list and each subtotal
- Expert: **Pedido** calculates total (contains items); **ItemDoPedido** calculates its subtotal (quantity × price)

## State transition

- Responsibility: *can confirm?*
- Needed info: current state and lifecycle rules
- Expert: **Reserva** itself — the rule is about its state and invariants

## Campaign discount

- Responsibility: calculate applicable discount
- Needed info: campaign rules + order data
- Expert may be **Campanha/Cupom** (encapsulates rules); **Pedido** orchestrates *apply discount* without knowing rule details

Expert is not always the object with the most raw fields — sometimes it is the object that **encapsulates the rule**.

## Suggested pairing for common duties

| Responsibility | Typical expert | Why |
|---|---|---|
| Calculate order total | `Pedido` | Holds the item collection |
| Item subtotal | `ItemDoPedido` | Quantity and unit price |
| Coupon eligibility | `Cupom` / campaign | Rule about the coupon |
| Reserve stock | `Estoque` | Available balance and concurrency rules |
| Can cancel now? | `Pedido` (+ cancel policy if variable) | Depends on order state |
