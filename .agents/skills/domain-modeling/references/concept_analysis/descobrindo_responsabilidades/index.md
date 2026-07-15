# Discovering Responsibilities

**Responsibility** is the concept's purpose in the domain — why it exists as a modeling unit. It answers *"why does this concept exist?"*, not *"what does it do inside?"*.

| Type | Question | Example (`Order`) |
|---|---|---|
| Responsibility | Why exist? | Represent and coordinate a customer's purchase intent |
| Behavior | What does it do? | add item, confirm, cancel |
| State | What does it hold? | items, customer, status, total |

One clear sentence = good responsibility. Three sentences or "and also…" often means multiple responsibilities or mixed concepts.

## Responsibilities are not given ready-made

Experts narrate flows and rules: *"When the customer confirms, we reserve stock, calculate shipping, and issue the invoice."* Discovery translates narratives into clear purpose ownership — who owns stock, shipping, invoice?

## Qualities of a good responsibility

| Quality | Meaning | Test |
|---|---|---|
| Clear | Understood without extra explanation | Readable aloud |
| Unique | One main purpose | No "and also…" |
| Domain-shaped | Business language | No DB/API/queue/cache |
| Stable | Survives implementation changes | Purpose persists across sprints |
| Bounded | Implies what is *not* its problem | You know what to delegate |

**Good (`Reservation`):** Guarantee a resource is unavailable to others for a determined period.  
**Bad:** Manage reservations, rooms, users, and send confirmation emails.

## Discovery techniques

### 1. Purpose question

> If this concept disappeared, what would the domain lose?

Loss reveals value → responsibility.

### 2. Job-title test

If the concept were a staff role, what is the job title? Same title on two concepts → duplication or nesting. Title like *"Manager of Everything"* → overloaded concept.

### 3. Scenario walk

Walk a real flow; at each step ask *"Who owns this concern?"* Coordination ≠ doing every subtask (`Order` coordinates; does not calculate shipping or own stock).

### 4. Events and reactions

List domain events: *"Which concept reacts, and why?"* Same reaction from two concepts to the same event may mean one concept.

### 5. Expert questions

- Who cares for X in the real process?
- If X goes wrong, who is accountable?
- Is this A's or B's job?
- What should A **not** do?
- Was it always like this, or did it accumulate historically?

### 6. Does / Does-not matrix

For **core** concepts:

| Does | Does not (delegated) |
|---|---|
| Represent purchase intent | Calculate shipping → `Shipping` |
| Keep item list | Control stock quantity → `Stock` |
| Coordinate confirmation | Process payment → `Payment` |

The **Does not** column is as valuable as **Does**.

### 7. Misassignment signals

| Signal | Likely issue |
|---|---|
| Vague ("manage orders") | Missing precision |
| Two identical responsibilities | Duplication / unclear boundary |
| 4+ distinct purposes in one concept | Split candidate |
| Mentions technology | Implementation leak |
| Important rule with no owner | Missing concept |

## Prioritize core

| Type | Depth |
|---|---|
| Core | Does/Does-not matrix + expert validation |
| Peripheral | One purpose sentence |
