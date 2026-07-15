# Best Practices — When to Split a Concept

1. **Document why you split** — note which signal motivated the decision. Prevents future debates and helps new team members.

2. **Validate with experts before consolidating** — present the new names: *"Does it make sense to separate Order from Shipment?"* Their reaction is the best test.

3. **Redistribute responsibilities, states, and invariants explicitly** — catalog each new concept with those elements.

4. **Define the relationship between the new concepts** — a split without a clear relation becomes two orphan concepts.

5. **Prefer splits that follow business language** — if the expert already says *"first payment, then shipment"*, the model should reflect that.

6. **Review periodically** — models evolve. A healthy concept today may need a split tomorrow when the domain grows.

7. **Ask "who suffers if I change this?"** — if different parts of the concept affect distinct stakeholders, it is a strong candidate for splitting.
