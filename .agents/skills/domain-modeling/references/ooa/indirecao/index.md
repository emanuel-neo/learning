# Indirection (GRASP)

> **When two objects must collaborate but should not know each other directly, introduce an intermediary between them.**

**Intermediary** sits in the middle and absorbs what would have been a direct dependency.

## How it relates to other GRASP patterns

| Heuristic | Question | Focus |
|---|---|---|
| **Low Coupling** | How to reduce dependencies? | Goal |
| **Pure Fabrication** | Who receives this technical duty? | Create artificial class |
| **Indirection** | How to connect without direct dependency? | Introduce intermediary |
| **Controller** | Who coordinates the flow? | Use-case orchestration |

Indirection is often the **mechanism** that achieves Low Coupling. Pure Fabrication creates the concrete helper; Indirection creates the **stable access point** to it.

## Common forms

### 1. Interface (contract)

Most used in domain modeling:

```
Controller → ReservaRepositorio (interface)
                △
         ReservaRepositorioJdbc (fabricated concrete)
```

### 2. Mediator object

Complex interaction between domain concepts: `Pedido → CalculadorDeFrete → Transportadora`.

### 3. Adapter

External system interface incompatible with the model: `Domain → PaymentAdapter → External Gateway API`.

## When to apply

1. Dependency on unstable concrete implementation (DB, external API, filesystem)
2. Need to vary implementations (SMTP vs third-party email; card vs PIX)
3. Two objects couple too tightly on internals
4. Tests need substitutes (in-memory repositories)
5. Wrong dependency direction (domain depending on infrastructure)

## When not to apply

- Stable domain collaborations (`Pedido` and `ItemPedido`)
- Implementation will not change and isolation is unnecessary
- Intermediary only forwards with no decoupling value

## Mental process

```
1. Spot direct dependency A → B
2. Must A know B concretely?
3. If no: define contract describing what A needs; B implements; A depends on contract
4. If B is technical → Pure Fabrication implements contract
5. Inject implementation from outside (do not new concrete in domain)
```
