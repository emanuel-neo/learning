# Relationship Edge Cases

## Implicit vs. Explicit Relation

Sometimes the business treats something as a relation, but it may be an attribute. Customer address: separate concept or part of `Customer`? If addresses have their own lifecycle (multiple, history), model a relation; if it is simple data, it may be an embedded value.

## Looks Like Composition, Is Not

`Employee` and `Department`: the employee belongs to the department, but **does not cease to exist** if the department is deactivated. That is association with cardinality, not composition.

## Circular Relations

`Order` depends on `Payment`, which references `Order`. Cycles exist in real domains. Document them, but avoid direct circular implementation — one side is usually the relationship "owner".

## Relations That Change Over Time

Today `Order` belongs to `Customer`. Tomorrow the business may allow transferring orders. Relationships evolve — record the current rule and mark uncertainties.

## Associative Concept (Link Concept)

When two concepts have a rich relation (own state, behavior, and invariants), the relation becomes a concept: `Enrollment`, `OrderItem`, `InvoiceLine`. Do not force everything into a plain arrow.
