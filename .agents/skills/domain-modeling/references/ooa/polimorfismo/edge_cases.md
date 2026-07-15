# Polymorphism — Edge Cases

## Class explosion

One type per micro-variation makes the model bureaucratic. Prefer when variation is **stable and nameable** in the domain.

## Combinatorial variation

Type × country × channel → compose plug-in policies instead of subclassing everything.

## Frequently changing rules

Policy/Specification may fit better than a deep type hierarchy.

## Type defined by data

Selecting the type is an explicit step (factory/mapper); internal behavior remains polymorphic.
