# Anatomy of a Concept — Examples

## Meeting room reservation

Expert: *"A reservation guarantees the room is occupied in that time slot."*

| Dimension | Analysis |
|---|---|
| Name | Reservation |
| Responsibility | Guarantee unavailability of a room for a period for a requester |
| Behaviors | create, confirm, cancel, expire |
| State | room, requester, start, end, status |
| Constraints | end > start; no two confirmed reservations for the same room overlapping; cancel only if status allows |

"Room" appears in state, but Responsibility is about the *unavailability period*, not managing the room itself.

## Discount coupon

| Dimension | Analysis |
|---|---|
| Name | Coupon |
| Responsibility | Represent a discount applicable to a purchase under defined conditions |
| Behaviors | apply, invalidate |
| State | code, percent or fixed amount, validity, remaining uses, status |
| Constraints | cannot apply after expiry; cannot exceed use limit; discount cannot exceed order total |

`apply` may change state (remaining uses) and affect another concept (`Order`) — foreshadows relationships.

## Patient chart (hospital)

| Dimension | Analysis |
|---|---|
| Name | Patient Chart |
| Responsibility | Keep the central clinical record of a patient over time |
| Behaviors | register visit, add allergy, update emergency contact |
| State | identity, allergies, visit history, emergency contact |
| Constraints | identity immutable after creation; known allergies not removed without clinical justification |

Constraints may come from regulation, not only "obvious" logic.

## Integrated sketch: Loan (library)

| Dimension | Analysis |
|---|---|
| Name | Loan |
| Responsibility | Record and control the period an item copy is with a user, from checkout to return/closure |
| Behaviors | register, return, mark overdue; `[?]` renew, cancel, register loss/damage |
| State | user, copy, checkout date, due date, status; `[?]` actual return date |
| Constraints | return only if not already returned; due date after checkout; overdue only when past due and not returned; inter-concept: max N active loans per user |
