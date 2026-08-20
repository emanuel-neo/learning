# Validation Patterns for Learning Plans

## Common Questions & Responses

### When validating topics (Step 3):

**Question:** "Is this order correct?"
- Topics should progress from foundational → applied
- Avoid jumping to advanced concepts without prerequisites
- Typically: Fundamentals → Core Concepts → Tools → Integration → Projects

**Question:** "Can I combine these topics?"
- Topics are combinable if one doesn't require the other
- Example: "Functions" and "Error Handling" are separate → Keep separate
- Example: "Variables and Constants" → Could merge if basic level

**Question:** "Should I add X topic?"
- Ask: "Is this required to reach your final goal?"
- If yes: Determine where it fits
- If no: Suggest as "Optional" outside the main plan

---

## Common Questions & Responses

### When validating lessons (Step 4):

**Question:** "These lessons are too small"
- Each lesson should be one focused learning session
- "Too small" usually means ~15 min lessons
- Consider if they can stand alone or need context

**Question:** "Are lessons in the right order?"
- Check prerequisites: Can lesson N be learned before lesson N-1?
- Example: "Functions" before "Function parameters" → Wrong order
- Reorder if dependencies exist

**Question:** "What if I want to skip a lesson?"
- Ask: "Do later lessons depend on this?"
- If no → It's optional
- If yes → Explain the dependency

---

## Content Depth (Step 5)

**Question:** "Qual nível de aprofundamento você quer neste plano?"

| Choice | Typical adjustment |
|--------|--------------------|
| Overview | Merge small lessons; drop optional/advanced lessons; keep objectives conceptual. The professor will deliver the short lesson variant |
| Core | Keep the validated lesson list; only fix clear gaps. The professor will keep all lesson sections, with Edge Cases / Mistakes / Best Practices short |
| Deep | Split dense lessons; add edge-case / trade-off lessons; drop Low-importance topics if over ~20 lessons. The professor will deliver all lesson sections at full weight |

**Do not skip Step 5.** Depth changes the plan shape — confirm adjustments before Final Approval.

---

## Red Flags

🚩 **Depth not chosen:**
- Jumping from lesson validation straight to Final Approval
- Fix: Ask Overview / Core / Deep and adjust the plan first

🚩 **Plan too vague:**
- Subject: "Programming" → Too broad
- Ask: Which language? Which use case?

🚩 **Goal misaligned with topics:**
- Goal: "Build an e-commerce site"
- Topics: Only "Python syntax" → Missing relevant topics
- Reconcile before approval

🚩 **Topics have dependencies within themselves:**
- Topic: "HTTP requests and Authentication"
- These should be separate if auth isn't essential for first HTTP use
- Consider splitting

🚩 **More than 20 total lessons:**
- Signs: Scope creep, over-detailed plan
- Ask: Can you combine related lessons?
- Consider a phased approach (Part 1, Part 2)

🚩 **Lesson title is a goal, not a topic:**
- ❌ "Build a login system"
- ✅ "Form validation patterns"
- The lesson should be a learning target, project comes after

---

## Refinement Flow

### If the student says "Remove X topic":
1. Confirm: "This means you won't learn X. Is that right?"
2. Check impact: "Does your final goal require X?"
3. Update plan and continue

### If the student says "Add X topic":
1. Ask: "Why do you need this?"
2. Determine: "Where should it fit in the sequence?"
3. Check: "Does it align with your final goal?"
4. Integrate and continue

### If the student says "Split this lesson":
1. Ask: "Into how many parts?"
2. Clarify: "What should each part focus on?"
3. Update and continue

### If the student says "Merge these lessons":
1. Confirm: "These will be one session."
2. Check: "Will it be too long (>90 min)?"
3. Combine and continue
