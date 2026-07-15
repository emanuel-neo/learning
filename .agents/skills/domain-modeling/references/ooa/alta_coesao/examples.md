# High Cohesion — Examples

## Orders — low vs higher cohesion

**Low cohesion:** a `PedidoService` that calculates totals, validates coupons, decides cancellation, sends email, writes audit, talks to payment gateway.

Mixes domain, application, and infrastructure.

**Higher cohesion:**

- `Pedido` — rules tied to its state (*can cancel?*)
- Discount **policy** — eligibility / coupon decisions
- **Notification** component — email (usually outside domain)

## Meeting room reservation

| Concept | Purpose (one sentence) | Stays out |
|---|---|---|
| `Reserva` | Specific room booking lifecycle | Sending confirmation email |
| `Sala` | Room traits relevant to booking | Checking conflicts across all reservations |
| `PoliticaDeDisponibilidade` | Decide availability for a period | Direct DB access |
