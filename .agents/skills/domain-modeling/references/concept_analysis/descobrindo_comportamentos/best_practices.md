# Best Practices for Behaviors

1. **Name with imperative verbs** — `reserve()`, `release()`, `recalculate()`.
2. **Keep operations small and specific** — each behavior should perform one coherent action.
3. **Validate invariants inside behaviors** — if `amount` cannot be negative, reject it in `deposit()`.
4. **Command–Query Separation (CQS)** — a method either changes state *or* returns data; avoid both when possible.
5. **Raise domain events on relevant changes** — after `finalize()`, emit `OrderFinalizedEvent`.
6. **Document pre/post-conditions in ubiquitous language** — describe when and why the behavior is allowed.
