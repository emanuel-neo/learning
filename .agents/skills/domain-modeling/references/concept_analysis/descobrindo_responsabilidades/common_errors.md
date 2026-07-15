# Discovering Responsibilities — Common Errors

## Confusing responsibility with behavior

**Error:** "Responsibility: confirm, cancel, and calculate total."  
**Fix:** Those are behaviors. Responsibility: *"Represent and coordinate purchase intent."*

## Dumping everything onto the central concept

**Error:** `Order` owns items, shipping, payment, stock, invoice, loyalty.  
**Problem:** God object dressed as domain.  
**Fix:** Coordinate vs own — each concern has a home.

## Copying legacy system jobs

**Error:** "Invoice is responsible for generating XML, digitally signing, and sending to the tax authority."  
**Problem:** Implementation, not domain purpose.  
**Fix:** *"Represent the fiscal document of a sale."*

## Skipping the "Does not" column

**Error:** Only define what the concept does.  
**Problem:** Blurry borders; duplicated rules later.  
**Fix:** Complete Does / Does-not for cores.

## Over-working peripheral responsibilities

**Error:** Hours refining `Category`'s purpose.  
**Fix:** One sentence; invest in cores.
