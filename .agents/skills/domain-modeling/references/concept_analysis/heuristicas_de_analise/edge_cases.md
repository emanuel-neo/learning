# Edge Cases — Analysis Heuristics

## Heuristic contradicts the expert

Heuristics suggest merge, but the expert insists they are different things. The expert's opinion prevails — the heuristic failed because it missed business context only the specialist knows.

## Concept that looks peripheral but is core

A field like "tax ID" looks simple, but in health or financial systems, validation and privacy rules can be highly complex. The prioritization heuristic can mislead if you do not know the domain well.

## Change together now, but not in the future

Two concepts that always change together today may separate when the business evolves. Models must be reviewed — heuristics capture the *current* understanding.

## False-positive verb

"Process" can be a generic technical verb, not domain behavior. Distinguish ubiquitous-language verbs from implementation verbs ("save", "fetch", "send email").

## Concept without a name

Sometimes the expert describes an important behavior without a noun for it. The identification heuristic fails — but the responsibility heuristic ("who is responsible for X?") may reveal a hidden concept that needs naming.
