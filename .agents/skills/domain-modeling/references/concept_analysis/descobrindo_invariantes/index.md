# Discovering Invariants

## Definition

An **invariant** is a rule that must remain true for a concept to stay valid. It protects the model against impossible states, inconsistent decisions, and behaviors that break business logic.

Think of an invariant as:

> "This must always be true."

It is not merely a form validation. It is an essential domain rule.

## Examples of the Form

> A cancelled order cannot be shipped.

If the system allows shipping a cancelled order, the model accepted an invalid business situation.

> A completed enrollment must have a completion date.

If enrollment is marked completed without a date, the model contains a contradiction.

## How Invariants Emerge

Invariants often appear when you combine:

- concept;
- state;
- behavior;
- business rule;
- invalid consequence.

Central questions:

> "What can never happen to this concept?"

> "What must be true before and after an action?"

## Simple vs. Contextual Invariants

| Kind | Example |
|---|---|
| Simple (nearly always) | Order total cannot be negative |
| Contextual (depends on flow) | An order may only ship if payment was approved |

## Key Takeaways

- Invariants are rules that must remain true for the concept to stay valid.
- They protect the model from impossible or incoherent situations.
- A good invariant is specific, domain-linked, and testable with examples.
- Discover them by observing states, allowed/forbidden behaviors, and transitions.
- Central question: **"What can never be broken in this concept?"**
