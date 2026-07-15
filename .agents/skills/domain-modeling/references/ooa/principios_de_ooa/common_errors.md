# Principles of OOA — Common Errors

## Mechanical concept → class mapping

**Error:** One class per noun from the interview without responsibility/behavior analysis.  
**Problem:** Dozens of anemic classes.  
**Avoid:** Apply Module 3 heuristics first; map only analyzed concepts.

## Logic in Manager / Service bags

**Error:** `PedidoManager.criarPedido()`, `cancelarPedido()`, `calcularTotal()`.  
**Problem:** `Pedido` is a data bag; domain logic lives outside.  
**Avoid:** Put behavior on the domain object that owns the information.

## Modeling the database, not the domain

**Error:** Classes that mirror existing tables (e.g. `HistoricoStatusPedido` because `tb_pedido_status_hist` exists).  
**Problem:** Persistence shapes distort the model.  
**Avoid:** Model behavior first; design persistence later.

## Ignoring collaborations

**Error:** Classes with attributes and methods but no *who calls whom*.  
**Problem:** Hidden dependencies appear only in code.  
**Avoid:** Document collaborations explicitly (CRC, sequence sketches).

## Technical names instead of ubiquitous language

**Error:** `PedidoDTO`, `PedidoEntity`, `PedidoDAO`, `PedidoBO` in the domain layer.  
**Avoid:** `Pedido` in the domain; separate infrastructure layers for persistence/transfer shapes.
