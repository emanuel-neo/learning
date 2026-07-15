# RDD — Edge Cases

## Orphan responsibility

An action appears in role-play but no domain object should own it (e.g. *send confirmation email*). Do not force it onto a domain concept. Prefer Pure Fabrication or a domain event consumed by infrastructure.

## Disputed responsibility

Two objects want the same duty (e.g. both `Pedido` and `Pagamento` want *calculate discount*). Signal of fuzzy boundaries. Ask who has the needed information; if both, introduce a third concept (`PoliticaDeDesconto`).

## Scenario reveals a missing class

Several objects need the same information nobody holds (e.g. total weight). Create a concept or assign to who already has the data (Information Expert).

## Circular scenario

A asks B, B asks C, C asks A. Usually misplaced responsibilities or a higher-level coordinator missing.
