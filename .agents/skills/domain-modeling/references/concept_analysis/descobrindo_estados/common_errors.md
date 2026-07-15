# Common Errors When Discovering States

- **Treating every attribute as state** — "color", "name", or "created at" are usually attributes, not states.
- **Overly technical states** — "saved to DB", "loaded", or "HTTP error" describe infrastructure, not the domain.
- **Ignoring implicit states** — if an expert says "this contract is not yet in force", there may be a "pending activation" state even if it was never formally named.
