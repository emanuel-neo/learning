# Discovering Responsibilities — Edge Cases

## Shared-looking concern

*"Both Order and Stock must ensure the sale is possible."*  
Primary responsibility belongs to one: Stock guarantees availability; Order **consults** Stock before confirming. Order's job is *coordinate*, not *control stock*. Same primary responsibility on two concepts = modeling error.

## Responsibility vs policy

`Loan` knows it is overdue (state). *How much to charge* may be a Policy / Domain Service later. Discovery assigns ownership of concerns, not every calculation inside the concept.

## Technical artifact, not domain concept

`OrderDTO`, logs, caches have no domain responsibility. If it only exists for architecture, keep it out of the domain model.

## Same name, different contexts

| Context | `Product` responsibility |
|---|---|
| Own store | Represent an item in the store catalog |
| Marketplace | Represent a specific seller's offer |

Document responsibility **in the context being modeled**.
