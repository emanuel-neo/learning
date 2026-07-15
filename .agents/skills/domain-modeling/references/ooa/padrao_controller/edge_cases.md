# Controller — Edge Cases

## Long transactional flow

Controller coordinates; compensation/sagas are separate models. Do not grow a 200-line script Controller.

## Multiple entry points

REST, CLI, and queue may all trigger the same use case. Same use-case Controller; different input adapters.

## Many repositories on one Controller

Use case may be too large — split sub-cases or revisit aggregate boundaries.

## Domain calling Controller

Wrong direction. Arrow always **Controller → domain**. Domain never depends on Controller.

## Temporary session state

`SessaoDeCompra` may hold cart items before becoming `Pedido`. Session Controller manages transient state; on confirm, domain Creator creates the Pedido.
