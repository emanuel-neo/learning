# Discovering Responsibilities — Best Practices

1. Start with **core** concepts.
2. Write **one sentence** — if it does not fit, split the concept or the responsibility.
3. Use **ubiquitous language** — experts should recognize the phrase.
4. Validate with **real scenarios**.
5. Document **Does not** for cores — feeds CRC Collaborators.
6. Mark gaps with `[?]`.
7. Revisit after discovering behaviors — behaviors that "escape" the concept signal a bad responsibility.

## Card template

```
Concept: ___________
Type: [ ] Core  [ ] Peripheral

Responsibility (1 sentence):
  ___________

Does:
  - ___________

Does not (delegated to):
  - ___________ → concept: ___________

Validated with expert: [ ] Yes  [ ] Pending
Gaps: ___________
```

On the Concept Analysis report, turn *Does* into CRC Responsibilities and *Does not / dependencies* into Collaborators.
