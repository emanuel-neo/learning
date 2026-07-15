# Common Errors When Discovering Relationships

- **Modeling only top-level concepts** — listing `Customer`, `Order`, `Product` without links leaves the model useless for implementation. Always draw the connections.
- **Assuming composition where there is only association** — treating `Employee` as part of `Company` when it is association yields wrong rules (e.g. deleting a company should not delete employee history).
- **Ignoring cardinality** — saying "Order has Items" without "how many?" leaves invariants ambiguous. Always specify 0..*, 1..*, etc.
- **Default bidirectional navigation** — making every concept know every other "because it might be useful" inflates the model. Model navigation the business needs now.
- **Forgetting the verb** — an arrow without a verb (`A → B`) is ambiguous. "A contains B" and "A references B" have different meanings and invariants.
- **Confusing technical dependency with domain relation** — `Order` using an `OrderRepository` is infrastructure, not a domain relationship. Focus on relations a **business expert** would recognize.
