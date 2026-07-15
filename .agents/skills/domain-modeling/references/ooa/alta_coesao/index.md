# High Cohesion (GRASP)

**Cohesion** is how well the parts of something fit together under a clear purpose.

| Level | Meaning |
|---|---|
| **High cohesion** | Class/module has a well-defined goal; operations strongly relate to that goal |
| **Low cohesion** | "Dump" of unrelated duties; many unrelated reasons to change |

## Practical heuristics

- If you describe a class with too many **"and"**s (*does A and B and C…*), cohesion is likely low.
- If a class has **many different reasons to change**, cohesion is likely low.

## Why it matters in domain modeling

- Rules and behaviors stay near the state they protect
- The model stays expressive (domain "speaks" through design)
- Business change tends to hit fewer places

## Group by reason for change

Things that change for different reasons (domain vs notification vs payment gateway) should usually be separated — without creating micro-classes for sport.
