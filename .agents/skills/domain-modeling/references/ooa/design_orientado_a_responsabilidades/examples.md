# RDD — Examples

## Meeting room reservation

Scenario: user reserves Room B on 15/03 from 14:00–16:00.

Role-play:

```
Who receives the request? → Reserva (not Usuário or Sala alone)
Reserva validates:
  → Sala free in period? → ask Sala
  → User permitted? → ask Usuário
  → Period valid? → Reserva knows alone
```

Resulting split: `Reserva` **guarantees** unavailability; `Sala` **knows** whether free. Each duty has one owner.

## Ecommerce order confirmation

```
Cliente confirms
  → Pedido.confirmar()
      → has items? draft status?
      → Estoque.reservar itens
      → Pagamento.processar total
      → status → Confirmado
```

| Class | Knowing | Doing |
|---|---|---|
| `Pedido` | items, status, total | confirm, cancel, calculate total |
| `Estoque` | available amounts | reserve, release |
| `Pagamento` | amount, method | process, refund |

If `Pedido` reaches into `Estoque` internals, the contract is broken.

## Ambiguity: who stores the diagnosis?

| Object | Has context? | Should store history? |
|---|---|---|
| `Consulta` | Yes — witnessed the visit | No — not history guardian |
| `Prontuario` | No — did not attend | Yes — purpose is history |

**Split:** `Consulta` **creates** `Diagnostico`; `Prontuario` **stores** it in history.
