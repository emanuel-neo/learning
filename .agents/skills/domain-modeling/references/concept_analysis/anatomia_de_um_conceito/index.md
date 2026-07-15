# Anatomy of a Concept

Systematic decomposition of a domain concept into five dimensions: **name**, **responsibilities**, **behaviors**, **state**, and **constraints**. Apply after concepts are refined and validated (Knowledge Crunching), before committing to tactical patterns (Entity, Value Object, Aggregate).

## From refined concept to analyzed concept

A refined concept usually has a clear definition, examples/counterexamples, and a ubiquitous-language term. Analysis asks:

> If this concept had to be implemented, what exactly would it need to know, do, and guarantee?

## The five dimensions

```
CONCEPT
├── Name           → identity in the language
├── Responsibilities → what it must care for
├── Behaviors      → what it can do
├── State          → what it holds
└── Constraints    → what it must never violate
```

None alone fully describes the concept; contradictions across dimensions signal incomplete analysis or a poorly defined concept.

### 1. Name

The ubiquitous-language term that identifies the concept.

| Good name | Problematic name |
|---|---|
| `Order` | `OrderData` |
| `Reservation` | `Record` |
| `CheckingAccount` | `FinancialObject` |

The name should come from domain vocabulary (not DB/UI), be specific enough vs neighbors, and stay stable — frequent renames mean immaturity.

**Guiding question:** *Is this how the expert names it day to day?*

### 2. Responsibilities

Why the concept exists — what it **owns** in the domain (purpose, not internals).

| Concept | Responsibility |
|---|---|
| `Order` | Represent a customer's purchase intent and coordinate its items |
| `Reservation` | Keep a resource unavailable to others for a period |
| `Password` | Control a user's access to the system |

If you cannot state the responsibility in one sentence, the concept is still fuzzy — or is two concepts mixed.

### 3. Behaviors

What the concept **does** — domain verbs (actions, operations, reactions).

| Concept | Behaviors |
|---|---|
| `Order` | add item, remove item, confirm, cancel |
| `Reservation` | create, confirm, cancel, expire |
| `CheckingAccount` | deposit, withdraw, transfer |

Prefer business intent (*add item*) over technical ops (*set item list*).

**Guiding question:** *What would a domain person expect to do with this concept?*

### 4. State

What the concept **holds** — data and conditions describing its current situation.

| Concept | State |
|---|---|
| `Order` | items, customer, status, created at, total |
| `Reservation` | resource, period, holder, status |
| `CheckingAccount` | balance, holder, account number |

| State | Behavior |
|---|---|
| *what it has* | *what it does* |
| `status: pending` | `confirm()` |
| `balance: 500` | `deposit(100)` |

Avoid copying UI/DB columns as state without asking whether each field belongs to this concept.

### 5. Constraints (invariants)

Rules that must **always** hold, regardless of caller or moment.

| Concept | Constraint |
|---|---|
| `Order` | at least one item to confirm; total equals sum of items |
| `Reservation` | end after start |
| `CheckingAccount` | balance never negative *(if that is the domain rule)* |

Violations are broken business rules, not soft warnings.

**Guiding question:** *What must never happen to this concept under any circumstance?*

## How the parts connect

```
Name → identifies
  → Responsibility → why it exists
  → Behaviors → what it does
  → State → what changes when behaviors run
  → Constraints → limits what behaviors may do to state
```

Integrated example for `Order`:

| Dimension | Content |
|---|---|
| Name | Order |
| Responsibility | Represent and coordinate a customer's purchase |
| Behaviors | add item, remove item, confirm, cancel |
| State | items, customer, status, total |
| Constraints | confirm only with ≥ 1 item; total = sum of items; cancel only if status allows |

When all five fit without contradiction, the concept is well analyzed.
