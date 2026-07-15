# Low Coupling — Examples

## Knowing too much

**Problem:** To decide if an order can ship, a class reads another object's fields and applies rules outside the concept owner.

**Direction:** Ask the owner for a decision — e.g. `Pedido` (or responsible concept) exposes `podeEnviar()` / `liberadoParaEnvio?`. Internal payment/order representations can change without consumers rewriting checks.

## Cascade of layers

**Problem:** UI → Service → Manager → Utility → DB, each knowing details of the next.

**Direction:** Depend on a **stable entry role** (use-case Controller / clear interface). Upper layers should not track lower internal churn.

## Pedido / Pagamento / Entrega

High-coupling risk: `Entrega` peeks into `Pagamento` flags to decide posting.

**Mitigation:** `Entrega` (or the flow) asks the rule owner — often `Pedido` — whether shipping is allowed. Payment state changes stay localized.

Second risk: UI repeats "can ship" checks differently in many places.

**Mitigation:** One decision point in the model; others consume it.
