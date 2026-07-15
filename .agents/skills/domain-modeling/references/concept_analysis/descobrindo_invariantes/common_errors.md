# Common Errors When Discovering Invariants

## Technical Validation vs. Domain Invariant

| Technical | Domain |
|---|---|
| The `email` field must have a valid format | A Professor cannot approve their own promotion request |

The first may matter, but is not necessarily a core domain invariant. The second ties to authority, conflict of interest, and process.

## Vague Invariants

Weak:

> The order must be correct.

Better:

> A finalized order must have at least one item, a delivery address, and a valid payment method.

## Forgetting Transition Protection

It is not enough to say a shipped Order is valid. Also ask:

> "What must be true to change from paid to shipped?"

Invariants must be protected during state changes, not only as static labels.
