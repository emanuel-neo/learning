# Chat Presentation — Concept Analysis and OOA

Rules for **Step 3** of the Concept Analysis and OOA workflow. Chat content is always **pt-BR**.

Load this file before presenting the analysis. Do not generate CRC cards here.

## Goals

- Present a **brief**, ordered concept anatomy analysis for discussion and validation
- Surface **OOA/GRASP** responsibility decisions as a separate short section
- Keep the conversation light enough to iterate quickly

## Order

1. Optional one-line scope (domain / feature / sources)
2. **Core** concepts — alphabetical (A → Z) by name
3. **Peripheral** concepts — alphabetical (A → Z) by name
4. **OOA / GRASP** section (responsibility patterns)
5. Closing question for validation

If a concept sits mid-spectrum, place it under the closer group and note `(médio)` once in the Nome cell or in a single short clause — do not invent a third big section.

## Anatomy box (required per concept)

Use this ASCII structure (aligned with course anatomy of a concept). Labels stay as below for consistency; **cell values** are in pt-BR and **short**.

```
┌─────────────┬───────────────────────────┐
│   Nome      │  <termo>                  │
├─────────────┼───────────────────────────┤
│ Responsab.  │  <frase curta>            │
├─────────────┼───────────────────────────┤
│ Comportam.  │  <verbos / frase curta>   │
├─────────────┼───────────────────────────┤
│   Estado    │  <o que guarda, breve>    │
├─────────────┼───────────────────────────┤
│ Restrições  │  <invariantes-chave>      │
└─────────────┴───────────────────────────┘
```

### Brevity rules

- One short phrase (or a few comma-separated verbs) per cell — **not** a full dump of every finding
- Prefer clarity over completeness; omit secondary details
- Do **not** list GRASP pattern names inside the anatomy boxes (those go in the OOA section)
- Do **not** list collaborators as CRC-style bullets in chat

### Section headers in chat (pt-BR)

Use clear headers, for example:

- `## Conceitos centrais (Core)`
- `## Conceitos periféricos (Peripheral)`
- `## Responsabilidades OOA / GRASP`

## OOA / GRASP section (required)

After all anatomy boxes, add a **compact** section that records how responsibilities were assigned using OOA patterns. This is analysis commentary — **not** CRC cards.

Include only patterns that actually influenced the analysis (omit unused ones). Typical entries:

| Pattern | What to write (brief) |
|---|---|
| Information Expert | Which concept owns which duties because it has the info |
| Creator | Who creates whom (when relevant) |
| Controller | Who receives/orchestrates the main scenario entry (when relevant) |
| Polymorphism | Where variations replace conditionals (when relevant) |
| Pure Fabrication | Artificial types introduced and why (when relevant) |
| Low Coupling / High Cohesion | Only if a trade-off or warning is important |
| Indirection / Protected Variations | Only if a stability boundary mattered |

Format suggestion (pt-BR, bullets):

```
## Responsabilidades OOA / GRASP

- Information Expert: …
- Creator: …
- Controller: …
…
```

Keep this section shorter than the anatomy list. No ASCII CRC boxes.

## Forbidden in chat

- CRC cards (Class / Responsibilities / Collaborators boxes)
- Full UML, attribute lists, method signatures, persistence design
- Long quotes from reference files
- Teaching the course modules

## Validation prompt

End with a direct ask, for example whether to adjust concepts, reclassify Core/Peripheral, or proceed to generate the CRC artifact file (and in which feature folder).
