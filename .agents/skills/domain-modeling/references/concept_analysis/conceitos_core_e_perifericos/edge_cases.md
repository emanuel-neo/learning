# Core vs Peripheral — Edge Cases

## Peripheral that becomes core

`Notification` looks peripheral — until the domain is emergency communication. Reassess when the business changes.

## Core that looks simple

Order `Status` may look like a field. With many statuses and transition rules, deep analysis belongs on `Order` (or a dedicated status concept).

## Two competing cores

In an ERP, `Invoice` and `Order` can both be core. Do not force artificial hierarchy — document both as core and study their relationship.

## Core in one context, peripheral in another

`Customer` is core in a CRM, peripheral in a payment gateway (where `Transaction` is core). Same term, different contexts.

## Small glossary (< 10 concepts)

Still classify. Even eight concepts benefit from knowing where to start.

## Stuck in "medium"

Leave as medium and move on. Relationship analysis often clarifies importance later.
