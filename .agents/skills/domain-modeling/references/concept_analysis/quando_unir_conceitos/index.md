# When to Merge Concepts

Merging concepts means **uniting** model parts that were split too far, that do not make sense alone, or that create artificial complexity without real clarity gains. It is **conscious simplification** — not "stuff everything into a blob."

Over-fragmented models also hurt ubiquitous language. When the expert says *"the order is late"* and the team must consult three concepts (`Order`, `OrderStatus`, `DeliveryDeadline`) to answer, the model works against the business.

**Central question:** Do two (or more) concepts in the model actually represent the same thing in the domain?

---

## Diagnostic question

> **If I delete one of these concepts, would the other still have a clear reason to exist?**

If no, you likely have **one concept** disguised as two.

A well-defined concept has **its own identity** in the domain — it exists because the business needs to talk about it independently. When two concepts **always appear together**, **always change together**, and **neither makes sense without the other**, be suspicious.

---

## Signals that it is time to merge

| Signal | What you observe | Example |
|---|---|---|
| **Always change together** | Changing one forces changing the other | `DeliveryAddress` and `BillingAddress` that never exist apart in the flow |
| **No identity in ubiquitous language** | Experts never use one of the names alone | Nobody talks about `OrderStatus` — they say *"the order is canceled"* |
| **Nanoconcept** | A concept has a single trivial responsibility | `OrderCreationDate` as a concept separate from `Order` |
| **Mirrored data** | Duplicated information between concepts that should be one | `Customer` and `CustomerPersonalData` always 1:1 |
| **Mandatory navigation** | To understand anything, you always jump between A and B | Viewing `Reservation` requires opening `ReservationDetails` 100% of the time |
| **Identical lifecycle** | Born, change, and die at exactly the same moment | `OrderItem` and `ItemPrice` created and destroyed with the item |
| **Indivisible responsibility** | The described responsibility clearly belongs to one | `Authentication` + `Credentials` that together mean "user login" |
| **Technical separation, not domain** | The split came from a code pattern, not a business rule | Separating `Entity` and `DTO` as domain concepts |

---

## Mental process of merging

Merging is not "delete names":

1. **Identify discomfort** — excessive navigation, names nobody uses
2. **Map what each concept does today** — responsibilities, states, invariants
3. **Check co-change** — do they change together? born together? die together?
4. **Validate with ubiquitous language** — does the expert recognize the unified name?
5. **Choose the surviving concept** — prefer the name the domain already uses
6. **Redistribute invariants and relationships** — all rules live in the unified concept
7. **Validate with experts** — is the model simpler **and** more faithful?

---

## When **not** to merge (even if it looks redundant)

| Situation | Why keep separate |
|---|---|
| **Different lifecycles** | `Student` and `Enrollment` — the student exists before and after enrollment |
| **Independent invariants** | Rules that change for distinct reasons |
| **Different decision owners** | Distinct teams or stakeholders own each part |
| **Reuse across different contexts** | `Address` used in registration, delivery, and billing with distinct rules |
| **Aggregate or context boundaries** | Concepts in different bounded contexts |
| **Real variation in the domain** | Sometimes A and B exist separately — merging would hide that variation |

**Golden rule:**

> **Merge when the separation adds complexity without adding business meaning.**

---

## Key takeaways

- **Merge** unites concepts that were over-split or lack independent identity in the domain.
- **Main signals:** co-change, nanoconcepts, mirrored 1:1 data, names absent from ubiquitous language, always-mandatory navigation.
- **Do not merge** when there are distinct lifecycles, invariants, or stakeholders — or when separation reflects real business variation.
- Split and merge are complementary tools: the goal is a model that is **more faithful and simpler**, not larger or smaller by default.
