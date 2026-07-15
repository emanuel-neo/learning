# Examples — When to Split a Concept

## Example 1 — Bloated `Order`

**Initial situation:** a single `Order` mixing everything.

```
Order
├── items
├── delivery address
├── payment status
├── shipping status
├── discount coupon
├── invoice
└── tracking history
```

**Split signals:**

- Payment and shipping have independent lifecycles (paid but not shipped; shipped but refund pending).
- Different teams own each part.
- Distinct invariants: *"paid order cannot be canceled without refund"* vs *"shipped order cannot have address changed"*.

**Proposed split:**

```
Order ──contains──▶ OrderItem
   │
   ├── generates ──▶ Payment
   │
   └── generates ──▶ Shipment
```

Each concept now has its own responsibilities, states, and invariants.

---

## Example 2 — Overly generic `User`

**Initial situation:**

```
User
├── email and password
├── profile (name, photo)
├── delivery addresses
├── order history
└── notification preferences
```

**Split signals:**

- Authentication changes for security requirements; profile changes for user preference.
- Addresses belong to the delivery context, not login.

**Proposed split:**

```
AccessAccount (email, password, authentication)
UserProfile (name, photo, preferences)
Customer (addresses, order history)
```

`AccessAccount` and `Customer` may relate, but need not be the same concept.

---

## Example 3 — When **not** to split (yet)

`OrderItem` with quantity, unit price, and subtotal.

- All responsibilities revolve around **one item inside an order**.
- States and invariants are cohesive: *"subtotal = quantity × price"*.
- No stakeholder disputes the concept.

**Conclusion:** do not split. High cohesion = healthy concept.
