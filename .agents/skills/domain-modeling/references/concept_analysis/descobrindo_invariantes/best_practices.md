# Best Practices for Invariants

## Write in Ubiquitous Language

Prefer:

> "A confirmed reservation must have a responsible guest."

Avoid:

> "Reservation object must have the responsible field filled."

## Relate Invariants to States

For each discovered state, ask:

- What is mandatory in this state?
- What is forbidden in this state?
- Which transition cannot happen?
- What information must exist?
- Which behavior must be blocked?

## Separate Global from State-Specific

| Scope | Example |
|---|---|
| Global | An Order cannot have a negative total |
| State-specific | A delivered Order cannot be cancelled directly, except through a return process |

## Validate with Concrete Expert Questions

Instead of "Is this an invariant?", ask:

> "Can a shipped order exist without approved payment?"

The answer usually reveals the real rule.
