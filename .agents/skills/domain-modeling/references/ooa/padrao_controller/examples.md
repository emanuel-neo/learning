# Controller — Examples

## Register loan (library)

**Without Controller:** screen calls `Membro`, `Livro`, `Emprestimo`, repositories, validations — UI becomes orchestrator.

**With Controller `RegistrarEmprestimo`:**

- Receive (membroId, livroId)
- Load Membro and Livro
- Ask domain to register loan / create Emprestimo
- Persist and return

Rules stay in domain: `Membro.podeEmprestar()`, `Livro.estaDisponivel()`, Creator for Emprestimo.

## Finalize order

`FinalizarPedido`: load Pedido → `pedido.finalizar()` → payment gateway (via interface) → persist. If finalize fails because canceled, Controller propagates — does not invent the rule.

## When not to invent a Controller

Trivial single message to one expert (*check account balance* → `Conta`). Controller appears when there are **multiple steps and collaborators**.

## Restaurant arrival — CRC sketch

**Class:** `RegistrarChegadaDeReserva`  
**Responsibilities (coordination):** locate reservation; ask domain if arrival allowed; mark presence; coordinate table allocation; persist.  
**Collaborators:** `RepositorioDeReservas`, `RepositorioDeMesas`, `PoliticaDeAlocacaoDeMesa`, `Relogio`, `Reserva`, `Mesa`.

Stay out of Controller: tolerance window (`Reserva`/policy), table choice (salon/policy), state transitions (`Reserva`).
