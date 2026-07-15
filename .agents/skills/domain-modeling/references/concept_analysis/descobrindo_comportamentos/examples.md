# Behavior Examples

## Bank Account

- `deposit(amount)` — increases balance, records the transaction.
- `withdraw(amount)` — reduces balance if limits allow.
- `transfer(destination, amount)` — moves funds between accounts (composite behavior).

## Store Order

- `addItem(product, quantity)` — adds a line to the order.
- `removeItem(product)` — removes an item when allowed.
- `finalize()` — state transition; no further changes accepted.

## Invoice

- `issue()` — generates number, calculates taxes, persists.
- `cancel()` — only if still within the legal deadline.
