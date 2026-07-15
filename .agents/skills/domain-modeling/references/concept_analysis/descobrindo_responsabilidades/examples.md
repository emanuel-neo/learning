# Discovering Responsibilities — Examples

## Library: `Loan`

| Technique | Result |
|---|---|
| Purpose | Without Loan, no record of who has which copy and for how long |
| Job title | Copy custody controller |
| Scenario | Checkout → Loan registers; due date passes → Loan marks overdue |
| Does / Does not | **Does:** control custody period. **Does not:** manage catalog (`Copy`), manage user (`User`), calculate fine *(often `Fine` or a policy)* |

**Responsibility:** Record and control the period a copy is in a user's custody.

## E-commerce: `Cart` vs `Order`

| | `Cart` | `Order` |
|---|---|---|
| Purpose | Temporary, reversible intent | Formalized, committed intent |
| Key event | Visitor leaves → cart may expire | Customer confirms → order is born |
| If removed | Browsing experience | Legal/financial record of sale |

- `Cart` → Maintain temporary product selection during browsing  
- `Order` → Represent and coordinate a confirmed purchase  

## Hospital: `Prescription`

| | |
|---|---|
| Purpose | Without it, medication is given without formal record |
| Does | Represent medical indication of drug, dose, duration |
| Does not | Administer drug (`Administration`), pharmacy stock (`Stock`), schedule visit (`Appointment`) |

**Responsibility:** Represent the formal indication of a medicinal treatment for a patient.

## Separating `Copy` and `Fine` (library)

- `Copy` (core): Represent and control availability of a specific physical copy.  
- `Fine` (peripheral): Represent the financial penalty from a loan returned late.  

Fines must not control availability; loans must not store fine amounts as their core purpose.
