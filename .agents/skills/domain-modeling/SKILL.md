---
name: domain-modeling
description: Analyzes domain concepts and produces a Core-first alphabetical CRC report (class, responsibilities, collaborators). Use when the user asks for concept analysis, domain concept extraction, CRC-style concept reports, or to analyze/refine domain concepts. Part of domain modeling with extensible modules. Do not use for lesson snapshots, study planning, teaching course modules, or general DDD education without an analysis request.
license: CC-BY-4.0
metadata:
  author: Emerson Andrey
  version: 1.0.0
---

# Domain Modeling

Modular skill for domain modeling workflows. Each module has its own lifecycle. The active module in this version is **Concept Analysis**.

## Module routing

| User intent | Module | Entry |
|---|---|---|
| Analyze concepts, extract concepts, CRC concept report, refine prior concept analysis | Concept Analysis | Follow workflow below |
| Future modules (OOA, tactical patterns, etc.) | Not implemented yet | Do not invent a module; ask which workflow the user wants |

## Concept Analysis — workflow

### Step 1: Gather context

Collect domain material from the user: descriptions, interviews, glossaries, rules, scenarios, or a prior report to refine. User-provided context is authoritative. Never invent business facts to fill gaps — mark unknowns as `[?]`.

### Step 2: Consult the knowledge base (selective)

1. Always read `references/concept_analysis/index.md` first.
2. From that index, pick only the topic files needed for the current gap (e.g. core vs peripheral when classifying; responsibilities when writing the R line).
3. Use references as analysis support only. Never replace or contradict user context.

Do not preload every reference file.

### Step 3: Analyze concepts

Using context + selected references:

1. Identify candidate concepts in ubiquitous language.
2. Classify each as **Core** or **Peripheral** (use middle tier internally if needed; report groups as Core then Peripheral — place ambiguous "medium" concepts with the group that best fits expert emphasis, and note uncertainty briefly).
3. For each concept, derive: primary responsibility, responsibilities list (knows/does), and collaborators needed to fulfill them.
4. Apply split/merge and heuristics only when evidence in the context warrants it.

Prioritize depth on Core concepts; keep Peripheral entries thinner but still complete CRC fields.

### Step 4: Produce the report

Output a single **Concept Analysis Report** in English unless the user asks otherwise.

**Ordering (mandatory):**

1. All **Core** concepts first, sorted alphabetically by concept name.
2. Then all **Peripheral** concepts, sorted alphabetically by concept name.

**Entry format (full CRC):**

```
## [Concept Name]
**Classification:** Core | Peripheral

**Responsibilities:**
- ...
- ...

**Collaborators:**
- ...
- ...
```

Optional under each card (keep short): one-line purpose clarification, or `[?]` gaps for the expert. Do not dump full five-dimension anatomy into the default report unless the user asks for deep anatomy.

### Step 5: Refinement

If the user supplies a prior report plus new context, update classifications and CRC fields, preserve valid prior findings that still fit, and re-apply the same ordering rules.

## Examples

### Example 1: Fresh analysis

User says: "Analyze the concepts in this library domain: [interview text]"

Actions:

1. Read `references/concept_analysis/index.md`
2. Load core/peripheral + responsibilities (+ others only if needed)
3. Extract concepts, classify, build CRC cards
4. Emit Core-first alphabetical report

Result: Report with Core cards (e.g. Empréstimo, Exemplar) above Peripheral (e.g. Categoria, Multa), each with responsibilities and collaborators.

### Example 2: Refinement

User says: "Update this concept report with the new rule that users are blocked after three no-shows"

Actions: Re-read prior report + new rule; adjust responsibilities/collaborators/classification; re-sort; mark remaining `[?]` if still unclear.

## Troubleshooting

### Error: Thin or empty user context

Cause: Not enough domain material to analyze.
Solution: Ask for glossary, scenarios, or expert quotes before inventing concepts.

### Error: Concepts conflict with user wording

Cause: Model leaned on reference examples instead of the user's domain.
Solution: Prefer user vocabulary; use references only for heuristics and structure.

### Error: Report not Core-first or not alphabetical

Cause: Ordering rule skipped.
Solution: Regroup Core then Peripheral; sort A–Z within each group before delivering.

## Future modules

New modules will live under `references/<module_name>/` with their own index and lifecycle. Extend this SKILL.md with a routing row and workflow section when a module is added. Do not overload Concept Analysis with OOA/tactical design unless the user asks and that module exists.
