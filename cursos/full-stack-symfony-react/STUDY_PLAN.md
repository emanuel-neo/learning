# Study Plan: Full Stack — Symfony + React

**Created:** 2026-10-28  
**Student Level:** Intermediate  
**Content Depth:** Core  
**Final Goal:** Independently investigate and fix existing web systems, and implement tested full-stack features with Symfony, Doctrine, React, and Redux.

---

## Overview

This 30-lesson, six-phase course develops two equally important professional capabilities: evidence-driven codebase investigation and independent full-stack implementation. A single TaskFlow task-management domain connects users, projects, tasks, assignees, status, filters, permissions, and change history. Sessions alternate between backend, frontend, persistence, debugging, and tests while respecting prerequisites; phases are organizational groups rather than mandatory calendar weeks.

## Final Capability and Evidence

The student should be able to start from a UI or defect report, inspect browser behavior and HTTP traffic, trace relevant code through React/Redux, Symfony services, Doctrine, and SQL Server, implement a justified change, and verify it with appropriate tests. Independently implement a new TaskFlow feature using framework-specific syntax and conventions.

Evidence includes a mapped request flow, working task creation and filtering flows, authorization checks, targeted PHPUnit and frontend tests, and a final investigated and corrected full-stack defect with documented reasoning. Investigation exercises should begin without AI assistance before using it for targeted review.

## Prerequisites

- Existing professional experience with PHP and vanilla JavaScript, web development, and common design patterns.
- Familiarity with basic architecture and HTTP; no separate HTML/CSS fundamentals required.
- A PHP/Symfony/Doctrine environment, Node.js/npm, React/Redux tooling, a browser with DevTools, and an editor.
- SQL Server access or a suitable educational environment for persistence exercises.
- A TaskFlow scenario used for conceptual and small educational examples; this repository stores learning artifacts, not production implementation.

## Topic Structure

### Topic 1: Web System Investigation

**Explanation:** Learn to trace UI events, network requests, and source files. This topic establishes an evidence-driven navigation method used throughout the course.

**Importance:** High

**Lessons (in cross-topic learning order):**

- **Lesson 01: From Interface to Source Code** — Inspect browser events, DevTools Network requests, and search clues to identify likely implementation entry points. **Learning objective:** Locate the initial investigation points for a UI screen.
- **Lesson 04: Tracing an HTTP Request** — Follow a UI request through the API route and controller to map responsibilities. **Learning objective:** Document the request path used to retrieve tasks.
- **Lesson 12: Finding the Origin of a Filter** — Trace filter interactions from UI controls to request parameters and backend behavior. **Learning objective:** Identify the code responsible for a faulty filter.

### Topic 2: Modern PHP and Symfony

**Explanation:** Connect existing PHP knowledge to Symfony syntax, routes, controllers, services, dependency injection, and HTTP contracts. Lessons provide the backend foundation for integrated changes.

**Importance:** High

**Lessons (in cross-topic learning order):**

- **Lesson 02: PHP Syntax and Symfony API Structure** — Read namespaces, attributes, routing declarations, and controller methods in a Symfony codebase. **Learning objective:** Interpret and implement a simple HTTP endpoint.
- **Lesson 08: Symfony Services and Dependency Injection** — Separate HTTP handling from application rules and wire services through dependency injection. **Learning objective:** Implement a task creation service.
- **Lesson 17: DTOs, Validation, and Exceptions** — Read DTO syntax, validation constraints, and error-handling boundaries. **Learning objective:** Validate task updates and return meaningful errors.
- **Lesson 21: Symfony Authentication and Authorization** — Identify Symfony security responsibilities and distinguish identity from permission checks. **Learning objective:** Restrict task operations according to user permissions.

### Topic 3: React and Modern JavaScript

**Explanation:** Understand React component syntax, hooks, rendering, forms, and asynchronous behavior. These lessons establish how interface events originate and reach the backend.

**Importance:** High

**Lessons (in cross-topic learning order):**

- **Lesson 03: React Components and Rendering** — Connect JSX, props, local state, and component rendering to visible UI behavior. **Learning objective:** Build a task-list view using React components.
- **Lesson 07: React Forms and Hooks** — Use controlled inputs, events, and effects to model a task creation form. **Learning objective:** Build a functional task creation form.
- **Lesson 16: Promises, Effects, and Cancellation** — Handle asynchronous requests, effect dependencies, and stale results during rapid interactions. **Learning objective:** Prevent inconsistent task lists when filters change.
- **Lesson 27: React and Redux Organization and Rendering** — Analyze component boundaries, render triggers, and state selection. **Learning objective:** Improve the organization of an existing task screen.

