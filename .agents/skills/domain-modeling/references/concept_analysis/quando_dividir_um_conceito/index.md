# When to Split a Concept

Splitting a concept means **decomposing** something that grew too large, became confusing, or mixes concerns that should be separate. Unlike inventing concepts from scratch, you already have a model and notice it is not working well.

Bloated concepts produce models that are hard to understand, test, and evolve. When one concept accumulates too many responsibilities, conflicting invariants, or different lifecycles, teams fear changing the code and the ubiquitous language fragments (*"it depends on the context in which you talk about Order..."*).

**Central question:** Is this still one concept — or should it already be two (or more)?

---

## Diagnostic question

> **If I remove half of this concept's responsibilities, would the other half still make sense on its own?**

If yes, you likely have **two concepts** disguised as one.

A well-defined concept has **one clear reason to exist** in the domain. If you cannot explain it in one sentence without *"and also..."*, be suspicious.

---

## Signals that it is time to split

| Signal | What you observe | Example |
|---|---|---|
| **Too many responsibilities** | The concept appears in every domain conversation | `Account` that manages balance, login, preferences, and billing |
| **Conflicting invariants** | Rules apply to different parts of the concept | `Order` with logistics rules and financial rules that change independently |
| **Different lifecycles** | Parts are born, change, and die at different rhythms | `Enrollment` mixing permanent student data with temporary class data |
| **Multiple decision owners** | Different stakeholders fight over the same concept | `Product` owned by catalog and by pricing |
| **Incompatible states** | The concept needs separate state machines | `Reservation` that is both "awaiting payment" and "being prepared in the kitchen" |
| **Change at different rates** | One part changes weekly; another once a year | `Contract` with stable legal clauses and volatile commercial terms |
| **Ambiguous name in ubiquitous language** | Experts use the same term for different things | *"The order was shipped"* (logistics) vs *"The order was paid"* (finance) |
| **Excessive relationships** | The concept connects to almost everything | `User` linked to orders, payments, addresses, permissions, notifications... |

---

## Mental process of splitting

Splitting is not "break for the sake of breaking":

1. **Identify discomfort** — ambiguous name, confusing rule, fear of change
2. **Map responsibilities** — list everything the concept does today
3. **Group by cohesion** — what changes together? what belongs together?
4. **Name the new concepts** — use ubiquitous language, not technical names
5. **Redistribute invariants** — each concept carries its own rules
6. **Define relationships** — how the new concepts connect
7. **Validate with experts** — do the new names make sense?

---

## Common split strategies

### By lifecycle

Parts of the concept are born, evolve, and end at different times.

> `Order` → `Order` (purchase intent) + `Shipment` (logistics) + `Invoice` (finance)

### By responsibility

The concept accumulates roles that can be described separately.

> `Account` → `AccessAccount` (authentication) + `FinancialAccount` (balance and transactions)

### By invariant

Groups of rules do not mix — violating one does not affect the other.

> `Reservation` → `Reservation` (availability and deadline) + `ReservationPayment` (amounts and confirmation)

### By role in the process

The same "physical object" passes through phases with distinct rules.

> `Request` → `Request` (initial data) + `Analysis` (evaluation) + `Approval` (decision)

### By language context

Experts from different areas use the same term with distinct meanings (anticipating bounded contexts).

> `Customer` in **Sales** vs `Customer` in **Support**

---

## Cohesion test (after proposing a split)

1. **Internal cohesion** — does everything inside each new concept change for the same reason?
2. **External coupling** — do the new concepts relate in a clear, minimal way?
3. **Ubiquitous language** — do experts recognize the new names without translation?

If any answer is no, revise the cut — it may be in the wrong place.

---

## Key takeaways

- Split when a concept has accumulated incompatible responsibilities, invariants, or lifecycles.
- Main signals: too many responsibilities, conflicting invariants, distinct lifecycles, multiple owners, ambiguous names, excessive relationships.
- Strategies: by lifecycle, responsibility, invariant group, process role, or language context.
- Validate internal cohesion, external coupling, and recognition in ubiquitous language.
- Not every large concept must be split — cohesive complexity differs from accidental complexity.
