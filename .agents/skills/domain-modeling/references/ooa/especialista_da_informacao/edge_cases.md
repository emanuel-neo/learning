# Information Expert — Edge Cases

## Information is spread

If one responsibility needs data from many places, stuffing it into one object may raise coupling. Consider:

- **Policies / Specifications** (reusable rules)
- **Domain Service** (operation naturally crosses concepts and belongs to none alone)

## Infrastructure dependency

External rates, APIs, file formats are not "domain information" inside an entity. The domain can express need (*convert currency*); access stays outside the core.

## Having data ≠ owning the responsibility

An object may hold a datum while another concept owns the rule semantically (e.g. credit limit may belong to `Conta`/`Cliente`, not `Pedido`).
