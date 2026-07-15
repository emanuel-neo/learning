# Examples — When to Merge Concepts

## Example 1 — Status nanoconcept

**Before (fragmented):**

```
Order ──has──▶ OrderStatus
                  └── value: "confirmed"
```

The expert never says *"the order status is confirmed"*. They say *"the order is confirmed"*.

**After (merged):**

```
Order
  └── state: confirmed
```

`OrderStatus` was a nanoconcept — it existed only to hold an attribute that already belonged semantically to `Order`.

---

## Example 2 — Always 1:1 data

**Before:**

| Concept | Responsibility |
|---|---|
| `Product` | Identifier and name |
| `ProductDescription` | Long text, images, SEO |

In practice, **every** product has exactly one description, created together, changed together, removed together. Nobody in the domain talks about *"register a description for the product"* as a separate entity — they say *"register the product"*.

**After:** `Product` absorbs the description as part of itself. The separation was technical (different DB table), not domain.

---

## Example 3 — Pair that does not survive alone

**Before:**

```
Reservation ──has──▶ ReservationPeriod
                        ├── checkIn
                        └── checkOut
```

Does `ReservationPeriod` exist without `Reservation`? No. Does `Reservation` exist without a period? Also no — a reservation without dates is not a reservation.

**After:** `Reservation` with `checkIn` and `checkOut` as attributes or an internal value object (`Period`), without a separate catalog concept — unless `Period` is reused in other contexts (e. g. contracts, rentals).
