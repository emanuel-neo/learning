# Low Coupling — Edge Cases

## Necessary (healthy) coupling

Dependencies toward **stable domain concepts** can be desirable. Reducing them with useless indirection harms clarity.

## Low coupling with low cohesion

Pushing duties into generic `Utils` / `Manager` "to decouple" often worsens the model — scattered, meaningless modules.

## Premature optimization

Many abstractions "to anticipate change" raise cognitive coupling and complexity without evidence of variation.
