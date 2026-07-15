# CRC Cards — Examples

## Library (three cards)

**Livro**
```
Class: Livro
Responsibilities:
  • know how many copies are available
  • indicate whether it can be loaned
  • reserve a copy
Collaborators:
  • (none — self-sufficient for these duties)
```

**Emprestimo**
```
Class: Emprestimo
Responsibilities:
  • register loan and due dates
  • know if overdue
  • register return
Collaborators:
  • Livro
  • Membro
```

**Membro**
```
Class: Membro
Responsibilities:
  • request a book loan
  • list active loans
Collaborators:
  • Livro
  • Emprestimo
```

Role-play *member borrows book*: `Membro` requests → `Livro` confirms availability → `Membro` creates `Emprestimo` → `Livro` reserves copy. Who creates `Emprestimo` may later shift under Creator.

## Veterinary clinic

**Consulta** — control lifecycle; validate finish (needs diagnosis); accept/link diagnosis; cancel (irreversible). Collaborators: Pet, Tutor, Veterinario, Diagnostico.

**Tutor** — register pet; schedule appointment; validate CPF. Collaborators: Pet, Consulta, Veterinario.

**Diagnostico** — register clinical conclusion; know owning consult; allow revision. Collaborator: Consulta.

**Veterinario** — start scheduled consult; register diagnosis in progress; finish consult. Collaborators: Consulta, Diagnostico.

## Food delivery (role-play insight)

Ambiguity: who confirms the order — `Cliente` or `Pedido`?

**Recommended split collaboration:**

- `Cliente` **requests** confirmation (actor intent)
- `Pedido` **executes and validates** (invariants and status change)

```
Cliente.confirmarPedido(pedido):
    pedido.confirmar()
```
