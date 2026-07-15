# Discovering States

## Definition

A **state** is a significant condition a domain concept can be in during its lifecycle. Many business rules depend on it: an enrollment may be pending, active, or cancelled; an order may be open, paid, shipped, or delivered.

States explain why certain actions are allowed at some times and forbidden at others.

## Guiding Question

Instead of only asking:

> "What does this concept do?"

Ask:

> "Under which conditions can this concept exist?"

A state is not just any attribute. It must change the meaning of the concept or affect what can happen to it.

## When States Appear

States typically emerge when there are:

- changes over time;
- actions that only make sense under certain conditions;
- different rules depending on the situation;
- terms used by experts, such as "pending", "approved", "blocked", "expired".

A practical test:

> "Does knowing this change any business decision?"

If yes, it is likely a relevant state.

## Key Takeaways

- States describe significant conditions of a concept over time.
- They matter when they affect rules, permissions, behaviors, or business decisions.
- Not every attribute is a state. A state must change the operational meaning of the concept.
- Discover states by observing lifecycles, constraints, expert language, and behavioral differences.
