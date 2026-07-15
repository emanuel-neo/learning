# Core vs Peripheral — Examples

## Fashion e-commerce

| Concept | Classification | Rationale |
|---|---|---|
| `Order` | Core | Heart of the business; coordinates the purchase |
| `Item` | Core | Price, stock, promotion rules |
| `Payment` | Core | Financial risk; critical rules |
| `Return` | Core/Medium | Important in fashion (high return rate) |
| `Coupon` | Medium | Relevant unless promotions are the differentiator |
| `Shipping` | Medium | Needed; often outsourced |
| `Customer` | Medium | Important; often simpler CRUD |
| `Address` | Peripheral | Supports delivery; few own rules |
| `Category` | Peripheral | Catalog organization |
| `Size`, `Color` | Peripheral | Product attributes |
| `Rating` | Peripheral | Nice-to-have; low risk |

Start full analysis on `Order`, `Item`, `Payment`.

## Library

| Concept | Classification | Rationale |
|---|---|---|
| `Loan` | Core | Central flow; due dates, limits, overdue |
| `Copy` | Core | Availability is operational heart |
| `User` | Medium | Needed; simpler own rules |
| `Book` (work) | Medium | Catalog; stabler |
| `Fine` | Medium/Peripheral | Depends on fine complexity |
| `Category` | Peripheral | Collection organization |

## Classification surprise (freelancer marketplace)

Team assumed `FreelancerProfile` was core. Experts spent ~90% of time on `Contract`, `Escrow`, `Dispute`.

| Concept | Initial | Corrected |
|---|---|---|
| `FreelancerProfile` | Core | Medium — commodity |
| `Contract` | Medium | Core |
| `Escrow` | Medium | Core |
| `Dispute` | Peripheral | Core |

Classification comes from the domain, not technical intuition.

## Restaurant reservations (expert pains guide ranking)

Owner: *"What keeps me up is empty tables with a queue, and people who book and don't show."*

Typical cores: `Reservation`, `Table`, `Waitlist`, `NoShowOccurrence`. Medium: `Customer`, `Shift`. Peripheral: `Menu`, `DietaryPreference`, `OpeningHours`.
