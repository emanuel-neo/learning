# Behavior Edge Cases

1. **State-conditional behaviors** — `withdraw()` is valid only if the account is active.
2. **Value-returning behaviors** — `calculateTotal()` is a pure query with no side effects.
3. **Shared behaviors across concepts** — if two classes need the same logic, consider a **Domain Service** (do not force a behavior onto a concept that lacks the required data).
4. **Context-dependent behaviors** — different rules by jurisdiction, currency, or customer profile.
5. **Asynchronous behaviors** — `confirmPayment()` that triggers future events (eventual consistency, compensations).
