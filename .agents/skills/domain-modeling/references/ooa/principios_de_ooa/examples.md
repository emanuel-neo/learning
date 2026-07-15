# Principles of OOA — Examples

## Library

**Concepts:** `Livro`, `Emprestimo`, `Membro`

```
Class Livro
  - isbn, titulo, exemplaresDisponiveis
  + estaDisponivel(): boolean
  + reservar(): void

Class Emprestimo
  - dataEmprestimo, dataDevolucao, status
  + registrar(): void
  + devolver(): void
  + estaAtrasado(): boolean

Class Membro
  - nome, matricula
  + solicitarEmprestimo(livro): Emprestimo
  + listarEmprestimosAtivos(): List<Emprestimo>
```

**Collaborations:** `Membro` requests loan → `Emprestimo` created; references `Livro` and `Membro`; `devolver()` updates status and frees the book.

## Line item (ecommerce)

**Concept:** `ItemPedido` — product inside an order with quantity and price at purchase time.  
**Invariants:** quantity > 0; price ≥ 0

```
Class ItemPedido
  - produtoId, quantidade, precoUnitario  ← frozen at purchase
  + subtotal(): Dinheiro
  + alterarQuantidade(qtd): void          ← protects invariant
```

`precoUnitario` is stored state, not a live catalog lookup — a domain decision surfaced by invariant analysis.

## Veterinary clinic — creation decision

**Ambiguity:** who creates `Diagnostico`?

| Option | Analysis |
|---|---|
| `Consulta` creates internally | Lifecycle owner, but clinical authorship is the vet |
| `Veterinario` creates, `Consulta` accepts | Matches domain: vet records diagnosis; consult validates link |
| Self-registering factory | Extra indirection early |

**Preferred split:** actor coordinates; lifecycle owner validates:

```
Veterinario.registrarDiagnostico(consulta, descricao):
    consulta.adicionarDiagnostico(descricao)

Consulta.adicionarDiagnostico(descricao):
    validate status == EmAtendimento
    this.diagnostico = new Diagnostico(descricao, this)
```

**Practical rule:** in strong relationships, one side should be the single creation and validation point.
