# Protected Variations — Examples

## Reservation notification

**Without:** Controller → `ServicoEmailSmtp` (knows SMTP/server).

**With:** Controller → `NotificadorReserva.notificar(reserva)` ← Email / SMS / WhatsApp implementations. New channel = new impl, controller unchanged.

## Ecommerce freight

Stable need: calculate freight before closing. Unstable: Correios vs private carrier vs third-party API.

`Pedido` / domain service → `CalculadorFrete.calcular(cep, itens)` ← concrete calculators.

## Variable discount policy

Stable op: apply discount to subtotal. Unstable: season, loyalty, campaign.

→ `PoliticaDesconto.aplicar(subtotal, contexto)` ← season / loyalty / campaign policies.

## University library — points of change

| Type | Element |
|---|---|
| Variation | Student notification channel (email → campus app) |
| Variation | External CREA fiscal registration (system TBD) |
| Stability | Loan flow sequence; book availability; max 3 concurrent loans; register loan |

Contracts: `NotificadorEmprestimo`, `RegistradorEmprestimoExterno` (with possible null/no-op impl until mandated).

**Max 3 books** stays **in domain** (`Aluno.podeEmprestar()`), not behind a technical variation interface — permanent business invariant, not unstable integration.
