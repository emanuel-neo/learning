# Responsibility-Driven Design (RDD)

RDD (Rebecca Wirfs-Brock) designs OO systems around **responsibilities**, not data structures.

> Objects exist to fulfill responsibilities. Design emerges from the collaborations needed to fulfill them.

Start from **usage scenarios**, not attribute lists: *Who needs to know what? Who needs to do what? Who asks whom for help?*

## Two kinds of responsibility

| Type | Meaning | Guiding question | Example (`Pedido`) |
|---|---|---|---|
| **Knowing** | Information the object keeps or calculates | *What does it know?* | items, status, how to compute total |
| **Doing** | Behavior the object executes | *What does it do?* | add item, confirm, cancel |

Healthy objects balance both:

```
❌ Knowing only (anemic): getItens(), getStatus(), setStatus()
❌ Doing only outside concept: PedidoService.confirmar(pedidoId)
✅ Rich: adicionarItem(), confirmar(), cancelar()
```

## Clients and servers

- **Client** needs something and **requests** it
- **Server** has the **responsibility** to fulfill the request

Each collaboration is a **contract**. CRC Collaborators column captures this.

## RDD process (4 steps)

1. **Choose a concrete use scenario** (not an abstract use case name alone).
2. **Identify participants** (domain objects in the scenario).
3. **Role-play** — for each action: *Who should do it? What must they know? Whom must they ask?*
4. **Record** responsibilities and collaborations on CRC cards. Orphan actions signal missing or poorly defined classes.

## Contracts (three parts)

| Part | Meaning | Example |
|---|---|---|
| **Obligations** | What the server must do when asked | `Estoque` must check availability |
| **Expectations** | What the client must provide | Valid product and quantity |
| **Guarantees** | What the server promises | Correct boolean / outcome |

Implicit contracts become bugs; explicit ones become invariants and preconditions.

## RDD vs data-oriented design

| Aspect | Data-oriented | Responsibility-oriented |
|---|---|---|
| Opening question | Which fields? | Who does what in this scenario? |
| Design unit | Table/record | Collaboration among objects |
| Where logic lives | Services, controllers, helpers | Domain objects themselves |
| Evolution | Add fields and queries | Add responsibilities and collaborations |
| Quality test | Are the data correct? | Does each responsibility have a clear owner? |

## Connection to GRASP

RDD is the **philosophy**; GRASP patterns are **practical heuristics** for placing each responsibility (Information Expert, Creator, Controller, etc.).
