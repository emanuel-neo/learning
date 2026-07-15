# Relationship Examples

## E-commerce

Concepts: `Customer`, `Order`, `OrderItem`, `Payment`.

| From | To | Type | Verb | Cardinality | Invariant |
|---|---|---|---|---|---|
| Customer | Order | Association | places | 1 → 0..* | Active customer can place orders |
| Order | OrderItem | Composition | contains | 1 → 1..* | Finalized order has ≥ 1 item |
| Order | Payment | Dependency | is paid by | 1 → 0..1 | Confirmed order requires approved payment |
| OrderItem | Product | Association | references | * → 1 | Item references an existing product |

Notice how prior invariants **emerge from relations**: "finalized order has items" comes from composition `Order` ◆─ `OrderItem`.

## Reservation System

Concepts: `Guest`, `Reservation`, `Room`, `Period`.

```
Guest ──places──▶ Reservation ──reserves──▶ Room
                       │
                       └──during──▶ Period
```

| Relation | Discovered via |
|---|---|
| Guest places Reservation | Behavior: "guest requests reservation" |
| Reservation reserves Room | Invariant: "a reservation occupies exactly one room per period" |
| Reservation during Period | State: reservation has start/end dates |

Question that revealed `Reservation → Period`:

> "What defines whether two reservations conflict?" → the **same room in the same period**.

## School Enrollment

```
Student ──is enrolled in──▶ Class
   │                          │
   └──creates──▶ Enrollment ◀─┘
```

`Enrollment` emerged as an **intermediate concept** when mapping the many-to-many relation between `Student` and `Class`. Complex relationships often reveal concepts not yet in the glossary.