### Topic 4: Doctrine and Persistence

**Explanation:** Connect entities, repositories, QueryBuilder, relations, transactions, and SQL Server to application behavior. This topic enables tracing and modifying persisted state.

**Importance:** High

**Lessons (in cross-topic learning order):**

- **Lesson 06: Doctrine Entities and Mapping** — Read entity mapping attributes and understand EntityManager persistence operations. **Learning objective:** Persist a task using Doctrine.
- **Lesson 09: Repositories, Queries, and SQL Server** — Read repositories and QueryBuilder expressions and relate them to generated SQL. **Learning objective:** Retrieve tasks using simple filters.
- **Lesson 13: Doctrine Relationships and Joins** — Map associations between tasks, users, and projects and construct related queries. **Learning objective:** List tasks with their assignee and project.
- **Lesson 23: Doctrine Transactions and Query Performance** — Analyze transaction boundaries, consistency, and repeated-query patterns. **Learning objective:** Keep a multi-step task update consistent.

### Topic 5: Redux and State Management

**Explanation:** Model shared client state using Redux Toolkit, reducers, selectors, and asynchronous operations. Lessons connect UI interactions with predictable application state.

**Importance:** High

**Lessons (in cross-topic learning order):**

- **Lesson 11: Redux Store, Slices, and Reducers** — Read Redux Toolkit syntax and model predictable task-state transitions. **Learning objective:** Represent tasks in a Redux store.
- **Lesson 14: React, Redux, and Selectors** — Use React-Redux hooks and selectors to separate stored state from derived values. **Learning objective:** Render filtered tasks from shared state.
- **Lesson 18: Asynchronous Redux Operations** — Model loading, success, and failure for remote operations and store updates. **Learning objective:** Synchronize task changes with the backend.
- **Lesson 22: Session and Permissions in React and Redux** — Organize session-related state and conditional actions without replacing backend authorization. **Learning objective:** Show permitted UI actions for the current user.

### Topic 6: Full Stack Integration

**Explanation:** Connect the React interface, API contracts, Symfony services, and database behavior into coherent features. Integration activities reinforce cross-layer tracing.

**Importance:** High

**Lessons (in cross-topic learning order):**

- **Lesson 05: First Full Stack Communication** — Connect the React task list to the Symfony API using a defined response contract. **Learning objective:** Display task data retrieved from the backend.
- **Lesson 20: End-to-End Defect Diagnosis Across Layers** — Correlate browser evidence, API execution, and persistence to isolate a real defect. **Learning objective:** Locate and correct a task-update defect across layers.

### Topic 7: Testing and Defect Diagnosis

**Explanation:** Use PHPUnit, Karma, and Mocha to validate behavior and protect corrections against regression. Testing is introduced alongside implementation and investigation.

**Importance:** High

**Lessons (in cross-topic learning order):**

- **Lesson 10: PHPUnit Unit Tests and Isolation** — Identify unit boundaries, controlled dependencies, and expected outcomes. **Learning objective:** Test task creation service rules with PHPUnit.
- **Lesson 15: Testing Controllers and Services** — Verify HTTP responses and application rules with controlled dependencies. **Learning objective:** Detect regressions in task status updates.
- **Lesson 19: Frontend Tests with Karma and Mocha** — Recognize test suites, assertions, fixtures, and isolation for UI-related logic. **Learning objective:** Test filters and reducer behavior.
- **Lesson 25: Functional and Regression Tests** — Validate endpoint behavior and critical authorization scenarios after changes. **Learning objective:** Test allowed and denied task operations.
- **Lesson 29: Frontend Regression Scenarios** — Select relevant test cases for UI changes and verify integrated behavior. **Learning objective:** Create regression coverage for a filter fix.

### Topic 8: Architecture, Tooling, and Java Integration

**Explanation:** Recognize modular responsibilities, build and dependency tools, and Java service boundaries. This complementary topic supports navigation of larger heterogeneous codebases.

**Importance:** Medium

**Lessons (in cross-topic learning order):**

- **Lesson 24: Composer, npm, and Rspack** — Identify dependency configuration, development scripts, and bundling boundaries. **Learning objective:** Run and diagnose the project's development workflow.
- **Lesson 28: Java Services and Integration Boundaries** — Recognize Java-backed services, contracts, and external dependencies in a mixed stack. **Learning objective:** Map an external service dependency without reimplementing it.

### Topic 9: Autonomy and System Maintenance

**Explanation:** Consolidate independent investigation, impact analysis, refactoring, and safe fixes. The final lessons require evidence-based decisions across the full stack.

