# Common Errors When Discovering Behaviors

- **Anemic model** — entities with only getters/setters; logic moved to services or controllers. Breaks encapsulation.
- **God object** — one class holds all system behaviors, breaking cohesion and Single Responsibility.
- **Behavior duplication** — implementing `cancel()` on both Order and Invoice when the rule is the same; prefer a shared policy or service.
- **Boolean flag parameters** — `cancel(byCustomer)` pollutes the call site; prefer distinct methods or strategies.
- **Behavior in the wrong place** — `Order` calculates tax when tax depends on external fiscal rules; better as a Service or a `Tax` concept.
