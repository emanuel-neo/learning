# Anatomy of a Concept — Edge Cases

## Concept with no apparent behavior

Passive concepts like `Address` or `CPF` may have state but few/no behaviors. Document: *"no significant behaviors; value defined by attributes"* — often a Value Object candidate later. Not an error by itself.

## Concept with many behaviors

Fifteen behaviors on one concept may signal a need to **split**. Example: `Account` with deposit, loan, card, and investment behaviors often hides multiple concepts.

## Constraints that depend on another concept

Internal: `Order` cannot confirm without items. Inter-concept: *"customer must have approved credit to confirm orders above X"* involves `Customer`/`Credit`. Document both; mark inter-concept for relationship analysis.

## State that changes without a user-initiated behavior

Time/external events may change state (reservation expires). Still belong as behaviors of the concept even if triggered externally.

## Same name, different things

If "account" means bank account for finance and user account for support, analyze **separately** — foreshadows Bounded Contexts.
