# Polymorphism (GRASP)

Practical OOA/DDD meaning:

> **Choose behavior by object type (shared contract), not by a central if/switch inspecting data.**

Instead of a coordinator deciding every case, each case becomes an object with the **same contract**; the runtime (or selection at the edge) picks the type.

## Where it appears

- **By type:** card vs boleto payment; express vs normal delivery
- **By policy:** discount depending on customer profile
- **By state:** draft order accepts operations paid order does not

## Benefits

| Benefit | Effect |
|---|---|
| Extensibility | Add a case without editing a central switch |
| Locality | Rules live near the concept that owns them |
| Testability | Each case is an isolated unit |
| Ubiquitous language | Named variations become model vocabulary when real in the domain |

## Mental pattern

- **With conditionals:** one coordinator branches for each case
- **With polymorphism:** same message, different responders; decision of *which type* sits at the edge (use case/factory) or in an explicit strategy catalog
