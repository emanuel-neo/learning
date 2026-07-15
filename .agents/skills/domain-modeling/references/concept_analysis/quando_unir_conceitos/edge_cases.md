# Edge Cases — When to Merge Concepts

## When merge hides real variation

Sometimes two concepts look 1:1 **today**, but the domain anticipates they may diverge **tomorrow**.

> `Order` and `Invoice` may be 1:1 in an MVP, but in some B2B flows one invoice may group several orders.

Merging too early can **lock** the model. Ask: *"Does the expert already describe scenarios where these concepts separate?"* If yes, keep them separate even if they are 1:1 today.

## Value object vs. separate concept

`Period` (check-in/check-out) can be a **value object** inside `Reservation` without becoming a catalog concept. Merging does not always mean "one single block" — sometimes it means **demoting** from concept to attribute or VO.

## Partial merge

Not every merge is total. You may merge `CustomerPersonalData` into `Customer`, but keep `DeliveryAddress` separate if addresses have their own lifecycle (several per customer, history, etc.).

## Homonymous concepts in different contexts

`Account` in a financial context and `Account` in an authentication context **must not** be merged just because the name matches. They are different concepts in different bounded contexts — merging here would be an error.
