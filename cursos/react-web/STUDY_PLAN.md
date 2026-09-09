# Study Plan: React Web with TypeScript

**Created:** 2026-09-09  
**Student Level:** Basic, progressing toward intermediate  
**Content Depth:** Deep  
**Final Goal:** Develop practical competence to work professionally with React

---

## Overview

This plan provides an intensive review of React Web, progressing from fundamentals to the professional organization of an application. The core contains 20 lessons across five days and evolves a single TypeScript Learning Management System (LMS) application through components, forms, API integration, routing, shared state, testing, and production build. Thirteen follow-up lessons deepen common libraries and decisions used in larger applications while preserving the same LMS domain.

---

## Final Capability and Evidence

After completing the core, the student should be able to structure, implement, test, and build a typed React application while justifying component boundaries, state ownership, effect usage, and the separation between interface, business rules, and data access.

Evidence of this capability will be an evolving LMS application containing a course catalog, course details, enrollment flows, and learning-progress views, supported by:

- Typed, reusable components
- A controlled and validated form
- API consumption with loading and error states
- Navigation between pages
- Local and shared state
- Logic extracted into custom Hooks
- Tests for critical behavior
- Environment configuration and a validated production build

---

## Prerequisites

- Basic HTML and CSS knowledge
- JavaScript knowledge and basic TypeScript familiarity
- Basic familiarity with a terminal and package manager
- Node.js LTS installed
- A code editor, preferably VS Code
- A browser with development tools
- A Windows-compatible development workflow

---

## Topic Structure

### Topic 1: Fundamentals and Data Flow

**Explanation:** Rebuilds the React mental model through project structure, component composition, and explicit data flow. These lessons establish the prerequisites for state, forms, and architecture.

**Importance:** Essential

**Lessons:**

1. **1.1 React Application Structure and Execution** — Recognize a React application structure and run it locally.
2. **1.2 Components, JSX, and Composition** — Decompose an interface into components with clear responsibilities.
3. **1.3 Props, Events, and Component Communication** — Build components that receive data and report actions to the responsible owner.
4. **1.4 Conditional Rendering, Collections, and Keys** — Represent interface variations and collections while preserving stable identity.

### Topic 2: State, Hooks, and Forms

**Explanation:** Introduces interface memory and organizes user interaction, progressing from local state to controlled forms. The sequence emphasizes minimal state, Hook rules, and TypeScript throughout.

**Importance:** Essential

**Lessons:**

1. **2.1 Local State and the Render Cycle** — Control local interactions with coherent state updates.
2. **2.2 State Modeling and Ownership** — Model state without duplication and place it in the responsible component.
3. **2.3 Hook Rules and References** — Select and use basic Hooks while respecting their execution model.
4. **2.4 Controlled Forms and Validation** — Build a typed, interactive, and validatable form.

### Topic 3: APIs and Effects

**Explanation:** Connects the application to external systems and distinguishes interface calculation from external synchronization. The lessons progress from basic data fetching to effects, cleanup, cancellation, concurrency, and explicit request states.

**Importance:** Essential

**Lessons:**

1. **3.1 Asynchronous Flow and API Consumption** — Consume an API and represent its data in components.
2. **3.2 Effects and External Synchronization** — Decide when effects are appropriate for synchronizing with external resources.
3. **3.3 Dependencies, Cleanup, and Unnecessary Effects** — Implement an effect lifecycle and recognize logic that should remain outside effects.
4. **3.4 Loading, Failure, Cancellation, and Concurrency** — Build an API flow resilient to failures, stale responses, and rapid context changes.

### Topic 4: Navigation and Application Composition

**Explanation:** Turns isolated components into an application composed of pages and layouts. The visual hierarchy expands to account for navigation, responsibility boundaries, and interface growth.

**Importance:** High

**Lessons:**

1. **4.1 Routes, Pages, and Layouts** — Organize navigation for a multi-screen application.
2. **4.2 Component Hierarchy and Responsibility** — Analyze an interface and define a sustainable component hierarchy.

### Topic 5: Component, State, and Responsibility Design

**Explanation:** Organizes the application without forcing React into a rigid layered architecture. The sequence separates interface, orchestration, domain, and infrastructure responsibilities before progressing to reusable logic and controlled state sharing.

**Importance:** Essential

**Lessons:**

1. **5.1 Separating Interface, State, Domain, and API** — Organize a feature by distinguishing presentation, orchestration, business rules, and data access.
2. **5.2 Custom Hooks and Logic Reuse** — Extract reusable behavior while keeping components focused on presentation.
3. **5.3 Reducers and Complex State Transitions** — Model related transitions explicitly and predictably.
4. **5.4 Context API and Shared State** — Decide when to share state through context and define its scope.

### Topic 6: Professional Quality and Delivery

**Explanation:** Closes the core with evidence of correct behavior and preparation for distribution. The lessons combine testing, debugging, configuration, and build validation.

**Importance:** Essential

**Lessons:**

