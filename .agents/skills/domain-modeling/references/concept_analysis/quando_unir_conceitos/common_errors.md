# Common Errors — When to Merge Concepts

| Error | Why it happens | How to avoid |
|---|---|---|
| **Merge out of modeling laziness** | "It's easier to have one giant `Order`" | Merge ≠ inflate. Each merge should reduce complexity, not hide problems |
| **Merge concepts with distinct lifecycles** | Confusing "always together today" with "always together in the domain" | Ask about birth, change, and end of each part |
| **Ignore ubiquitous language** | Choosing a technical name over the expert's term | The surviving concept must be what the domain already uses |
| **Merge across contexts** | Joining models from integrated systems | Respect bounded contexts; use ACL when needed |
| **Confuse merge with aggregate** | Thinking everything inside an aggregate is "one concept" | Aggregate is a consistency boundary; concept is a unit of meaning |
| **React to the previous split lesson** | Over-split before, now want to merge everything | Split and merge are complementary tools, not a pendulum |
