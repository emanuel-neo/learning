# RDD — Common Errors

## Starting from attributes

**Error:** *Pedido has id, date, status, items, total* — then wonder what it does.  
**Avoid:** State purpose first; attributes emerge from responsibilities.

## Concentrating everything in a Manager

**Error:** `PedidoManager`, `ReservaService`, `ConsultaController` absorbing all domain work.  
**Avoid:** If the name ends in Manager/Service/Handler and knows every other object, rediscipline duties to domain objects.

## Confusing collaborator with responsible party

Listing `Estoque` as collaborator does not mean `Pedido` outsources its purpose. Collaboration is **point help**, not abdication.

## Ignoring exception scenarios

Happy-path-only role-play yields fragile designs. Also walk: validation failure, unavailable collaborator, who handles failure.
