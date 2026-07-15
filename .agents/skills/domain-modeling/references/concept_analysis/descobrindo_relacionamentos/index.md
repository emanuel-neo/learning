# Discovering Relationships

## Why Relationships Matter

Isolated concepts are incomplete. An `Order` without links to `Customer`, `Item`, and `Payment` does not tell the business story. Relationships reveal dependencies, decision owners, and rules that cross concepts — e.g. *"who can cancel what?"* or *"what happens to items when the order is cancelled?"*.

Think of the domain as a **network**, not a list of loose cards. Each link is a relation with business meaning.

## How to Discover Relationships

| Source | Question that reveals the relation |
|---|---|
| **Behaviors** | "Who must exist for this action to happen?" |
| **States** | "Does A's state change when B changes?" |
| **Invariants** | "Does this rule involve more than one concept?" |
| **Ubiquitous language** | "Does the expert use linking verbs?" — "the order **belongs to** the customer" |
| **Responsibilities** | "Who collaborates with whom to fulfill this responsibility?" |

Central question:

> "Does this concept need another concept to exist, operate, or make sense?"

## Basic Relationship Types (Analysis Level)

Formal details belong later; at this stage, focus on three ideas:

### 1. Association

Two concepts know and interact with each other, without strong hierarchy.

> `Customer` ↔ `Order` — a customer places orders; an order belongs to a customer.

### 2. Dependency

One concept **needs** another to do something, but does not necessarily "own" it.

> `Order` → `PaymentService` — the order depends on payment to be confirmed, but payment may live in another context.

### 3. Composition / Ownership

One concept **contains** or **owns** another; the child does not make sense without the parent.

> `Order` ◆─ `OrderItem` — an order item without an order does not exist in the domain.

```
Association:     A ──── B        (know each other)
Dependency:      A ──▶ B          (A needs B)
Composition:     A ◆── B          (A owns B)
```

## Cardinality

| Notation | Meaning | Example |
|---|---|---|
| 1 | exactly one | An order has **one** customer |
| 0..1 | zero or one | An order may have **zero or one** coupon |
| 1..* | one or more | An order has **one or more** items |
| 0..* | zero or more | A customer may have **zero or more** orders |

Always ask:

> "How many B can exist for one A? And how many A for one B?"

## Navigability

Not every relation must be bidirectional.

- `Order` → `Customer`: the order knows whose it is.
- `Customer` → `Order[]`: the customer can list their orders.

Useful question:

> "In real business practice, who needs to look up whom?"

Modeling both directions without need increases coupling. Start with the direction the business actually uses.

## Relationships Carry Rules

A relation is not just an arrow — it can imply invariants:

| Relation | Implicit invariant |
|---|---|
| `Order` contains `Item` | Finalized order must have ≥ 1 item |
| `Order` belongs to `Customer` | Order always has an identified customer |
| `Enrollment` links `Student` and `Class` | Student cannot be enrolled twice in the same class |

When a relation is discovered, immediately ask:

> "What rule does this link impose?"

## What to Record for Each Relationship

1. **Concept A** and **Concept B**
2. **Type** (association, dependency, composition)
3. **Relation verb** in ubiquitous language (*"contains"*, *"belongs to"*, *"is paid by"*)
4. **Cardinality** on both sides
5. **Required navigability**
6. **Invariants** the relation creates or protects

## Key Takeaways

- Domain concepts connect through **relationships** with business meaning.
- Discover relations by observing behaviors, states, invariants, and ubiquitous language.
- Three basic types at this stage: association, dependency, and composition/ownership.
- Every relation needs cardinality, a verb, and conscious navigability.
- Relationships often reveal invariants and intermediate concepts (e.g. `OrderItem`, `Enrollment`).
