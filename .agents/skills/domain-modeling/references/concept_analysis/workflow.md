# Concept Analysis and OOA — Workflow

**Status:** defined (v0.2)

Authoritative lifecycle for analysis type **Concept Analysis and OOA**. Load this file after the orchestrator selects this type. Do not invent steps beyond this document.

## Purpose

Analyze domain material with Concept Analysis techniques, apply OOA/GRASP responsibility heuristics, present a **brief** chat analysis (no CRC cards in chat), then generate a **single** CRC artifact file after user validation.

## Knowledge bases

| Base | Path | Role |
|---|---|---|
| Concept Analysis | `../concept_analysis/index.md` (this folder's `index.md`) | Anatomy, core/peripheral, responsibilities, behaviors, state, invariants, relationships, split/merge, heuristics |
| OOA / GRASP | `../ooa/index.md` | OOA mapping, CRC format, RDD, Information Expert, Creator, Controller, Polymorphism, Pure Fabrication, Low Coupling, High Cohesion, Indirection, Protected Variations |

Load topic files **only for the current gap**. User-provided domain context always wins over references.

Supporting files for this workflow:

| File | When to load |
|---|---|
| [chat_presentation.md](./chat_presentation.md) | Before presenting the chat analysis (Step 4) |
| [../ooa/crc_card_template.md](../ooa/crc_card_template.md) | Before generating the artifact (Step 5) |
| [artifact_output.md](./artifact_output.md) | Before writing the artifact file (Step 5) |

---

## Lifecycle

```
1. Gather context
2. Analyze (Concept Analysis + OOA)
3. Present chat analysis (pt-BR)  →  wait for validation
4. [optional iterate on feedback]
5. Generate CRC artifact (single file)  →  after path confirmed
```

Never skip Step 1. Never generate CRC cards in chat. Never write the artifact file before the user confirms the target folder (or explicit path).

---

### Step 1 — Gather context

Collect the **base context** for analysis. Sources may include any combination of:

- Chat messages and clarifications already in the conversation
- Documents supplied or pointed by the user, for example:
  - use cases
  - user stories
  - BDD scenarios / Gherkin
  - epics
  - glossaries, RFCs, briefs, feature notes
  - other domain narratives the user designates

**Actions:**

1. If no analyzable material is present, ask what to analyze (paste content and/or paths).
2. If paths are given, read those files.
3. Summarize briefly in chat what will be analyzed (sources + scope). Ask only for missing essentials (e.g. domain name, feature boundary) — do not interview for a full course-style discovery.

**Exit:** Enough input exists to extract candidate concepts.

---

### Step 2 — Analyze content

Using the gathered context and progressive reference loading:

1. Read [index.md](./index.md). Load Concept Analysis topics as needed (typical first pass: anatomy, core vs peripheral, responsibilities, behaviors, state, invariants, relationships; split/merge and heuristics when stuck).
2. Read [../ooa/index.md](../ooa/index.md). Load OOA/GRASP topics as needed — **especially** when assigning *who owns which responsibility*:
   - Information Expert
   - Creator
   - Controller
   - Polymorphism
   - Pure Fabrication
   - and supporting: Low Coupling, High Cohesion, Indirection, Protected Variations, RDD, Principles of OOA
3. Produce an internal model (not yet shown as CRC):
   - Candidate concepts with five anatomy dimensions (brief)
   - Core → Peripheral spectrum classification
   - OOA responsibility pattern notes per concept / collaboration (for the chat OOA section and later CRC depth)

Do **not** dump long reference text to the user. Apply it.

**Exit:** Internal analysis ready for brief chat presentation.

---

### Step 3 — Present analysis in chat (pt-BR)

Read and follow [chat_presentation.md](./chat_presentation.md).

Hard rules:

- Chat language: **Brazilian Portuguese (pt-BR)**
- Use the anatomy box format from Concept Analysis (Name / Responsab. / Comportam. / Estado / Restrições)
- Order: **Core first, then Peripheral**; within each group **A → Z** by concept name
- Keep each cell **short and direct** — summary analysis, not every discovered detail
- **Do not** present CRC cards in chat
- Include a separate **OOA / GRASP responsibilities** section (patterns applied), still brief

After presenting, ask whether the user accepts, wants adjustments, or wants to exclude/include concepts.

**Exit:** User validates (or iterates); do not proceed to artifact generation until they want the file generated.

---

### Step 4 — Iterate (optional)

If the user requests changes, update the analysis and re-present only what changed (or the full ordered set if clearer). Re-apply references when the gap requires it. Stay in chat mode — still no CRC cards.

---

### Step 5 — Generate analysis artifacts

Only after the chat analysis was validated (or the user explicitly asks to generate despite open notes):

1. Ask for the **feature folder** (or full path) where the single artifact file should be written, unless already stated.
2. Read [artifact_output.md](./artifact_output.md) and [../ooa/crc_card_template.md](../ooa/crc_card_template.md).
3. Write **one file** in that folder (default name: `crc-cards.md` unless the user names another).
4. CRC cards must maximize what was **validated in chat**, expanded with Concept Analysis + OOA techniques (responsibilities + collaborators; knowing/doing; GRASP-informed ownership). Still no attributes/types/return values on cards.
5. Artifact body language: **English** (repository artifacts rule), unless the user explicitly requests Portuguese for this file. Preserve ubiquitous-language **class names** as used in the domain (often Portuguese terms from the domain).

**Exit:** Confirm path written and offer a short next step (refine cards, switch analysis type, or stop).

---

## Switching away

If the user switches to **Domain Objects** or another orchestrator type, stop this lifecycle and hand control back to `SKILL.md` routing. Do not merge lifecycles.
