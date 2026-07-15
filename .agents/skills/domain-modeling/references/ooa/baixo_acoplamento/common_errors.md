# Low Coupling — Common Errors

## Many interfaces "for low coupling"

Abstraction without a clear reason is noise.

## Spreading the same business rule

Multiple places applying the same rule create invisible dependency.

## Introducing a God object

One central object that knows everything "reduces" peer dependencies but creates giant coupling to itself.

## Ignoring dependency direction

Depending on unstable details is more expensive than depending on stable concepts/contracts.
