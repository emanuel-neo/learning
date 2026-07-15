# Indirection — Examples

## Repository with interface

**Without:** `RegistrarEmprestimoController` → `EmprestimoRepositorioJdbc` (SQL, connection).

**With:** Controller → `EmprestimoRepositorio` (*salvar*, *buscarPorId*) ← JDBC implementation and in-memory test double.

## Variable notification

**Without:** confirm flow → `ServicoDeEmailSmtp`.

**With:** → `NotificadorDeReserva` ← Email / SMS / Push implementations.

## External CEP API

**Without:** freight service calls Correios XML API directly.

**With:** → `ConsultorDeCep` (*buscar(cep) → Endereco*) ← Correios adapter / ViaCEP adapter.

## Streaming subscription scenarios (shape)

| Scenario | Problematic dependency | Contract | Example impls |
|---|---|---|---|
| Charge card on renew | Specific gateway API | `ProcessadorDePagamento` | Stripe, PagSeguro adapters |
| Persist cancel status | JDBC repo in Controller | `AssinaturaRepositorio` | JDBC, memory |
| Welcome email | SMTP from create flow | `NotificadorDeBoasVindas` | Email, Push |
| Price table for discounts | Spreadsheet parsing in domain | `ConsultorDePrecos` | Spreadsheet, API |
