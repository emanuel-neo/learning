# Analysis Heuristics

**Analysis heuristics** are practical rules that speed up decisions about concepts. They do not replace deep analysis; they indicate *when* to go deeper and *where* to look first.

In domain discovery sessions, time is limited and information arrives messy. Well-applied heuristics avoid two extremes: analysis paralysis and shallow models that miss important nuances.

Useful in expert interviews, Event Storming workshops, model reviews, and design refactorings — whenever you must decide quickly whether something is a concept, how to name it, or whether it should be split.

---

## What is a heuristic?

A heuristic is an **experience-based practical rule**, not a mathematical law. It points to a probable direction but can fail in specific cases. Heuristics work best as **attention filters**: "does this deserve investigation?" — not as definitive answers.

Think of them as modeling traffic signs: they do not say exactly what to do, but they warn about situations that usually need care.

---

## Heuristic categories

### Group 1 — Identification heuristics

*How to recognize that something is (or is not) a concept?*

| Heuristic | Guiding question |
|---|---|
| **Verb in the domain** | Do experts use verbs to describe this? ("approve order", "reserve seat") → likely a concept with behavior |
| **Noun with lifecycle** | Is it born, change state, and possibly end? → strong concept candidate |
| **"Who?" question** | When asking "who does X in the business?", is the answer a specific person/role? → the role or the entity it manipulates may be a concept |
| **Appears in natural glossary** | Do experts use the term consistently without explaining it? → already part of ubiquitous language |

**Intuition:** if the term appears in complete everyday business sentences ("the order was canceled because payment expired"), it is probably a real concept — not just a database field.

### Group 2 — Responsibility heuristics

*Does the concept have a clear "owner" of its rules?*

| Heuristic | Signal |
|---|---|
| **Single responsibility** | If you cannot finish "X is responsible for..." in one line, the concept is probably overloaded |
| **Expert test** | Ask the expert: "If this rule breaks, who is to blame in the business?" The answer points to the right concept |
| **Orphan rule** | A rule that clearly belongs to no concept → candidate for a **domain service**, or a missing concept |
| **Data without owner** | An attribute nobody knows who updates → poorly defined responsibility or poorly bounded concept |

### Group 3 — Boundary heuristics (split/merge)

*When to separate or unite?*

| Heuristic | Direction |
|---|---|
| **Change together?** | If A and B always change at the same time for the same reasons → consider **merge** |
| **Change independently?** | If A can change without B and vice versa → consider **split** |
| **Different invariants** | Concepts with rules that must always hold in distinct ways → probably should be separate |
| **Independent states** | If A can be "approved" while B is "pending" → they are distinct concepts |
| **Different questions** | If you ask completely different questions about A and B → they are probably distinct concepts |
| **Same question, conflicting answers** | If two "concepts" answer the same question differently → probably the same concept with different names (**merge**) |

### Group 4 — Relationship heuristics

*How do concepts connect?*

| Heuristic | Application |
|---|---|
| **Natural navigation** | "Given an Order, what do you want to know first?" → defines navigation and cardinality |
| **Source of truth** | In a relationship, who is the authoritative source of information? → defines direction and ownership |
| **Creation dependency** | If B cannot exist without A → composition or strong aggregation |
| **Weak reference** | If B can exist and be referenced by many A's without affecting its lifecycle → simple association |

### Group 5 — Prioritization heuristics

*Not every concept deserves the same effort now.*

| Heuristic | Criterion |
|---|---|
| **Golden rule** | Focus deep analysis on **core** concepts — those that differentiate the business |
| **Pain test** | Where does the business lose money, time, or quality when something goes wrong? → prioritize that concept |
| **Change test** | Concepts that change often or have complex rules deserve more modeling attention |
| **Stable peripheral** | Peripheral concepts with simple, stable rules can have lighter modeling |

---

## Practical flow during discovery

```text
Term appears in conversation
        ↓
[Identification heuristic] → Is it a concept?
        ↓ yes
[Prioritization heuristic] → Is it core? → deep analysis
        ↓
[Responsibility heuristic] → Who owns it?
        ↓
[Boundary heuristic] → One or several concepts?
        ↓
[Relationship heuristic] → How does it connect?
        ↓
Validate with expert
```

Heuristics **do not eliminate** expert validation — they direct *where* and *how* to ask.

---

## Key takeaways

- Heuristics are practical shortcuts that speed decisions without replacing expert validation.
- They work best as attention filters and hypothesis generators.
- Prioritize deep analysis on core concepts.
- Combine heuristics for higher reliability.
- Always validate with experts and document decisions.