**Importance:** High

**Lessons (in cross-topic learning order):**

- **Lesson 26: Modular PHP Architecture and Responsibilities** — Evaluate coupling, module boundaries, and where business rules belong. **Learning objective:** Refactor an existing flow without changing its behavior.
- **Lesson 30: Independent Investigation and Fix** — Start with a defect report, collect evidence, assess impact, implement a correction, and validate it. **Learning objective:** Deliver a justified full-stack fix with supporting tests.

## Learning Path

**Sequencing rule:** Follow the global lesson numbers below, not topic-by-topic order. Each lesson is a focused 30–60-minute session. Cross-topic alternation is intentional.

| Phase | Lessons | Focus | Estimated Duration |
|-------|---------|-------|--------------------|
| 1: Orientation and First Flows | 1–5 | Mixed investigation, backend, frontend, persistence, and tests | 2.5–5 hours |
| 2: Persistence and Editing | 6–10 | Mixed investigation, backend, frontend, persistence, and tests | 2.5–5 hours |
| 3: Shared State and Filters | 11–15 | Mixed investigation, backend, frontend, persistence, and tests | 2.5–5 hours |
| 4: Asynchronous Flows and Diagnosis | 16–20 | Mixed investigation, backend, frontend, persistence, and tests | 2.5–5 hours |
| 5: Architecture and Security | 21–25 | Mixed investigation, backend, frontend, persistence, and tests | 2.5–5 hours |
| 6: Maintenance and Autonomy | 26–30 | Mixed investigation, backend, frontend, persistence, and tests | 2.5–5 hours |
| **Total** | **30** | **9 topics, 6 phases** | **15–30 hours** |

### Ordered Lesson Sequence

#### Phase 1: Orientation and First Flows

1. **Lesson 01 — From Interface to Source Code** (Topic 1). Inspect browser events, DevTools Network requests, and search clues to identify likely implementation entry points. **Objective:** Locate the initial investigation points for a UI screen.
2. **Lesson 02 — PHP Syntax and Symfony API Structure** (Topic 2). Read namespaces, attributes, routing declarations, and controller methods in a Symfony codebase. **Objective:** Interpret and implement a simple HTTP endpoint.
3. **Lesson 03 — React Components and Rendering** (Topic 3). Connect JSX, props, local state, and component rendering to visible UI behavior. **Objective:** Build a task-list view using React components.
4. **Lesson 04 — Tracing an HTTP Request** (Topic 1). Follow a UI request through the API route and controller to map responsibilities. **Objective:** Document the request path used to retrieve tasks.
5. **Lesson 05 — First Full Stack Communication** (Topic 6). Connect the React task list to the Symfony API using a defined response contract. **Objective:** Display task data retrieved from the backend.

#### Phase 2: Persistence and Editing

6. **Lesson 06 — Doctrine Entities and Mapping** (Topic 4). Read entity mapping attributes and understand EntityManager persistence operations. **Objective:** Persist a task using Doctrine.
7. **Lesson 07 — React Forms and Hooks** (Topic 3). Use controlled inputs, events, and effects to model a task creation form. **Objective:** Build a functional task creation form.
8. **Lesson 08 — Symfony Services and Dependency Injection** (Topic 2). Separate HTTP handling from application rules and wire services through dependency injection. **Objective:** Implement a task creation service.
9. **Lesson 09 — Repositories, Queries, and SQL Server** (Topic 4). Read repositories and QueryBuilder expressions and relate them to generated SQL. **Objective:** Retrieve tasks using simple filters.
10. **Lesson 10 — PHPUnit Unit Tests and Isolation** (Topic 7). Identify unit boundaries, controlled dependencies, and expected outcomes. **Objective:** Test task creation service rules with PHPUnit.

#### Phase 3: Shared State and Filters

11. **Lesson 11 — Redux Store, Slices, and Reducers** (Topic 5). Read Redux Toolkit syntax and model predictable task-state transitions. **Objective:** Represent tasks in a Redux store.
12. **Lesson 12 — Finding the Origin of a Filter** (Topic 1). Trace filter interactions from UI controls to request parameters and backend behavior. **Objective:** Identify the code responsible for a faulty filter.
13. **Lesson 13 — Doctrine Relationships and Joins** (Topic 4). Map associations between tasks, users, and projects and construct related queries. **Objective:** List tasks with their assignee and project.
14. **Lesson 14 — React, Redux, and Selectors** (Topic 5). Use React-Redux hooks and selectors to separate stored state from derived values. **Objective:** Render filtered tasks from shared state.
15. **Lesson 15 — Testing Controllers and Services** (Topic 7). Verify HTTP responses and application rules with controlled dependencies. **Objective:** Detect regressions in task status updates.

