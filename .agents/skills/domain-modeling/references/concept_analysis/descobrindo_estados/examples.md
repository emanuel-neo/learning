# State Examples

## Order

Possible states:

- draft
- awaiting payment
- paid
- shipped
- delivered
- cancelled

Each state changes allowed behaviors. A delivered order should not return to "awaiting payment". A cancelled order should not be shipped.

## Enrollment

Possible states:

- requested
- active
- suspended
- completed
- cancelled

An active enrollment grants course access. A suspended enrollment may keep the link but block activities. Completed marks the end of the cycle.

## Invoice

Possible states:

- open
- overdue
- paid
- disputed
- cancelled

State influences collection, late fees, notifications, and change permissions.
