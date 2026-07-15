# Information Expert (GRASP)

Heuristic for deciding **where** to place a responsibility:

> **Assign a responsibility to the class/object that has the information needed to fulfill it.**

"Has the information" means:

- **Owns** the data (state), or
- Has **direct access** to collaborators who own it, or
- Is the **natural place** where the rule stays cohesive (the rule is *about* that concept)

First choice for cohesion, expressiveness, and fewer "peeking" dependencies — not a blind "put everything next to data" rule.

## How to apply

1. Take a responsibility (e.g. *calculate order total*).
2. List information it needs (items, prices, discounts, taxes).
3. See who already holds most of that information **in the domain**.
4. Place the responsibility there — then evaluate exceptions (domain service, policy, etc.).

## Goal of the heuristic

| Quality | How Expert helps |
|---|---|
| Cohesion | Related duties stay together |
| Expressiveness | Rules live where Ubiquitous Language expects them |
| Lower coupling | Fewer objects inspect others' internals |
| Invariants | Protected near the object they guard |
