# Pure Fabrication (GRASP)

When **no domain concept** should receive a responsibility:

> **Assign a cohesive set of responsibilities to an artificial class that does not represent a domain concept, to keep Low Coupling, High Cohesion, or reuse.**

**Artificial** = designed by the modeler for a design problem; **did not come** from expert interviews.

## Tension with Information Expert

Information Expert is the **default**. Pure Fabrication is the **conscious exception** when following Expert would hurt cohesion or coupling.

| Situation | Information Expert | Pure Fabrication |
|---|---|---|
| Calculate order total | `Pedido` | Keep in domain |
| Persist order | `Pedido.save()`? | `PedidoRepositorio` |
| Generate PDF statement | `Conta` generates PDF? | `ExtratoPdfGerador` |
| Entity → API DTO | `Produto.toJson()`? | `ProdutoMapper` |

## Signals that fabrication is needed

1. Responsibility is **technical**, not business (persist, serialize, format, email, log)
2. Putting it in the domain would break **High Cohesion**
3. Putting it in the domain would break **Low Coupling** (external libs)
4. Expert would **never use that name**
5. Duty serves **multiple** concepts (generic repository/mapper)

## Mental process

```
1. Identify responsibility
2. Would a domain concept own it? (Information Expert)
3. Yes → place in domain
4. No (hurts cohesion/coupling) → fabricate artificial class
5. Name by technical responsibility — do not force domain vocabulary
```