#### Phase 4: Asynchronous Flows and Diagnosis

16. **Lesson 16 — Promises, Effects, and Cancellation** (Topic 3). Handle asynchronous requests, effect dependencies, and stale results during rapid interactions. **Objective:** Prevent inconsistent task lists when filters change.
17. **Lesson 17 — DTOs, Validation, and Exceptions** (Topic 2). Read DTO syntax, validation constraints, and error-handling boundaries. **Objective:** Validate task updates and return meaningful errors.
18. **Lesson 18 — Asynchronous Redux Operations** (Topic 5). Model loading, success, and failure for remote operations and store updates. **Objective:** Synchronize task changes with the backend.
19. **Lesson 19 — Frontend Tests with Karma and Mocha** (Topic 7). Recognize test suites, assertions, fixtures, and isolation for UI-related logic. **Objective:** Test filters and reducer behavior.
20. **Lesson 20 — End-to-End Defect Diagnosis Across Layers** (Topic 6). Correlate browser evidence, API execution, and persistence to isolate a real defect. **Objective:** Locate and correct a task-update defect across layers.

#### Phase 5: Architecture and Security

21. **Lesson 21 — Symfony Authentication and Authorization** (Topic 2). Identify Symfony security responsibilities and distinguish identity from permission checks. **Objective:** Restrict task operations according to user permissions.
22. **Lesson 22 — Session and Permissions in React and Redux** (Topic 5). Organize session-related state and conditional actions without replacing backend authorization. **Objective:** Show permitted UI actions for the current user.
23. **Lesson 23 — Doctrine Transactions and Query Performance** (Topic 4). Analyze transaction boundaries, consistency, and repeated-query patterns. **Objective:** Keep a multi-step task update consistent.
24. **Lesson 24 — Composer, npm, and Rspack** (Topic 8). Identify dependency configuration, development scripts, and bundling boundaries. **Objective:** Run and diagnose the project's development workflow.
25. **Lesson 25 — Functional and Regression Tests** (Topic 7). Validate endpoint behavior and critical authorization scenarios after changes. **Objective:** Test allowed and denied task operations.

#### Phase 6: Maintenance and Autonomy

26. **Lesson 26 — Modular PHP Architecture and Responsibilities** (Topic 9). Evaluate coupling, module boundaries, and where business rules belong. **Objective:** Refactor an existing flow without changing its behavior.
27. **Lesson 27 — React and Redux Organization and Rendering** (Topic 3). Analyze component boundaries, render triggers, and state selection. **Objective:** Improve the organization of an existing task screen.
28. **Lesson 28 — Java Services and Integration Boundaries** (Topic 8). Recognize Java-backed services, contracts, and external dependencies in a mixed stack. **Objective:** Map an external service dependency without reimplementing it.
29. **Lesson 29 — Frontend Regression Scenarios** (Topic 7). Select relevant test cases for UI changes and verify integrated behavior. **Objective:** Create regression coverage for a filter fix.
30. **Lesson 30 — Independent Investigation and Fix** (Topic 9). Start with a defect report, collect evidence, assess impact, implement a correction, and validate it. **Objective:** Deliver a justified full-stack fix with supporting tests.

## Student Preferences

- Professional, intermediate-level learning that does not repeat basic web programming or generic design-pattern theory.
- Explicit framework syntax, APIs, conventions, and execution flow rather than AI-generated implementation without understanding.
- Equal emphasis on finding the correct code to change and implementing features independently.
- Interleaved backend, frontend, persistence, investigation, and testing sessions.
- One evolving TaskFlow domain; small, focused practical exercises and realistic defect scenarios.
- 30–60-minute sessions and a practical six-phase sequence.

## Notes and Scope Boundaries

- **Core depth:** Include applied syntax, typical framework APIs, practical investigation, implementation, important edge cases, common mistakes, and concise best practices. Avoid exhaustive internals and advanced optimization unrelated to the scenario.
- **Primary:** Modern PHP, Symfony, Doctrine, React, Redux, PHPUnit, Karma, and Mocha.
- **Complementary:** Modern JavaScript, Java integration boundaries, SQL Server, Composer, npm, and Rspack.
- **Excluded:** Dedicated HTML/CSS lessons, exhaustive framework internals, unrelated performance deep dives, and production application generation within the learning repository.
- No lessons should be marked complete merely because the plan was created. Lesson progression is tracked separately in STUDY_PROGRESS.md.
- The plan is immutable after approval; only progress tracking should change.
