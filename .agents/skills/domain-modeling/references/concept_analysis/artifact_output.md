# Artifact Output — Concept Analysis and OOA

Rules for **Step 5** of the workflow: generate **one** analysis artifact file after chat validation.

## Target location

- Ask the user for the **feature folder** (or full file path) before writing.
- Default filename: `crc-cards.md`
- If the user provides another name, use it.
- Create the folder only if the user confirmed that location and it is meant to hold the feature artifacts.

## Single-file contents

Write English prose for headings and explanatory lines (repository artifact rule). Keep **class and domain term names** as used in the ubiquitous language (often Portuguese terms from the domain).

Suggested structure:

```markdown
# CRC Cards — <Feature or Domain Scope>

## Meta
- Sources: …
- Validated in chat: <date or session note>
- Spectrum: Core / Peripheral classification used in analysis

## Notes
Brief English summary of analysis boundaries and open questions (short).

## CRC Cards — Core (A–Z)

<one card per concept, ASCII format>

## CRC Cards — Peripheral (A–Z)

<one card per concept, ASCII format>

## GRASP / OOA notes
Bullet list of pattern decisions carried into the cards (English).
```

Omit empty sections. If no peripheral concepts were validated, omit that section.

## CRC card format

Follow [../ooa/crc_card_template.md](../ooa/crc_card_template.md). Preferred ASCII:

```
┌─────────────────────────────┐
│         ClassName           │
├─────────────────────────────┤
│ Responsibilities:           │
│  • …                        │
├─────────────────────────────┤
│ Collaborators:              │
│  • …                        │
└─────────────────────────────┘
```

### Depth vs chat

Chat anatomy was **summary-only**. Cards should **maximize** what was validated and reasonably inferred with Concept Analysis + OOA:

- Responsibilities: atomic knowing/doing lines in domain language
- Collaborators: only those required by listed responsibilities
- Apply GRASP (Expert, Creator, Controller, etc.) to justify ownership — reflect decisions in the cards, not as implementation code
- Mark remaining uncertainty with `?` on the responsibility line
- Still **no** attributes, types, return values, or framework services as fake domain classes

## Ordering

Same as chat: Core then Peripheral; A → Z within each group by class name.

## After write

Report the absolute or repo-relative path written. Do not generate additional files unless the user asks.
