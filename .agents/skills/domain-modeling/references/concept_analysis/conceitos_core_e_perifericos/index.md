# Core vs Peripheral Concepts

Not every glossary concept deserves the same analysis depth. **Core** concepts are why the system exists; **peripheral** concepts support them. Classification drives priority and report ordering (Core first).

## The flat-list problem

After Knowledge Crunching you may have dozens of terms that all "look important." Ask: *"If the system could do only one thing perfectly, what would it be?"* That points at the domain heart.

## Core concepts

A concept tends to be **core** when:

| Criterion | Guiding question |
|---|---|
| Business value | Does it represent what the business sells or delivers? |
| Differentiation | Is this where the company differs from competitors? |
| Complexity | Do the hardest/subtle rules live here? |
| Expert attention | Do experts spend more time debating it? |
| Scenario frequency | Does it appear in almost every important flow? |
| Risk | Do mistakes cause financial, legal, or reputational harm? |

Examples by domain: e-commerce — `Order`, `Cart`, `Payment`; library — `Loan`, `Copy`; hospital — `Appointment`, `Prescription`; bank — `Account`, `Transfer`.

## Peripheral concepts

A concept tends to be **peripheral** when:

| Criterion | Guiding question |
|---|---|
| Support | Exists mainly to serve a core concept? |
| Simplicity | Few rules, predictable behavior? |
| Commodity | Replaceable by a generic solution without losing differentiation? |
| Stability | Rarely changes or sparks expert debate? |
| Low risk | Errors inconvenient, rarely catastrophic? |

Examples: e-commerce — `Address`, `Category`, `Rating`; hospital — `EmergencyContact`, `BloodType`.

## Spectrum, not a binary box

```
PERIPHERAL ◄────────────────────────────► CORE
   lower analysis priority                highest priority
```

Middle concepts exist (e.g. `Coupon` may be core if promotions are the differentiator). Classification depends on **business context**, not universal rules.

## Three-circle test

For each concept ask:

1. Appears in **many** important business scenarios?
2. Has **complex** or high-consequence rules?
3. Do **experts** care strongly about it?

| Result | Classification |
|---|---|
| 2–3 yes | Core (or high-medium) |
| 0–1 yes | Peripheral (or low-medium) |
| Ambiguous | Medium — analyze after cores; report under the closer group with a short note |

## Analysis depth by classification

| Classification | Depth | Document |
|---|---|---|
| Core | Full | Five dimensions + scenarios + inter-concept constraints |
| Medium | Partial | Name, responsibility, main behaviors |
| Peripheral | Summary | Name, one-line responsibility, obvious constraints |

**Size is not importance:** a small `Order` can be core; a large `AuditLog` can be peripheral.

## Relation to later strategic DDD

Concept-level Core vs Peripheral anticipates subdomain Core Domain vs Supporting Domain at a larger scale. Same logic: invest where it matters.
