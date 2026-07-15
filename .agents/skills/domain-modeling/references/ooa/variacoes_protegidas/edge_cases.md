# Protected Variations — Edge Cases

## Unforeseen change

PV protects **predicted** change. If the business drops "reservation" entirely, that is domain refactoring — no interface saves it.

## Over-engineering: protect everything

Create interfaces only where there is **evidence** of instability (external integrations, rules experts already called volatile, shifting regulations).

## Unstable interface disguised as stable

If the contract changes every time an implementation changes, it only adds a layer — capture the abstract capability, not one vendor's shape.

## Domain variation vs technical variation

| Variation type | Adequate mechanism |
|---|---|
| **Business** meaning (Card vs Boleto with own rules) | Domain polymorphism (entities/VOs/policies) |
| **Infrastructure** (how it is done technically) | Stable interface + implementations (PV) |

## Multiple dimensions at once

Carrier × region × product type can explode. Sometimes one interface with context params is simpler; sometimes compose strategies. Judge real complexity.
