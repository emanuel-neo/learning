# Principles of OOA

Object-Oriented Analysis (OOA) is the bridge from domain concept analysis to a structure that can become software. It answers: *how do we organize these concepts as collaborating objects?*

OOA depends on prior concept analysis (Module 3). Clear concepts first; OOA second.

## What OOA models

A system as **objects** with:

| Aspect | Meaning |
|---|---|
| **State** | Data describing the object |
| **Behavior** | Operations the object performs |
| **Identity** | What distinguishes one instance from another |
| **Relationships** | How objects collaborate |

## Concept analysis vs OOA

| Concept analysis (Module 3) | OOA (Module 4) |
|---|---|
| Focus on **meaning** in the business | Focus on **organization** as objects |
| Question: *What is this in the domain?* | Question: *Who does what, and with whom?* |
| Result: clear concept definition | Result: class structure and collaborations |

## Central principle: concepts become objects, not tables

Think **behavior**, not relational fields:

```
❌ Relational thinking:
   Pedido has fields: id, date, status, total

✅ Object thinking:
   Pedido knows whether it can be canceled,
   calculates total from items,
   changes status respecting invariants
```

A domain concept usually becomes a **class** (mold) and, at runtime, an **instance**. Mapping is not always 1:1.

## Four fundamental mappings

### 1. Concept → Class

Same name as ubiquitous language when the concept is well defined:

```
Concept: Pedido
  Responsibilities, states, invariants
         ↓
Class: Pedido
  Attributes: status, dataCriacao, itens
  Methods: adicionarItem(), confirmar(), cancelar(), calcularTotal()
```

### 2. State → Attributes and types

Concept states become attributes (often enums or value objects):

```
Pedido states: Confirmado, Enviado, Cancelado
         ↓
Attribute: status: StatusPedido
```

States with distinct behavior may later suggest the State pattern — not required on the first pass.

### 3. Behavior → Methods

Each analyzed behavior becomes a method on the responsible class:

```
"Pedido calculates the total" → Pedido.calcularTotal() → Dinheiro
```

**Which class owns the method** is the central OOA decision (Information Expert, Creator, etc.).

### 4. Relationship → Association

```
Pedido contains ItemPedido (1:N, composition)
Cliente places Pedidos (1:N, association)
```

## Three guiding principles

### 1. Fidelity to the domain

OO structure reflects the domain, not technology.

- Class names = ubiquitous language
- Methods = expert verbs
- Expert says *"approve order"* → `Pedido.aprovar()`, not `PedidoService.updateStatus(id, "APPROVED")`

### 2. Responsibility as the unit of design

Design by *who is responsible for what*, not *where to store data*.

**Guiding question:** *Given this domain behavior, which object should execute it?*

Avoid anemic models (data bags + external services holding all logic).

### 3. Explicit collaboration

Model who calls whom, with what information, under which conditions:

```
Cliente ──requests──> Pedido
Pedido ──queries──> CatalogoDeProdutos
Pedido ──validates──> PoliticaDeDesconto
```

## OOA is not database design

| OOA | Persistence model |
|---|---|
| Behavior and responsibility | Efficient storage |
| Objects collaborate at runtime | Tables relate by keys |
| One concept may become several classes | One concept may become several tables |
| Relationships express collaboration | Relationships express referential integrity |

In OOA, model as if persistence did not exist.

## Practical workflow

```
1. List core concepts (glossary)
2. For each concept: attributes, methods, collaborators
3. Check invariants: protected inside the right class?
4. Review collaborations: any object doing another's work?
5. Validate names and flows with a domain expert
```
