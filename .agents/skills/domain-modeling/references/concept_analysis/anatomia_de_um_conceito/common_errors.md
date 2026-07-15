# Anatomy of a Concept — Common Errors

## Listing UI fields as state

**Error:** Copy spreadsheet columns or form fields as concept state.  
**Problem:** Screens show what is convenient to display, not what the domain must hold.  
**Avoid:** Ask what must remain if everything else were lost for the business to keep working.

## Confusing responsibility with behavior

**Error:** "Responsibility: confirm orders."  
**Problem:** Confirm is a behavior.  
**Avoid:** Responsibility uses purpose (*represent purchase intent*); behavior uses verbs (*confirm, cancel*).

## Ignoring implicit constraints

**Error:** Document state and behaviors but skip constraints because they seem obvious.  
**Problem:** Obvious to you may be wrong or invisible to others.  
**Avoid:** For each behavior ask *"What if someone tries X?"* — "cannot" reveals a constraint.

## Analyzing before validating

**Error:** Deep anatomy on concepts not yet refined/validated.  
**Problem:** Effort on something that may be discarded or renamed.  
**Avoid:** Full anatomy on validated concepts; draft-level for fresh candidates.

## Same depth for every concept

**Error:** Same time on `Order` (core) and `ButtonColor` (peripheral).  
**Problem:** Wasted energy.  
**Avoid:** Prioritize with Core vs Peripheral classification.