1. **6.1 Testing, Debugging, and Render Diagnosis** — Validate behavior and locate functional failures or unexpected renders.
2. **6.2 Configuration, Build, and Delivery** — Produce and verify a React application ready for deployment.

### Topic 7: Professional Forms

**Explanation:** Extends form handling to scenarios with more fields, rules, and messages. The lessons compare manual control with specialized tools and centralize validation in typed contracts.

**Importance:** High

**Lessons:**

1. **7.1 Forms with React Hook Form** — Structure larger forms while reducing manual field and error coordination.
2. **7.2 Schemas, Validation, and Typed Contracts** — Centralize rules and integrate validation, messages, and types.

### Topic 8: Remote State and Cache

**Explanation:** Separates server-owned data from interface state and introduces a specialized flow for queries and mutations. The module supports decisions about caching, updates, and synchronization after remote changes.

**Importance:** High

**Lessons:**

1. **8.1 Queries and Cache with TanStack Query** — Organize remote loading, caching, and refresh behavior.
2. **8.2 Mutations, Invalidation, and Synchronization** — Keep the interface coherent after creates, updates, and deletions.

### Topic 9: Global State

**Explanation:** Establishes selection criteria before introducing global stores and compares alternatives by complexity and governance needs. Context, Redux Toolkit, and Zustand are treated as situational choices rather than universal requirements.

**Importance:** High

**Lessons:**

1. **9.1 Criteria for Global State** — Distinguish local, shared, remote, and truly global state.
2. **9.2 Global State with Redux Toolkit** — Evaluate and apply a structured flow for complex global state.
3. **9.3 Global State with Zustand** — Evaluate a smaller alternative for shared state.

### Topic 10: Advanced Quality

**Explanation:** Deepens application confidence, efficiency, and inclusion. The lessons connect integration testing, performance analysis, and accessibility as verifiable product qualities.

**Importance:** High

**Lessons:**

1. **10.1 Integration Testing and API Simulation** — Validate complete flows across components and external boundaries.
2. **10.2 Performance and Render Analysis** — Measure bottlenecks and justify optimizations before applying them.
3. **10.3 Accessibility in React Interfaces** — Verify semantics, navigation, and inclusive interaction.

### Topic 11: Advanced Ecosystem and Architecture

**Explanation:** Positions React within rendering architectures and larger applications. The final module compares strategies and provides criteria for selecting frameworks and organizing project evolution.

**Importance:** Medium

**Lessons:**

1. **11.1 Rendering Strategies** — Compare client rendering, server rendering, and static generation based on application needs.
2. **11.2 React Frameworks** — Identify when a project benefits from a complete React framework.
3. **11.3 Architectural Evolution of Larger Applications** — Plan boundaries, dependencies, and feature organization as the application grows.

---

## Learning Path

| Phase | Topics | Lesson Count | Estimated Duration |
|-------|--------|--------------|--------------------|
| Day 1 | Fundamentals and data flow | 4 | 3–4 hours |
| Day 2 | State, Hooks, and forms | 4 | 3–4 hours |
| Day 3 | APIs and effects | 4 | 3–4 hours |
| Day 4 | Navigation and responsibility design | 4 | 3–4 hours |
| Day 5 | Shared state, quality, and delivery | 4 | 3–4 hours |
| Follow-up 1 | Professional forms and remote state | 4 | 3–4 hours |
| Follow-up 2 | Global state | 3 | 2–3 hours |
| Follow-up 3 | Advanced quality | 3 | 2–3 hours |
| Follow-up 4 | Advanced ecosystem and architecture | 3 | 2–3 hours |
| **Total** | **11 topics** | **33 lessons** | **24–32 hours** |

---

## Student Preferences

- Progressive review from basic to advanced
- Focus on professional work and practical daily situations
- Five-day intensive core
- Small lessons lasting approximately 30 to 60 minutes
- One evolving LMS application as the learning thread
- Course catalog, enrollment, and learning-progress scenarios for practical examples
- TypeScript applied from the beginning
- Special attention to Hooks, forms, APIs, and responsibility organization
- Windows-compatible environment instructions

---

## Notes and Scope Boundaries

- The selected depth is **Deep**. Teaching should use the full lesson structure, including edge cases, common mistakes, best practices, alternatives, and decision rationale.
- The core prioritizes native React capabilities before external libraries.
- TypeScript is cross-cutting and should appear in examples, contracts, props, state, forms, and API responses.
- React must not be presented as a mandatory MVC implementation. Organization is guided by responsibilities and data flow.
- The core excludes deep implementation of Redux Toolkit, Zustand, TanStack Query, React Hook Form, and React frameworks; these belong to the follow-up path.
- React Native, complete design systems, end-to-end testing, CI/CD, and detailed hosting-platform configuration are outside this plan.
- All practical examples and exercises should use the LMS domain whenever the concept can be represented naturally, avoiding unrelated example domains.
- The practical application is learning evidence and must not expand into a large production project or a complete LMS product.
- STUDY_PLAN.md is the immutable source of truth after this approved pre-course revision.
