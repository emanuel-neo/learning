# Examples — Analysis Heuristics

## Example 1 — Hotel reservation system

During an interview, the manager says: *"When the guest checks in, the room becomes occupied and the reservation becomes active."*

**Applying heuristics:**

- **Verb in the domain:** "checks in" → behavior identified
- **Independent states:** Reservation can be "confirmed" while Room is still "available" (before check-in) → **separate concepts** (Reservation and Room)
- **Change together?** At check-in both change — but not always. Before check-in they are independent → **do not merge**
- **Responsibility:** "Who is responsible for confirming the room is available?" → the **Room** concept (or an availability service)

**Quick decision:** Reservation and Room are distinct concepts, connected by a relationship, with coordinated transition at check-in.

---

## Example 2 — E-commerce: "Order" and "Delivery"

The expert uses both terms as synonyms: *"The order went out for delivery"* and *"Delivery of order 1234 was completed"*.

**Applying heuristics:**

- **Same question, conflicting answers?** No — terms used interchangeably
- **Independent states?** Cannot imagine Order "delivered" without delivery also completed
- **Change together?** Yes, always

**Quick decision:** probable **merge** — "Delivery" may be a state or phase of Order, not a separate concept. Validate with the expert: *"Do you track deliveries independently of orders?"*

---

## Example 3 — Banking: "Transfer" and "Transaction"

The analyst proposes two concepts. The expert says: *"Every transfer generates a transaction, but not every transaction is a transfer — bill payment is also a transaction."*

**Applying heuristics:**

- **Different questions?** Yes — "how much was transferred?" vs "what type of movement?"
- **Independent states?** Transaction may be "pending" for reasons that do not apply to Transfer
- **Different invariants?** Transfer requires source and destination accounts; Transaction may have broader rules

**Quick decision:** **split** — Transaction is the broader concept; Transfer is a specific type. Relationship: Transfer *is a type of* Transaction.
