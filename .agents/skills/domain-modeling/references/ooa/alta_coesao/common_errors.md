# High Cohesion — Common Errors

## Confusing cohesion with size

A small class can be poorly cohesive; a larger class can still be cohesive around one purpose.

## Generic "Utils" as organization

Usually a symptom of low cohesion (unrelated leftovers dumped together).

## Putting domain rules where it is convenient

e.g. Controllers absorbing business rules — behavior spreads, cohesion of the domain drops.
