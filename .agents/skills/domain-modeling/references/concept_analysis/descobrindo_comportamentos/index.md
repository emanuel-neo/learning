# Discovering Behaviors

## Definition

A **behavior** is an action or operation a domain concept can perform. Unlike static data (attributes), behaviors represent **what the object does**, not only what it is.

- Behaviors are **verbs**: `deposit()`, `cancel()`, `approve()`.
- Each behavior modifies or queries the object's internal state.
- Behaviors encapsulate **business rules** — only the object itself should change its state consistently.

## Relation to Responsibilities

Responsibilities are broad duties. Behaviors are the **specific methods** that implement those responsibilities.

| Responsibility | Behaviors |
|---|---|
| Manage balance | `deposit(amount)`, `withdraw(amount)`, `calculateInterest()` |

Each behavior turns a responsibility into an **executable operation**.

## Information Expert Heuristic

Assign behaviors to the class that holds the **information needed** to execute them.

Example: `Account` knows its balance → it should implement `withdraw()`. No other class should modify the balance directly.

## Core Distinctions

| Concept | Role |
|---|---|
| Attribute | What the concept *is* (data) |
| Responsibility | Broad duty the concept owns |
| Behavior | Concrete operation that fulfills a responsibility |

## Key Takeaways

- Behaviors are executable actions of domain concepts.
- Name them as verbs and allocate them to the Information Expert.
- They encapsulate rules and invariants, preventing anemic models.
- Command–Query Separation (CQS) and domain events improve clarity and traceability.
