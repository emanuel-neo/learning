# State Edge Cases

## Type vs. State

Some values look like states but are only classifications.

Example: "individual customer" vs. "corporate customer" may be a **type**, not a state, because it does not necessarily represent a lifecycle phase.

## Event vs. State

Do not confuse state with event:

- "Payment received" is an **event** (something that happened).
- "Paid" is the resulting **state**.

## Temporary / Technical States

Temporary states such as "processing", "under review", or "synchronizing" may matter — but only include them in the model if they have real domain meaning, not merely technical significance.
