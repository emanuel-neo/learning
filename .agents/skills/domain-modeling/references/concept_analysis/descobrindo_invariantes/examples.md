# Invariant Examples

## Order

| Invariant | Why it matters |
|---|---|
| An Order must have at least one item before being finalized | Prevents empty checkout |
| A cancelled Order cannot be shipped | Protects the logistics flow |
| A shipped Order cannot have its items changed | Prevents divergence between purchase and delivery |
| Order total cannot be negative | Maintains financial consistency |

## Enrollment

| Invariant | Why it matters |
|---|---|
| An active Enrollment must be associated with a student | No enrollment without a student |
| A completed Enrollment must have a completion date | The state needs evidence |
| A cancelled Enrollment must not allow new assessments | The link was closed |
| A student cannot have two active enrollments in the same course (if the domain forbids it) | Avoids duplicate links |

## Invoice

| Invariant | Why it matters |
|---|---|
| A paid Invoice must have a payment date | Payment must be traceable |
| A cancelled Invoice cannot be collected | Prevents improper collection |
| Amount paid cannot exceed amount due, unless an explicit credit rule exists | Protects financial consistency |
| An overdue Invoice must have a due date earlier than the current date | Avoids incoherent state |
